---
title: Ten minutes of waves take up 231 MB once you open them
description: My sleep app froze when you pressed play. I had found the reason in June, written it down, and walked around it for five months.
date: 2027-02-17
app: Dalbit
page: Dalbit
store: 1626715109
tag: dalbit
image: https://m1zz.github.io/Dalbit/img/en/og.jpg
---
The file for ten minutes of ocean waves in my app is 9.6 MB. Before your phone can play the first wave, the way I had written it, that file had to be opened up into 231 MB. Nothing else on the screen could move while that happened. On the version people had in October, it took about two seconds.

Two seconds is a long time to stare at a button you've just pressed. It's longer when you're lying in the dark and the button is a moon.

I make [Dalbit]({app}), an app for falling asleep to sound. You pick a background like rain or waves, layer small sounds on top, such as water drops, birds or a singing bowl, and set a timer that fades it all out after you've gone. This is about one line of thinking in its audio code, and how long I kept it after I knew it was wrong.

![The file sizes of four sounds in the app, and their size once opened]({img}/sizes.png "Measured from the app's own sound files. The orange bars are what the old code built in memory before it played a note.")

## Packed and opened

An mp3 is packed tight. It throws away what your ear won't miss and stores the rest in a compact form. A speaker can't use that form. Before any of it comes out, something has to turn it back into plain numbers, one for each tiny moment of sound, for each ear.

For a high quality file that's 48,000 numbers a second per ear. My code kept each one in four bytes. Ten minutes of waves, opened that way, is 231 MB. That's about twenty-four times the file.

There are two ways to deal with this. You can open a little at a time, just ahead of where the sound is playing, and throw it away when it has been heard. Or you can open the whole thing at once, keep it in memory, and play from that.

Until November, the app did the second one. It has a real appeal. Once the sound is open, looping it is trivial and nothing can stutter because the disk was slow. The cost comes first, all of it, before the sound starts. And the code was paying that cost on the main thread, the same part of the phone that draws the screen and answers your finger.

## June: I named it, then stepped around it

On June 22 the moon stuttered. In Dalbit you swipe the moon sideways to move to the next sound, and it rolls across. Some of the time, the first frame of that roll caught.

I found the reason that morning and wrote it down plainly. The swipe called the code that plays a sound, that code opened the whole mp3 on the main thread, and for some tens of milliseconds the screen couldn't draw. It only happened sometimes because it depended on the length of the file, how many layers were playing, and whether the phone had read the file recently.

That's the right diagnosis. What I did with it was something else.

The roll takes 0.6 seconds. So I changed the swipe to update the colour and the name straight away, and to wait 0.62 seconds after your last swipe before loading the sound. If you swiped five times quickly, only the last sound would be opened. The comment I left says the block would now happen on a moon that had stopped moving, so nobody would notice it.

![Three timelines: the June swipe, pressing play in version 4.1.1, and pressing play now]({img}/wait.gif "A diagram. The two seconds come from a hang report on version 4.1.1. The June pause was described as tens of milliseconds and is drawn larger than that so you can see it.")

The roll got smooth. The pause didn't go anywhere. I had moved it to a moment where the screen was still, which made it invisible for a swipe. It did nothing for the moment when you press play and look at the moon, waiting for it to respond.

## October: I labelled it

In October I added logging and timing marks across the app, so I could see where time went. One of them went around the code that opened the background sound. Next to it I wrote that this was the single heaviest thing the app does.

So by October I had the cause written in a June commit and a label in the code calling it the heaviest step. The code under that label was unchanged.

## November 12: the two seconds

Then a report came back about version 4.1.1. People's phones had hung, and the report pointed at that function. You pressed play, the app opened ten minutes of 48 kHz stereo into roughly 230 MB, and the screen stopped for about two seconds.

The fix went in that night. The app no longer opens the background at all. It hands the file itself to the audio system, which reads it from storage as it plays. To loop it, the app queues the whole file twice. Each time one pass has been used up, it queues one more. There are always two in line, so the end of one pass meets the start of the next with no gap.

![The old way of looping and the new one]({img}/loop.png "Before, nothing played until the whole file was opened. Now the file is read as it plays, and one spare pass is always waiting.")

One detail took more care than the rest. Stopping the sound also tells the app that a pass has finished. If the app believed that, it would queue another pass after you had pressed stop. So every time the loop starts, it gets a number, and a pass from an older number isn't allowed to queue anything.

## November 21: the same habit, everywhere else

The background was one place. It wasn't the only one.

On November 21 I went after a crash that happened when you tried out sounds, one after another, in the screen where you build a mix. The layers had their own copy of the same habit. Every sound you added was opened in full and stored in a cache, so the next time would be quick. Nothing ever emptied that cache. The fix's description says it in so many words.

![The sounds you can layer, and how much memory each one takes when opened in full]({img}/studio.png "Measured from the app's files. City Rain alone is close to ten minutes long.")

Most of those sounds are a few seconds of water dripping or a bird. They cost almost nothing. City Rain is nearly ten minutes, and opened up it's 205 MB. Add the layers up and they come to 482 MB, and all of it could still be sitting in memory next to an opened background and an opened single sound. The commit puts the whole library, opened, at about 3.8 GB. Each layer now keeps its own file and reads from it as it plays, the same as the background.

The same afternoon I found the single-sound path did it too, so it went as well. And taking all those big copies out showed two crashes they had been standing in front of.

The first was about timing. When a layer finished a pass, the next pass was arranged from a background thread, and that code wrote into the list of active layers. If you added or removed a layer on the main thread at that same instant, two parts of the app were changing one list at once. That can crash. Now the next pass is arranged on the main thread too.

The second was about format. Most of the app's files are 44.1 kHz, a few are 24 kHz, and a few are 48 kHz. The background player was wired up once, for the format of the first file it played. Skip to a background with a different rate and the wiring no longer matched the file. Now the app checks, and rewires the player when the format changes.

I also moved the step that switches on the phone's audio session off the main thread. It's quick most of the time, but it isn't guaranteed to be.

## Making it prove it

None of these crashes would happen to me in a quick test. You'd have to skip through sounds many times, or play for a long while.

So I wrote tests that do that. One plays sound and skips to the next one twenty times. One plays for 100 seconds, long enough to get past the point at about a minute where the app dims the screen for the first time. One lets a real phone lock itself, which it does after about a minute, and checks that the app is still alive and playing 90 seconds in. They passed on the simulator and on an iPhone 16 Plus.

This is a sleep app. If it breaks while you're awake, you see it and you open it again. If it breaks after you've fallen asleep, nobody sees it. The sound just ends, early, and the morning doesn't tell you when. That's the case those long tests are there for.

## What is left

On December 6 I went back to the hang reports. There were two. The one from 4.1.1 is this story, and it was already fixed. The one from 4.1.0 has no trace of the app's own code in it, so I can't say what it was.

There's a warning above the code that plays a sound now. It says not to open sound files in full, and it gives the size of the longest one to make the point. The layers have one like it, with the 230 MB in it. The June version of me had all the facts and chose to hide the pause. A number written above the code is harder to walk around.

![Dalbit today: the moon you press to play, and the screen where you layer sounds]({img}/app.png "Today's app.")

[Dalbit is free to download]({app}). Add City Rain, nearly ten minutes of it, and press the moon. These days there's nothing to open before it starts.
