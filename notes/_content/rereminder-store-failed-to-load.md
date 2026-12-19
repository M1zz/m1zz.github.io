---
title: For six weeks nothing was saved, and nothing said so
description: One person wrote that templates weren't saving in my timer app. The cause was a permission I had added for a different feature, 45 days earlier.
date: 2027-03-29
app: Rereminder
page: Rereminder
store: 6752551268
tag: rereminder
image: https://m1zz.github.io/Rereminder/img/en/og.jpg
---
You teach a forty-minute class every Tuesday. You set the timer once, with a bell ten minutes before the end and another at five, and you tap Save so you never have to do it again. The app says "Saved". Next Tuesday you open it and the dial is back at its default, with nothing in the list.

That was my app between July 19 and September 2. It wasn't losing some saves. By my own notes from the fix, it wasn't keeping any.

The app is [Rereminder]({app}), a timer that rings before the end as well as at the end. Its templates are saved setups, and its history is a list of the timers you've run. For 45 days neither one reached the disk, and the app showed no sign of it.

![Saving a setup before and after the fix]({img}/saved.gif "Drawn from the fix notes: the app said Saved either way, and only one of the two kept anything.")

## One report

On September 2 I followed up a message that said templates weren't being saved.

The report pointed at the save button, and there was something wrong near it, which I'll get to. But the save button was not the main problem. The place it saved to had not been opening at all.

An app like this keeps its records in a small database on the phone, which I'll call the store. Opening the store is the first thing the app does. If that fails, everything built on it keeps running and nothing it writes lands anywhere. My app's only reaction to the failure was one line of text in the developer console, a window that exists on my Mac and on nobody's phone. The line was "Store failed to load".

## A permission for something else

The cause was six weeks old and had nothing to do with templates.

On July 19 I added a feedback form, so people could write to me from inside the app without opening Mail. The form sends through iCloud, and for that the app needs iCloud permission. I added the permission, and the form went out.

The store is built on Apple's own storage framework, and I had opened it the short way, with every option left on its default. One of those defaults is called "automatic". Without iCloud permission, automatic means the records stay on the device. With it, automatic means the framework gets ready to sync those records to iCloud.

Syncing has requirements about how the records are described, and mine met none of them. So the framework refused to open the store at all.

![The chain from one permission to a store that won't open]({img}/path.png)

I hadn't asked for sync and I hadn't touched the storage code. One line in a permissions file, added for a form, changed what a default meant in a different part of the app.

![The three rules for synced records, and how my records compared]({img}/rules.png "The right-hand column is the change I made in November.")

## Nine version numbers

The store stayed shut for six weeks, and I kept working the whole time.

![The 45 days the store was shut, with the version numbers set during that time]({img}/dead.png "115 commits fall between the two vertical lines.")

Nine version numbers went by in that stretch. Some of the work was on the very features that were dead. On August 22 I built a feature where the app notices you using the same setup on different days and offers to save it. On August 30 I rebuilt the paid plan around one sentence, and put it at the top of the paywall: "The app remembers your setups."

By the record, when I wrote that headline the app had not been able to remember a setup for six weeks.

I don't know how I missed it. I can only tell you what the conditions were. The timer itself doesn't use the store. It counts down, rings and buzzes without it, so the main thing the app does was fine. And the save button gave its usual answer. It showed "Saved" as soon as it had tried, and didn't check whether anything had been written.

## The second cause was three days old

The thing I found near the save button was real too, and it was much newer.

When I made saving a paid feature on August 30, I had to stop free users from saving. The app already had a cap on the number of templates, with a loop that deleted the oldest ones past the cap. So I set the cap for free users to zero.

Look at what that loop does with a cap of zero. A new app comes with five starter templates: a presentation, a mentoring session, a study block, exercise and a meeting. Starting any timer calls the save function. The function adds the new setup and then trims the list down to the cap. For a free user that meant deleting all of it, starters included.

![The save function before and after, run on a free user's five starter templates]({img}/sweep.png)

I had meant "you can't add to this list". What I wrote was "you may not have a list". Free users were supposed to see their existing templates with a lock on them, and for three days in the code, starting one timer wiped them out.

The fix moved the check to the first line of the function. A free user now leaves before anything is added or removed. The cap is 100 for everybody, and it no longer has anything to do with paying.

## Making it say something

The store fix itself is short. I stopped using the default and told the framework plainly: this store stays on the device, don't sync it.

Then I went after the silence, which had cost more than the bug.

The save function now reports whether the setup is really there, and "Saved" appears only if it is. I also wrote a test that opens the same store the real app opens and checks that it's a file on disk. It has to check that specifically. If the store can't open, the app falls back to keeping records in memory for that run, so it doesn't crash and the timer still works. A store in memory accepts every save and looks healthy until you quit. A test that only asked "did saving succeed?" would have passed for all 45 days.

There's a gap in that fix, and it took me two more months to see it. The fallback I added on September 2 printed a warning to the same console that nobody can read. If it ever kicked in, the user would again be typing into an app that was going to forget. On November 2 I gave it a voice. If the app opens on the temporary store, it tells you once, in every language the app has, that your saved records are untouched and that anything you add now won't be kept.

## Doing what the default wanted

In September I wrote myself a warning never to turn sync on for this store. In November I turned it on.

The warning was right about the order. The permission was never what needed changing, the records were. So on November 11 I changed them to follow the three rules. The unique mark came off the ids. Nine fields got starting values, and the link from a template to its runs was allowed to be empty. Then I opened the store against the user's own private iCloud, by name. Templates and history now follow you to a new phone.

![The three places the app tries, in order, when it opens its store]({img}/order.png "The quoted text is the alert the app shows.")

It still doesn't trust that step. If iCloud can't be used, the app opens the same file locally, and if that fails too, it uses memory and says so.

There was one more move. In early December I went through the crash reports that phones send back, and one of them was the system shutting the app down for holding a database file locked while going to sleep. The file sat in a folder shared with the widgets, and iCloud sync had been writing to it in the background. On December 8 I moved the file into the app's own folder. The app copies it across once, on the first launch, and leaves the old one where it was as a backup.

## What I check now

I ended up fixing three different silences in this one. There was a default that changed its meaning when something unrelated was added, a button that reported success without looking, and a safety net that caught the fall and told nobody.

A form for hearing from users is the reason the store broke, and a message from a user is how I found out. I still don't know whether anyone else noticed in those six weeks and just stopped saving.

[Rereminder]({app}) is free to download. If you save a setup, quit the app completely and open it again. It should still be there, and there's now a test that does the same thing every time I change the code.
