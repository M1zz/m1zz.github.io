---
title: The backup fix that could have erased the backup
description: My app kept your whole backup in one iCloud record and wrote over it every time. Fixing automatic backup made that one record easy to lose, and it took four rules in one afternoon to close the hole.
date: 2027-01-31
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
At 12:26 on June 19 I fixed automatic backup so it would actually run. At 12:42 the next commit says that fix had made a worse problem bigger: a phone with nothing on it could now write that nothing over your real backup. The rest of the afternoon went to closing that hole, and the first two attempts didn't close it.

I make [ClipKeyboard]({app}), a keyboard for text you type again and again: addresses, account numbers, the reply you send every week. Those notes are the whole point of the app, so losing them is the worst thing it can do. This post is about the backup, which for most of this year was one record in your iCloud, overwritten every time.

## One record, two apps reading it differently

The backup was a single record with a fixed name in your private iCloud database. Every backup replaced its contents. There was no history.

On January 29 backups on the iPhone were failing with an error when saving the record. A single field in an iCloud record can hold about 1 MB, so I moved the notes out of plain fields and into file attachments, which have no such limit. The iPhone now wrote its notes to a field called `memosAsset` and, when restoring, looked there first and fell back to the old field `memos`.

The Mac app had its own copy of the backup code, and it wasn't touched. It kept writing to `memos` and reading only from `memos`.

![Which field each app wrote and read, January 29 to April 23]({img}/two-keys.png "From the two backup files as they were before April 23.")

So for almost three months the Mac couldn't see anything the iPhone backed up. It looked in the field the iPhone no longer used. And because it was the same record, when the Mac saved it filled `memos` and left the iPhone's `memosAsset` sitting there. Reading both files side by side now, an iPhone restoring after that would have looked in `memosAsset` first and found the iPhone's own older copy. A large Mac backup could also fail outright, since it still used the 1 MB field.

On April 23 I brought the Mac onto the same fields, with the same fallback for old backups and the same three retries the iPhone had. The same commit fixed a second thing: tapping Back Up right after opening the app sometimes did nothing. The app asked iCloud whether you were signed in when it started, and the answer arrived a moment later. A tap in that moment was treated as signed out. Now each backup, restore and delete asks again and waits for the answer.

## Turning automatic backup on

On June 1 I wanted notes from the iPhone to show up on the Mac without anyone doing anything. Automatic backup became on by default for anyone who had never set it, and the iPhone ran one backup soon after launch unless it had backed up in the last hour. The Mac restored by itself only when it had no notes at all, so it never wrote over anything.

That backup on the iPhone lived inside the backup service, and the service was only created when something asked for it. The usual thing that asked for it was the iCloud Backup screen. If you never opened that screen, the timer never started, the listener for changes never started, the launch backup never ran, and "Last backup" stayed frozen. That's what I fixed at 12:26 on June 19: create the service when the app opens.

## A record that anything can overwrite

Here is the problem the 12:42 commit describes. Delete the app and install it again, and the notes on the phone are gone, which is what a backup is for. But automatic backup now runs at launch. The phone has an empty list. It backs up the empty list over the one record that held everything. Then you tap Restore and get nothing back.

The fix at 12:42 was simple: if there are no notes, there is nothing to back up, so skip it.

Ten minutes later, at 12:52, a commit says that wasn't enough. Since the end of May a fresh install puts four example notes in the app, so you can see what it does before you write anything. A reinstalled app is a fresh install. The list isn't empty. It has four samples, and the backup would replace your notes with those four. The new rule: count only notes that aren't samples, and if there are none, skip.

At 13:41 came a third rule, because the second one still left a gap. Reinstall, see the four samples, write one new note before you think of restoring. Now there's one real note. The sample rule lets the backup through, and your backup becomes five notes. The third rule says an automatic backup may never cut the backup below half of what it already holds, as long as it holds at least four notes. A backup you start yourself could still do it. The same commit added three tests: an empty phone, a phone with only samples, and a sudden drop.

![Running a reinstall through each rule]({img}/rules.png "Worked out from the rules in each commit. The 120 is an example.")

The table is what those rules do with one reinstall, worked out by a short script that copies each rule. Start with a backup of 120 notes. Each row is the rule as of that time on June 19. Only the last row keeps all 120 through both steps.

![June 19, from the first fix to the dated copies]({img}/june-19.png "Commit times on June 19.")

## Keeping more than one copy

At 14:35 I changed the thing underneath. Every successful backup now also saves a dated copy, and the app keeps the newest fifteen. The Backup screen got a "Restore from a previous version" list showing each copy's date and how many notes it held. If a bad backup ever gets through all three rules, the copy from before it is still there.

![One record overwritten, compared with rules and dated copies]({img}/overwrite.gif "A drawing of what the code does, not a recording.")

The next evening, June 20, a backup you start yourself stopped being allowed to shrink things quietly too. If it would leave the backup empty, or below half, the app asks first and says how many notes there are now and how many there would be. Automatic backup still just skips. The Backup screen started showing how many notes the current backup holds.

On June 21, version 4.3.4 added a way out that doesn't depend on iCloud at all: export everything to a single file, and import it back. Importing merges by note and never deletes. Every place the app saves its notes started writing to a temporary file and swapping it in, so a crash in the middle of saving can't leave a half-written file. And the Back Up button stopped saying "done" when nothing had happened. It now says how many notes it backed up, or that there was nothing to back up, or that it skipped to protect the existing backup.

## What I'd check first

Reading the code for this post, I found the same path to an empty-list backup existed before 12:26. On June 15 the app had started offering to restore when it opened on a phone with no notes. Asking whether there was a backup to restore created the backup service, and creating the service started the launch backup. On a reinstalled phone, the offer to restore and the backup that could empty the record began at the same moment. The fix at 12:26 didn't create the risk. It made it reach everyone.

What stays with me is how reasonable each step was. Moving to file attachments fixed a real error. Turning backup on by default helped people with two devices. Creating the service at launch fixed a real bug. Each change made backup run more often, and a backup that runs more often writes over the only copy more often. The rules came after. The fifteen copies are what I'd build first next time.

If you keep anything in [ClipKeyboard]({app}) that you'd hate to type again, Export to File on the Backup screen gives you a copy that lives wherever you put it.
