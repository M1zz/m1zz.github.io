---
title: Five things I blamed before I found the setting I'd made myself
description: My Mac and iPhone apps stopped sharing to-dos. In one hour I found five real problems. The root was a setting I'd chosen five weeks earlier to fix another bug.
date: 2027-03-27
app: Rainbow of Desire
page: ScheduleDensity
store: 6755280882
tag: rainbow-of-desire
image: https://m1zz.github.io/ScheduleDensity/img/en/og.jpg
---
On the night of September 1, my Mac had one to-do on it and my iPhone had four. They were signed into the same iCloud account and running apps that were meant to share one list. Neither side showed an error. Each simply thought its list was the whole list.

I make [Rainbow of Desire]({app}), an iPhone app that draws how full your weeks are, with a to-do list beside it. At the time it had a Mac sibling that was a separate app, and the two were supposed to pass plans and to-dos back and forth through iCloud. This is about the hour I spent finding out why they weren't, and how many true things I found before I found the one that mattered.

## A list that wins and a list that loses

The plans were getting through. The iPhone's log said it had pulled down 4 routines and 8 planned blocks from the Mac, exactly the numbers the Mac had sent. Only the to-dos were stuck, in both directions.

The first cause I found was real. On the iPhone I had split the data into two local stores, one for plans and one for to-dos, and pointed both at the same private iCloud database. Apple's sync engine supports several stores in one app only when each goes to a different kind of database. Put two on the same one and one of them quietly loses. No error, no log line. Plans had won. To-dos had lost.

The Mac had briefly been built the same way and I had already pulled it back to one store at 10:55 that evening. At 11:04 I did the same on the iPhone and left a note in capitals: don't split this again.

That should have been the end. It wasn't. Merging the stores meant both apps now wrote the same records, and the records didn't match.

## Twenty-seven boxes the iPhone didn't have

Think of each to-do as a row in a spreadsheet that lives in iCloud. Each app has its own idea of which columns that sheet has. In August I had added a feature to the Mac that let a to-do carry a sharing plan: who needs to hear about it and by when. It added 13 columns to a to-do, 13 to a planned block and one to a category. Twenty-seven in all. The iPhone had none of them.

That was dangerous in a quiet way. The to-do list saves constantly. If the iPhone saved a row without those columns, it could wipe out what the Mac had written there, and it would never know. So the same commit added all 27 to the iPhone, as storage only. The iPhone wouldn't show them. It would just stop erasing them.

Still nothing moved. Worse, by the time I found the real error the iPhone was showing 0 routines and 0 blocks. The plans that had been crossing earlier had stopped as well.

![The night of September 1, step by step]({img}/night.gif "Every step is a commit from that night, with its real time. Each one found something true. Only the last one was the root.")

## Asking the server, and getting no answer

The next idea was that the server didn't know about the record types at all. iCloud has two rooms for an app's data, Development and Production. In Development, the server creates new columns and record types by itself the first time an app writes them. In Production, where App Store builds live, it doesn't. Someone has to press a button in a web console to copy the layout over.

So at 11:18 I added a check to the app's settings. It asked the server about each of the six record types, one query each. If a type was missing, the server would say so.

Four minutes later all six came back with the same error, "invalid arguments". The check needed a search index the server had never built, because the sync engine doesn't search. It just asks what changed. A test that fails the same way whether the answer is yes or no isn't a test.

I rewrote it to read every record in the zone and count them by type. That turned out to be the better question anyway. "Does this type exist?" matters less than "what's actually up there?" Zero to-dos on the server means the Mac never managed to send any. Some on the server and none on screen means the iPhone can't read what arrived. Those are fixed in completely different places, and in the app they both looked like an empty list.

## Opening the envelope

At 11:28 I started writing down what the sync engine reports about itself. It announces every attempt to set up, to download and to upload, and whether it worked. The upload failure said `CKErrorDomain Code=2 "(null)"`.

Code 2 means "partial failure". It's an envelope. The real reasons are inside, one for each record that failed. I had been printing the envelope. At 11:39 the app started opening it and counting the reasons by type.

Six minutes later the log said this:

> Cannot create or modify field 'CD_isManualWeight' in record 'CD_BacklogItem' in production schema

and right under it:

> Never successfully initialized and cannot execute request

## The field I had been told not to touch

`isManualWeight` was a single yes-or-no column on a to-do. I added it on August 23 for a feature that let you set what share of a job each step was. The next day I replaced that feature, and the column became useless. I left it in, with this note above it:

> No longer used. It's in the CloudKit schema already deployed and shared with users and the Mac app, so it can't be deleted. Don't read or write it.

That note was the reason I had never looked at it again. It was also wrong. The server had never heard of `isManualWeight`. It had never been deployed. The note was a guess about the server, written down as a fact, and I had believed it for eight days because it sounded careful.

The second log line was the bigger surprise. I expected the server to refuse the one row with the unknown column and carry on with the rest. It doesn't. One unknown column makes the whole sync engine fail to start. Nothing goes up and nothing comes down. Plans, routines and to-dos, all held up by one column that no screen used.

![How one unknown column stops everything]({img}/one-field.png "What I expected on the left, what happened on the right. The error only shows up if you open the envelope.")

## Whack-a-mole

At 11:45 I built a tool to find every column like it at once. It pulled down what the server had for each record type, read what the app thought each type had, and subtracted. Then I started deleting.

At 11:51, on the iPhone, I removed `isManualWeight` and the 27 sharing-plan columns I had added 47 minutes earlier. They weren't on the server either. At 11:54, on the Mac, I removed `isManualWeight` too. The Mac actually used the 27, so I couldn't delete them there. I marked them as not saved, so the screens still worked but a sharing plan would vanish when you quit the app. I was breaking a feature to get sync back.

Look at that from a step back. Every time I changed the app's columns, I was editing my side of a spreadsheet whose other side only changed when a human pressed a button in a console. I could delete my way to a match. The next new column would break it again.

## The setting from July

At 11:57 I wrote the commit that says what was actually wrong. Both apps had a setting that forced them into Production, even in the test builds I ran from my own desk.

I had put it there myself on July 27. The Mac app from the store wrote to Production. My iPhone test build read from Development. They were the same container but different rooms, so the iPhone couldn't see a single plan from the Mac. Pinning the test build to Production made them meet. It fixed that bug at 1:37 in the morning and I moved on.

It also meant my test builds were now running against a server that never adds a column on its own. Every column I added while building a feature was a column Production didn't know, until I remembered the console. Sync didn't break the day I made the setting. It broke the first time a test build wrote a column I'd forgotten. `isManualWeight` was one of those, added on August 23.

The July note even warned me, just about the wrong thing:

> Because of this setting, debug builds read and write real user data.

![Two rooms, and the build I had pinned to the wrong one]({img}/rooms.png "App Store builds always use Production. The setting only decides where my own test builds go.")

So I flipped it back to Development. New columns now appear on the server the moment a test build writes them. My test builds stop touching real data, which the old note had worried about. On the Mac, the 27 columns went back to being saved, and on the iPhone they came back as well, six minutes after I had deleted them.

![Twenty-seven columns, on and off, in two apps]({img}/fields.png "Each cell is a commit. On the Mac they lasted a month. On the iPhone they came and went twice in about two hours.")

## The part that a setting can't fix

That still left the store. App Store builds always use Production. Flipping my setting didn't change that. It moved the problem from my desk to release day.

An hour later I found the next trap. The server only creates a column after an app has actually written a value into it. An empty optional field, like a deadline nobody has set, isn't sent at all. So it never shows up in Development, and when I copy Development to Production it isn't there to copy. Then, months later, the first person who sets a deadline makes their app send a column Production has never seen, and their sync stops. Quietly, and only for them.

![A filled field makes a column, an empty one doesn't]({img}/sample.png "Using the app by hand doesn't catch this. You'd have to remember to fill in every field once, on purpose.")

Trying every feature by hand before release wouldn't catch it. It's too easy to miss one, and you can't see the one you missed. So at 12:54 I added a debug-only button that makes one sample of every kind of record with every optional field filled in, waits for it to upload, and deletes it. The records go away. The columns stay. Then the console button copies a complete layout.

## Three weeks later

On September 28 I was reading logs again.

> Cannot create or modify field 'CD_sessionStartsRaw' in record 'CD_Routine' in production schema

The Mac version in the store had a new column for the default times of meals. Production didn't have it. 146 records failed in one batch, and the Mac had stopped sending and receiving. The newest to-do from the Mac on my iPhone was from September 22 at 9:36 in the morning.

Same column problem, same silence. The difference was that I already knew which line to look for, and the to-do list I wrote that afternoon was four lines long: run the sample button, deploy in the console, open the store version and check the log, and add a step to my release checklist that asks whether I deployed the schema.

The setting in July had been a good fix for the bug in front of me. What it hid was how the server treats a column it doesn't know. The note about `isManualWeight` had been careful about the wrong thing.

On October 13 I added a column to a planned block for the time a task really took. Nine minutes later the commit log says the column had been created by hand in the console and deployed to Production. That's the habit the night of September 1 left me with. Nothing about it is clever. It's a button, pressed before the release instead of after the silence.

[Rainbow of Desire is on the App Store]({app}). The setting is still Development today. The note above it ends with the line I'd most like my July self to have read: skip the deploy, and the app in the store has the same accident.
