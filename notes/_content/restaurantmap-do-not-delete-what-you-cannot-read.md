---
title: The backup that could erase the backup
description: Every safety net in my restaurant diary had one path where it destroyed what it was meant to protect. In November I went looking for them.
date: 2027-02-21
app: Insaeng Matjip
page: RestaurantMap
store: 6755934548
tag: insaengmatjip
image: https://m1zz.github.io/RestaurantMap/img/en/og.jpg
---
Until November 2, if my app couldn't open its own database when it started, it deleted it. Every file. Then it made a fresh, empty one and carried on as if nothing had happened. The only trace was a line in the app's log, with a warning sign in front of it. It said this could not be undone.

That code had been there for almost a year. The comment above it gave the reason. If an update changed the shape of the stored data and the old files wouldn't load, the app would rather start clean than not start at all. From the inside, that looks like a fix. From the outside, you open your restaurant diary and it's empty.

I make [Insaeng Matjip]({app}), a map and diary of the restaurants you go to. Every visit, rating, photo and note lives on your phone, and on the paid plan you can back it all up to iCloud. This is about November, when I went through the code looking for every way it could lose your records, and found that nearly every one of them ran through something built to keep them safe.

![Eight ways records could be lost, and when each was closed]({img}/paths.png "Every row comes from a commit message or a code comment written when the hole was closed.")

## Don't delete what you can't read

The first fix was the plainest. On November 2 the app stopped deleting a database it couldn't open and started moving it aside instead. The files go into a separate folder named with the time, and the app starts a new store next to it.

![What the app did with a database it couldn't open, before and after November 2]({img}/quarantine.png "From the startup code on either side of the November 2 commit.")

If even the new store can't be made, the app runs on a temporary one held in memory for that session, and that had been silent too. So now it says so, once, when it opens. "Your saved records haven't been deleted. Anything you add now won't be saved, so please close the app and open it again."

Just after midnight I found the same mistake in a smaller place. You can add your own kinds of food, and the app keeps that list separately. If it couldn't read the list, it started with an empty one, and the next time it saved, the empty list replaced the one it couldn't read. A single update that changed how the list was stored would have been enough. Now the unreadable copy is kept to one side under its own name, so the next save can't erase it.

Those two commits don't say what led to them. The next round, three weeks later, does.

## Reading for the ways things disappear

On the morning of November 25 I did that properly, across the whole app. The commit that came out of it says so in its first line. I couldn't read the real crash reports, so this was found by reading code. It lists the places the app could crash, and then a separate list headed "places where records disappear".

The worst one was in restoring from a backup. Restoring did three things, and saved after each. First it deleted everything on the phone and saved. Then it added the records from the backup and saved. Then it attached the photos and saved. If the second step failed, because the backup file was damaged or the phone ran out of space, the first step had already been saved. You'd tapped "Restore" and ended up with nothing at all.

The fix was to make deleting and adding one change, saved once. If anything goes wrong, the whole thing is undone and the phone is exactly as it was before you tapped.

There were others on the same list. Moving photos from the app's old storage into the records had deleted the old files first and saved once at the very end. Now it saves after each visit and deletes the old file only after that. And if the restore couldn't download a photo because the connection dropped, it skipped that photo and carried on. Now it stops before it touches anything on the phone.

## The fix had a hole in it

An hour and a quarter later, a second read of that morning's fix found what it had missed.

Deleting and adding were now one save. Attaching the photos was still a separate one. So picture the phone running low on space, which is exactly when large photos are the first thing to fail. The records come back from the backup, the photos don't, and the restore stops there.

That's bad, but it gets worse at the next backup. To keep iCloud tidy, the backup removes photos that no visit refers to any more. After a half-finished restore, no visit refers to any of them. So the next backup, run from the same phone, would delete the photos from iCloud as well. On a new phone, those may well have been the last copies.

![A restore that runs out of space while attaching photos, the old way and the new way]({img}/restore.gif "A made-up example: 40 places and 120 photos in the backup, 32 places and 96 photos on the phone.")

At 12:28 the photos went into the same single save. Either the whole restore lands, records and photos together, or none of it does.

## That afternoon

At 3:55 that afternoon came a third round, and this one was about the backup.

Remember the temporary store, the one the app falls back to when it can't open the real one. In that state, the phone looks empty. If you tapped "Back up" from there, the app would happily upload that emptiness over your real backup in iCloud, and clean up all the photos that no longer belonged to anything. Restoring was broken in the opposite way. It would say it had finished, then everything would be gone the next time you opened the app, because nothing in a temporary store survives. Now both buttons refuse to run in that state and tell you to restart the app first.

The same thing could happen on a brand new phone. You install the app, go to Settings, and press "Back up" before "Restore from iCloud". The phone has nothing, so the backup becomes nothing. Now the app checks first. If the phone has no restaurants, or fewer than half of what the backup has, it stops and asks.

![The question the app asks before shrinking a backup, and when it asks it]({img}/ask.png "The alert text is the app's own English. The table is the rule copied from the backup code.")

There was one more path. Before it overwrites the backup, the app reads the old one, to compare and to skip photos that are already uploaded. If that read failed because you were offline, the app treated it as "there is no backup yet" and went ahead. Now a read that fails stops the backup, and only a backup file that's actually broken is allowed to be replaced. Old photos are deleted only after the new backup has been saved in full.

## Screenshots on a connected Mac

A week later, on December 1, I was making App Store screenshots for the Mac version. The screenshot mode clears the app's data and fills it with sample restaurants, so every language gets the same pictures. On a test build for the Mac, though, the app is connected to my own iCloud account. Clearing it there wouldn't only clear the Mac. It would clear every device signed in to that account.

So the sample scenes now open on a temporary store that's never connected to iCloud. Taking screenshots no longer touches anyone's real records.

## What it does now

If the database won't open, it's moved aside, not deleted, and you're told. If a list can't be read, the unreadable copy is kept. A restore is one change that either completes or leaves your phone as it was. A backup won't run from a temporary store, won't shrink your backup without asking, and won't treat a dropped connection as an empty account.

Nothing in that list is a feature anyone will ever see working. If it all goes right, you'll never know it was there. The warning on that first deletion was accurate, by the way. It really couldn't be undone. That's why it isn't there any more.

[Insaeng Matjip is free]({app}) for your first 30 restaurants. The iCloud backup is part of Pro. Before you trust it with a new phone, tap Restore first.
