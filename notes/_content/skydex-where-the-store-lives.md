---
title: The photos were never where I thought they were
description: Twice in one month I was wrong about where my app kept its one important file. Once the board came up empty. Once a safety net guarded the wrong folder.
date: 2027-04-18
app: SkyDex
page: SkyDex
store: 6802295390
tag: skydex
image: https://m1zz.github.io/SkyDex/img/en/og.jpg
---
On August 12 I opened my app and the board was empty. Every sky I had collected was gone. Nothing had crashed and nothing had been deleted. I had changed one line of settings that looked like a name, and it turned out to be an address.

I make [SkyDex]({app}), an app for collecting the colours of the sky. Each photo you take becomes a bead on a board, with an optional line you write about it. All of that lives in one file on your phone, plus a folder of the original photos next to it. That file is the only thing in the app that can't be rebuilt. The rest is maths.

This is about how often I was wrong about where that file was, and what each mistake changed.

![A table of six dates, with where I thought the file was and where it actually was]({img}/timeline.png "Three of the six columns are pink. Each one is a stretch of days when the code was right about something I was wrong about.")

## An address, not a name

Every iPhone app has an ID, something like com.example.AppName. I had been treating mine as a label. My first one was a placeholder, com.yourname.SkyDex, and on August 12 I changed it to my own so I could switch on Apple's weather service.

iOS uses that ID to decide which folder belongs to which app. A new ID is a new app, and a new app gets a new, empty folder. The skies were still on the phone, in the old app's folder, and the new app had no way to see them.

![Changing the app's ID points it at a new, empty folder, and the old one keeps the skies]({img}/new-id.gif "The three skies didn't move. The app did.")

I was lucky in one way. The old version of the app was still installed, and its folder still existed. Using Apple's developer tools from my computer, I copied the whole folder out, folded the recent changes into the main file and pushed everything into the new app. Three skies came back: two from August 11 and one from August 12, with their notes and two original photos.

The same day I wrote a rule at the very top of the readme, before anything else: don't change the app ID. Under it are the recovery steps, command by command, starting with "do this before you delete the old app, because deleting it deletes the folder too". The same entry ends with a sentence I'm glad I wrote down. As long as the collection lives in one folder on one phone, this kind of accident can happen again, and that part wasn't fixed yet.

Five days later I changed the name shown under the app's icon. The commit spells out that the display name changed and the ID did not. The ID isn't a name. It's where the store lives, and I'd moved it once and lost everything once.

## A safety net for the wrong folder

The day before the empty board, I had already been worried about the file in a different way.

The usual way to open the store in Apple's SwiftData crashes the app on purpose if the file can't be opened. For most apps that's fine during development. For an app whose whole value is one file, an app that can't start is an app you can't fix from inside. So on August 11 I opened the store myself, and if it failed, I moved the file aside instead of deleting it.

On August 20 I added iCloud, so the collection would survive a lost phone. That turned one attempt into four.

![The four steps the app goes through to open its file]({img}/steps.png "Step 3 is the only one that touches the file. For a day and a half it was touching nothing.")

The new step was the second one. If iCloud fails, the app tries the same file without syncing before it suspects the file at all. A missing permission or a badly signed build is a reason not to sync, and it's never a reason to move a person's photos out of the way. Without that step, one wrong setting in a build would have opened as an empty board.

The next night I was reading the log from a first launch. It began with hundreds of lines of database errors. They turned out to be harmless. iOS creates the shared folder but not the folders inside it, so the first attempt failed, and the database made the missing folder itself and tried again.

To stop that noise, I had to write down exactly where the file was. That's when I saw it wasn't in the app's own folder. It was in the shared one.

On August 18 I had added widgets. A widget is a separate little program, and to share anything with the app it needs a shared folder, called an app group. Once the app has an app group, SwiftData puts its file there by default. I hadn't noticed. The step that moved a broken file aside was still looking in the app's own folder. On a day the store wouldn't open, it would have moved nothing, and the app would have dropped straight to the last step.

So for a day and a half I had a careful four-step plan in which one step was guarding an empty room.

## A crash the build couldn't see

The same iCloud change had a quieter trap, and it's the one I'd warn anyone about.

iCloud sync wakes the app with silent notifications, and the app has to say in its settings file that it accepts them. Without that line, iCloud doesn't log a warning. It stops the app the moment it starts.

There's a handy way to put settings-file entries into the project's build settings, and I used it. It doesn't exist for this particular entry. Xcode saw a name it didn't know and quietly dropped it. The build succeeded, and the app died at launch. I only found out because I ran it in the simulator and opened the crash report. Now there's a real settings file in the project. The note beside it says the only proof is to open the finished app's settings and read them. A successful build proves nothing.

## What the last step says

The fourth step, opening in memory, was always the last resort. The app runs, but nothing you add is saved. Until November 2 it did that silently. You could take photos and write notes for an evening that would be gone the next morning.

Now it tells you, once, in every language the app speaks: "Couldn't open your records. Your saved records haven't been deleted. Anything you add now won't be saved, so please close the app and open it again." It's not a happy screen. It's better than an evening you lose without knowing.

## Moving it back

In December the file moved one more time, and this time on purpose.

Sharing a folder has a rule attached. If an app goes to sleep in the background while it still has a file in a shared folder locked, iOS ends it. In the crash reports this shows up as the code 0xdead10cc. The widgets never opened the store anyway. They only read a small summary the app leaves for them in the shared folder. So there was no reason for the store to be there.

On December 7 it went back to the app's own folder. After August I didn't want to do that with a plain move.

![How the file is moved from the shared folder to the app's folder]({img}/move.png "The main file is the last to arrive, so its presence means everything else already did.")

The move happens once, before the store is opened. Everything is copied first into a temporary spot next to the new location, the recent changes, the original photos and the main file, and only then renamed into place. The main file goes last, so if it's there, the move finished. If any copy fails, the half-made pieces are deleted and the app opens the old location for that launch, and tries again next time. The old files aren't deleted. They stay where they were as a backup. Three automated tests cover it: an old file that gets copied, a fresh install with nothing to copy, and a second launch that mustn't copy again.

The iCloud setting doesn't change. If you had sync on, it stays on.

## Where it is now

As I write this, the file lives in the app's own folder. The ID hasn't changed since August 12, and the readme still opens with the same rule.

The question I take from all this is "where does this setting send my data?" rather than "what does this setting do?" An app ID, a widget's shared folder and a build setting that didn't exist each looked like they had nothing to do with storage. Each one moved the file, or would have.

[SkyDex is on the App Store]({app}), and the board is free. With iCloud on, which is part of Pro, a new phone gets your collection back. The ID is still the one from August 12, and I don't plan to touch it.
