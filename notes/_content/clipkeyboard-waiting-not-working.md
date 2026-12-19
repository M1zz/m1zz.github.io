---
title: My app wasn't slow. It was waiting.
description: Four versions of my keyboard app in a row never reached the App Store. The crash that stopped the last one used almost no processor time, and that one number changed what I was looking for.
date: 2027-04-21
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
The crash report had two lines about time. In the stretch before iOS gave up on my app, the phone's processor did 22.46 seconds of work. My app's share of that was 0.135 seconds.

I make [ClipKeyboard]({app}), a keyboard for the things you type again and again, like an address or an account number. You save them in the app and they become keys. This is about one August when the app wouldn't open for an App Store reviewer, what I did before I knew why, and how a single number in a crash report turned out to matter more than everything I'd guessed.

## Four versions that didn't go out

Version 4.4.3 was the last one people had. Then 4.4.4, 4.4.5, 4.4.6 and 4.4.7 were each built, numbered and written up, and none of them reached the App Store. The commit for the 4.4.6 notes says it plainly. Anyone updating would jump straight from 4.4.3 to whatever came next.

4.4.7 at least had a reason on record. App Review stopped it because it crashed at launch. I opened it in the simulator, the stand-in iPhone that runs on a Mac, and it opened fine. Every time.

That's not as strange as it sounds. A lot of what an app does at launch only happens on a real phone. Mine had a list of those things right at the start: setting up iCloud, registering background work, subscribing to the phone's own performance reports, reading the iCloud key-value store. The simulator skips many of them on purpose. So the code at the center of launch was code I never ran while I was building the app.

## Remember instead of prevent

On August 16 I didn't know which of those it was. So I wrote something that didn't need to know.

The commit puts the idea in one line. Some crashes can't be caught, so instead of trying to stop them, remember them. Launch became a series of named steps, and before each one the app writes down where it is and saves that to disk straight away. If the app dies, the name is still there next time.

From there the next launch can act. If the previous launch never finished, the app opens in a safe mode that skips the optional steps. If the same optional step stops a launch twice, it's switched off until the next version. The steps that guard your data and your purchases are never switched off, because skipping those does more damage than a crash. The name of the step that failed is also sent back to me once, which was the only way I'd ever find out about a crash that never happens on my own desk.

I also moved everything the first screen doesn't need to after the first screen. iOS gives an app a limited time to put something up, and if it takes too long, the system closes it and files it as a crash. So the less that happens before the first screen, the better.

All of that was sensible. None of it was a diagnosis. It was a net, hung up because I couldn't see where the fall was.

## Twenty-two seconds of nothing

The next day there was a crash report from a real phone running 4.4.6. On August 18 I matched it against the archived build and turned the raw addresses into names of functions in my own code. The commit says it came out as one line.

But the number that changed the search came before that.

![CPU time of the whole phone compared with my app during the hang]({img}/cpu.png "The two figures from the crash report. My app's bar is there. It's just very short.")

If an app is slow because it's doing too much, its own processor time is high. It's busy, and it runs out of time. Mine was almost zero. The phone was busy with something else, and my app sat there.

So I'd been looking for the wrong kind of thing. Slow startup code, a heavy file, too much work before the first screen. What I needed to find was one line that stopped and waited for something that didn't answer.

Here's what the decoded report showed.

![The chain of calls from drawing the first screen down to the wait]({img}/stack.png "From the report, top to bottom. Each box called the one below it.")

While drawing the first screen, the app touched its backup service for the first time. Making that service meant asking for the app's iCloud container. That looks like making an ordinary value in code. Underneath, it sends a message to a separate system process that handles iCloud and waits for a reply. When that process doesn't reply, the code that asked simply stands still. There's no error to catch. It just waits.

It was in about the worst place it could be. It was on the thread that draws the screen, so nothing could appear. It was inside a piece of setup that only ever runs once, so anything else that needed the backup service queued up behind it. And it was in code that the simulator skips completely.

The line had a good reason to be there. In June I'd found that automatic backup only started if you had opened the backup screen at some point. People who never opened it never got backed up. So I made the app start the backup service at launch. The idea was right. Doing it while drawing the first screen was wrong.

## Making it impossible, not just wrong

The fix on August 18 wasn't a rule like "don't make the container on the main thread". Rules like that get forgotten. It was one place in the code that makes containers, and nothing else is allowed to.

That place is built so the work always happens away from the screen. Any code can ask it for a container, including code that draws the screen. The asking code steps aside and waits without blocking, and the screen goes on drawing. The backup service itself no longer touches iCloud when it starts. It does that the first time it actually backs something up.

![The first launch before and after the change]({img}/watchdog.gif "A drawing of the two orders, not a recording. Before, the screen waits for iCloud. After, nothing waits for iCloud.")

Six places in the app had been making containers on their own. All six now go through that one place. One of them was the sync engine, which also starts every time you come back to the app, so it could have caused the same freeze outside launch. A small script now rejects any commit that makes a container anywhere else.

The commit ends with a warning to myself. This path is skipped in the simulator, so 731 passing tests prove nothing about it. Don't ship without opening the app cold on a real iPhone.

## The net had a hole

While I was reading the report I found something worse about the net from two days earlier.

![Launch steps with and without a marker for the first screen]({img}/markers.png "The names are the real step names in the code.")

The guard wrote down a name before each step. Between the last step before the first screen and the first step after it, there was no name at all. That's exactly where this crash happened.

If the 4.4.6 crash had happened with the guard in place, the next launch would have found "tips" as the last name written, the step that sets up the little hints the app shows. It would have blamed tips. After two of those, it would have switched tips off for the rest of the version. The real cause would have kept freezing the app, and my own report would have pointed at the one part that was innocent.

So the gap got a name, first-frame, and it's one of the steps that can never be switched off. That wasn't the last thing the guard got wrong. It later counted the app waking up in the background, with no screen at all, as a launch that had stalled. That's in another post.

## 386 lines

The same afternoon I wrote the notes for the next version, 4.4.8.

There was a habit in the project. A version that didn't go out was absorbed by the next one, so its notes carried everything from the ones before it. That's reasonable when one version is skipped. Four had been.

![Line counts of the release notes from 4.4.3 to 4.4.8]({img}/notes.png "Counted from the files as they were on August 18.")

The first draft for 4.4.8 was 386 lines. Three minutes after committing it, I cut it to 84, keeping only what had changed in this version: the app freezing as it opened, recovering after a failed launch, and a sync fix.

The commit for the cut is honest about the cost. If only these notes go up, everything made in those four versions arrives without ever being introduced: the keyboard on the first screen, picture snippets, reading text from a photo, the share extension, copying from Control Center, the tidied settings. People would get all of it without being told any of it was there.

It also says what didn't get cut. The checks to run before shipping stayed as long as they were, because this build would be the first to carry all that code out of the building. Two new products had to be registered in the store, and the iCloud data layout had to be published before the app. Shorter notes didn't mean a shorter list of things that could go wrong.

## What I look at first now

The write-up I keep for this crash ends with three steps for next time.

- Look at the app's own processor time first. Near zero means it was waiting. Close to the total means it was really working. Those are two different hunts.
- Match the report to the archived build and decode it before guessing. This time that one step was enough.
- Read the decoded call chain from the bottom up. The last line is the one that called the rest.

The first one is the step that would have saved me the most. The net from August 16 wasn't wasted. It still sends me the name of the last step whenever a launch doesn't finish. But I built it because I couldn't see, and the report could have shown me if I'd read the number at the top first.

[ClipKeyboard is on the App Store]({app}). If it ever stalls on the way up for you, I'll at least get the name of the step it stopped on.
