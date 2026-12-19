---
title: Every safety net I built brought back what you deleted
description: I built backups so nothing would ever be lost. On four devices, they turned into ways for deleted to-dos to come back. The fix was to sync the deleting itself.
date: 2027-04-14
app: Rainbow of Desire
page: ScheduleDensity
store: 6755280882
tag: rainbow-of-desire
image: https://m1zz.github.io/ScheduleDensity/img/en/og.jpg
---
Delete a to-do on your iPhone. A moment later, on your iMac, a window opens: some things have gone missing since last time, would you like them back? Press yes, and the to-do you just deleted is back on all four of your devices. If you press yes on two of them, you have two.

That window was mine. I built it on October 12 at 5:59 in the evening so my app would never lose anything. At 11:30 the same night I committed the fix for what it did on four devices.

I make [Rainbow of Desire]({app}), an iPhone app that draws how full your weeks are, with a to-do list beside it. It has a Mac version, and the two share one list through iCloud. This is about the autumn when sync finally worked, and the problem turned upside down.

## First it wouldn't cross, then it wouldn't stay gone

For most of September the trouble with sync was that things didn't arrive. Once they started arriving, the complaints changed direction. Things I deleted came back. One copy of something became two.

Early on, on September 3, "I deleted it and it keeps showing up" turned out to have a simple cause on the iPhone. There were four places to delete a to-do, and they did different things. The long-press menu removed the to-do and left its steps behind, along with the line it had drawn on the rainbow. That line lived only on the iPhone, so it showed there and nowhere else. I made all four places go through one function, which removes the rainbow line first and the to-do second.

The same day I found that deleting an event quietly skipped iCloud in three situations: sync turned off, iCloud out of reach, or a missing record name. The phone deleted its own copy anyway. The copy in iCloud stayed and came back on the next sync. Now the app deletes from iCloud first and only then from the phone, and if iCloud can't be reached it doesn't let you delete at all.

That was one device losing track of its own deletions. The harder version needed more devices.

## Three nets

Over the next weeks I added things whose whole job was to stop data disappearing.

On September 2, after a night when sync had been broken, I'd added a safety net for to-dos. When the app opened, it saved a copy of the list to a file. If the list ever opened completely empty, it put the copy back.

There was an older one too: a manual iCloud backup and restore for events.

And on October 12 I added the biggest one to the Mac. I called it the vault. Before every update and once a day it copies the store file whole. Every time you save, it writes everything to a backup and puts that in iCloud Drive as well. And when the app opens, or when iCloud changes something, it compares what's there with the last backup. If something is missing, it asks whether you want it back.

Each of these was reasonable on one device. Each of them had the same blind spot. None of them could tell "a person deleted this" from "this disappeared".

![Each net, and what it did on the other devices]({img}/paths.png "All three were built to protect a list. None of them knew the difference between lost and deleted.")

On one device that mostly doesn't matter. You deleted it, so you won't press the button to bring it back. On four devices it matters a lot. Delete a to-do on the iPhone and the deletion syncs to the other three. To each of them, a to-do has vanished. The vault does exactly what it was built for. It notices and offers to restore it. The old event restore could put deleted events back on all four devices.

## Two lists that weren't the same list

The same evening I found something else that made the devices disagree.

On September 2, while I was working out how to charge for using two devices together, I'd added a rule: a to-do written on a device that hadn't paid wasn't shown on the other side. The rule hid things rather than blocking them, because the sync engine can't send in one direction only.

By October sync was free. The rule was still there. So at 6:11 p.m. on October 12 the Mac and the iPhone were each showing only the things they had in common. Two devices on one account, each with a different list, and nothing to tell you why. I removed the rule on both sides within two seconds of each other.

## Writing the deletion down

At 11:30 that night the fix went into both apps, nine seconds apart. It's a new kind of record I called a deletion mark.

When you delete something on one device, the app writes a small note: what was deleted, when, and on which device. The note goes through iCloud like everything else. Before any of the nets bring something back, they check for a note. If there is one, they don't ask. A person deleted it.

![Deleting a to-do on one of four devices, with and without marks]({img}/marks.gif "Without the mark, the other three see something missing. With it, they see something deleted.")

Two details took most of the thinking.

The mark is written automatically for anything deleted on that device's main list. I don't call it by hand from every delete button. There were already several places to delete things, and if I missed one, that one place would quietly bring things back.

And the mark is not written when the app deletes a duplicate. When two copies of the same thing are merged, one is removed but the thing still exists. If that removal left a mark, the mark would cover the copy that stayed, and if that copy were ever really lost, the vault would never notice.

The other nets got the same check. The empty-list restore skips anything with a mark and checks again just before it puts anything back. The vault, when it finds something missing, waits sixty seconds and compares again before it asks. When you press restore, it compares once more and brings back only what it showed you. The old manual event restore was hidden, and its uploads stopped.

## The other direction: one became two

Duplicates came from the same place as resurrections. Two devices each hold a copy of something, and both copies come down as separate records.

The app has had a clean-up step for that since September 2. It looks for planned blocks with the same title, on the same day of the same week, and keeps one. (Today, if one of them has a review written on it, that one stays, because a person touched it.)

On October 12 I found that rule deleting real plans. Two meetings on the same Monday, one at 10:00 and one at 3:00 in the afternoon, both called "Meeting". Same title, same day, same week. The clean-up kept one and deleted the other, every time the app opened, and since it was a real deletion, it spread to every device.

![The clean-up rule from September and from October, run on the same four blocks]({img}/dedupe.png "The rules are copied from the app's code. The September rule deletes a meeting that someone meant to have.")

The fix was to add the start time, to the minute. If two devices upload the same plan, the times match. If a person made two meetings, they don't.

## Eighteen seconds

That left one assumption I didn't notice until December. The clean-up ran once, when the app opened.

On December 10 the Mac opened and ran its clean-up. Eighteen seconds later another device's copy of everything arrived: 53 to-dos, 71 blocks, plus categories and projects. The clean-up had already run. So the to-do board showed the same projects and the same to-dos twice, and would until the next launch.

![December 10: what arrived after the clean-up had finished]({img}/late.png "Old: clean up once at launch. New: after every batch from iCloud, wait twenty seconds and clean up again.")

Since December 10 the Mac's code also cleans up after changes come in from iCloud. It waits for twenty seconds of quiet first, because sorting duplicates while a batch is still arriving means choosing between copies when you've only seen half of them.

Between those two dates there was a cousin of the same bug that was worse. On November 28 the Mac app was crashing as soon as it opened. A screen that drew the day built a lookup table assuming no two pieces had the same ID. When two pieces with the same ID turned up, the assumption broke and the app stopped. I changed it to keep the first one and move on. A screen should never be the thing that finds a duplicate.

## What a deletion is

When I started, a deletion was the absence of something. Something was there, now it isn't. On one device that's enough, because the device that deleted it remembers.

With four devices, an absence on one of them could mean anything: deleted here, deleted somewhere else, not arrived yet, lost. Every net I'd built read every absence as "lost", because losing data was the thing I was afraid of. The data that actually caused trouble was a fact I hadn't stored at all, that somebody meant to remove it.

So now the fact travels on its own. It has a key, a time and the device it came from, and it goes through iCloud like a to-do does.

[Rainbow of Desire is on the App Store]({app}). The vault is still there, and it still asks. It just doesn't ask about the things you threw away.
