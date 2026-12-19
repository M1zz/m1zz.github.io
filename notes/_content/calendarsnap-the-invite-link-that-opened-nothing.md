---
title: The invite link that opened nothing
description: I built a way to share a child's schedule with a second phone, twice. Then the invite kept failing, and every cause I fixed was standing in front of another one.
date: 2027-02-15
app: Kids Schedule
page: CalendarSnap
store: 6789881830
tag: calendarsnap
image: https://m1zz.github.io/CalendarSnap/img/en/og.jpg
---
You paste a link into a chat and send it. The other person taps it. A web page opens, says something about access, and that's the end of it. The app the link was meant for never starts. They write back that nothing happened, and on your side the link looks perfectly fine.

I make [Kids Schedule]({app}). You take a photo of the monthly calendar or the notice that comes home from daycare, and the app reads the dates and turns them into a schedule with reminders. One person usually takes the photo. Two or three people need to know about the field trip. So in July I started building a way to invite someone else to see, and edit, the same schedule.

This is about the months between "sharing works" and "sharing works on the other person's phone".

![An invite travelling from a chat to the other phone, stopping at four different places]({img}/flow.gif "Each stop is one cause I found and fixed. They were all there at once.")

## The same feature, built twice

The first version is dated July 14. It uses Apple's iCloud sharing. All the children and events go into one shared space in the owner's iCloud, and a sync engine keeps every phone in that space up to date. The person you invite can add and change events, not just look.

It didn't go out right away. The app kept shipping from another line of work: adding an event by pasting a text message in mid-July, and reading calendars photographed sideways in August.

On the morning of August 20, on top of that August release, I built the same feature again. It had a different shape. One main record with all the events hanging under it, synced when the app opens, shortly after you save, or when you tap Sync now. No push, so not real time. About nine hundred lines in two new files.

Eighty minutes later I merged the August release into the July branch. Twenty minutes after that I merged the second version in too, and the commit says what I kept: "documents only, old implementation excluded". Two sync systems on the same data would have fought each other. The July code stayed.

The August version did leave one thing behind, its privacy policy. The old policy said no data ever left the phone, and that stopped being true the moment sharing existed. The August text was more honest, so I took it, and corrected it in the same merge. It said children's profile photos weren't shared. In the July code they were.

![Two lines of commits, one for each version of the feature]({img}/branches.png "Every commit on each line. The second version was merged as documents only on August 20, then removed again on October 25.")

Dropped wasn't quite gone. In October the next round of work, including translation into 23 languages, started from the August commit. So the second version rode along inside that branch for three more weeks. The merge on October 25 had to remove it a second time.

## Not that Family Sharing

In the July version the setting was called Family Sharing. Apple already has a feature with that name, for sharing purchases between family members' Apple accounts. About an hour after the first commit, I renamed mine. "Family Sharing" became "Schedule sharing", "Invite family" became "Invite to view together", and the note underneath now said it has nothing to do with Apple's Family Sharing, and that you can invite anyone: a partner, grandparents, a babysitter.

The names inside the code didn't change. Only the words people read.

That afternoon the invite window, Apple's standard sheet for choosing who to share with, opened and vanished in the same moment. Settings is already a sheet sliding up over the app. I had stacked Apple's sheet on top of it in a way that made the system think something was already being shown, so it cancelled the new one. The fix was to stop wrapping Apple's window and hand it straight to the top screen.

That one I could see on my own phone. The rest happened on someone else's.

## The door was locked

![The note under the sharing setting in three versions]({img}/note.png "From the strings in the code. The KakaoTalk advice arrived last.")

A shared space in iCloud has a rule for who may come in: only the people the owner invited by name, or anyone with the link. My code made every share invited-only. The July rename even added "anyone with the link" as a choice in Apple's window, but the share started out closed, and nothing told you that this mattered.

Invited-only works if you pick the person in Apple's sheet by phone number or email. It doesn't work if you copy the link and paste it into a chat, which is exactly what the note under the setting suggested. The person who taps that link isn't on the list. iCloud's web page stops them, the app never opens, and the code that accepts an invite never runs. There was nothing in the app to look at, because the app was never asked.

The second cause was in the accept code itself. It began with two quiet exits. If the link belonged to some other app, return. If this phone was already an owner, return. The second check was meant for one case, you tapping your own link. But tapping "Invite to view together" even once, just to see what it does, made your phone an owner. So someone who had peeked at the invite screen, and later got a real link from the other parent, tapped it and got nothing. No message, no error.

The third cause was timing. Right after you join, the shared space isn't always visible yet. The code looked once, found nothing, and stopped. You could join successfully and see zero events.

The fix for all three is dated September 1. New shares open to anyone with the link, and an old invited-only share opens up the next time it's used. Each quiet exit now says why it stopped: this is your own link, or you're already sharing your own schedule, or you're already in this one. Anything else shows the system's own error, so an iCloud account that isn't signed in looks different from a permission problem. After joining, the app looks again every one and a half seconds, up to four more times, before it settles for "nothing yet".

![Six failure cases and how the July, September and October versions handled each]({img}/failures.png "Read from the commit messages and the accept code of each version.")

That fix sat apart from the line I ship from. It reached it on October 13, the same day as the next one.

## The notebook said it was done

On October 13 sharing failed on a real second phone. The invite went through. The phone joined. No events came.

To avoid uploading every event every time you save, the owner's phone keeps a small notebook. For each event it writes down a fingerprint of what it last sent. When you save, it compares and sends only what changed. That's cheap and sensible as long as the notebook and the server agree.

They didn't agree. iCloud keeps two separate worlds for an app, one for builds that are still being developed and one for the version people get from the App Store. My phone had been running development builds, and those had uploaded everything into the development world. Then it ran the real app, which talks to the other world, and that world was empty. The notebook said everything had been sent, so there was nothing to send. The owner's phone was content, the server was blank, and the invited phone faithfully downloaded nothing.

![Five events marked as sent on the phone, present on the development server, missing from the App Store server]({img}/notebook.png "The phone's marks were true for one server and false for the other.")

So starting a share no longer trusts the notebook. It blanks every fingerprint and sends everything again. It keeps the list of events it has seen, so an event you deleted still gets deleted on the other side.

The same day found a relative of this. Upload errors were being swallowed. That's fine for a dropped network, because the sync engine tries again by itself. It isn't fine when the server refuses the records outright, for example because the record types were never published to the App Store world. My own to-do list had that step written down as manual, required, and the number one reason sharing would fail. If it was skipped, the app said nothing about it. Now that kind of error appears on screen, with its code.

The owner problem also came back from the other direction. Stopping a share didn't reset the phone's role, and a share that failed to be created left you an owner anyway. Both now reset. And if you own a share that nobody has joined yet, and you tap someone else's link, the app folds up your empty share and joins theirs.

The chat problem got one more line too. The note under the setting now says a text message is the surest way to send the link, and if it came through KakaoTalk, to press and hold it and open it in Safari.

## Shared schedules now reach everyone

That's the line that went into the notes for version 1.0.5, in the last week of October. It was the plainest way I could find to say that they hadn't before.

Looking at the six cases now, none of them is in the part I had worried about. What happens when two people change the same event, which save wins, how to avoid doubling every event when someone joins with a schedule of their own: those were in the July code from the first morning. Every failure was at the edges. The window, the door, the first step inside, the empty room on the other side. Each one looked like the whole problem when I found it.

Today, starting a new shared schedule is part of Pro. The person you invite doesn't pay, and anyone who was already sharing before that change kept it.

If you try it with [Kids Schedule]({app}), send the invite as a text message. A link in KakaoTalk works too now, as long as it opens in Safari.
