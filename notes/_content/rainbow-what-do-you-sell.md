---
title: I put a lock on the one thing the app is for
description: In three weeks the paid line in my to-do app moved seven times. Once it sat on writing itself, and a new user's first screen told them to tap a button that wasn't there.
date: 2027-04-29
app: Rainbow of Desire
page: ScheduleDensity
store: 6755280882
tag: rainbow-of-desire
image: https://m1zz.github.io/ScheduleDensity/img/en/og.jpg
---
Install a to-do app, open it, and the first thing you read is "This device is read-only." Under that, in smaller grey letters: "Tap + in the top right to write a to-do for this week." There is no + in the top right.

That was what my app showed on a fresh install, the night I switched its new lock on. Both sentences were mine. I had written them at different times, each for a good reason, and had never read them on the same screen.

I make [Rainbow of Desire]({app}), an iPhone app that draws how full your weeks are and keeps a to-do list next to the drawing. At the time it also had a Mac sibling that was a separate app. This is about the three weeks I spent deciding what the app should charge for, and the night I charged for the wrong thing.

## Five extras

On August 30 the settings file for the Mac app still described it as an app with no payments at all.

The next afternoon I added one purchase to the iPhone app, a single unlock, and I was careful about what it unlocked. Five things: the home screen widgets, importing from the calendar, sharing a schedule, schedule statistics and a weekly ledger. The rainbow itself, splitting to-dos into steps and the rest of the list stayed free. I wrote the reason into the commit:

> If you lock the core to get paid, it gets hard to tell what the app is.

Those five had been free until then. So anyone who already had something written in the app when they first opened the new version would keep them open for good. Taking away something people used isn't charging for it. It's taking it.

I want to hold on to that sentence, because I broke it twice in the next three days.

## A sync engine that can't go one way

Two days later I wanted to sell something bigger: using the iPhone and the Mac together. The idea was one-directional. If you paid on one device, what you wrote there would show up on the other.

The trouble was that the iCloud sync engine I use has no direction. You can't turn off receiving and keep sending. It's on for both or off for both. So I moved the lock off the engine and onto the person. A locked device could still receive and read, but it couldn't write. If it can't write, it has nothing to send, and the result is one-way.

At 1:01 in the morning on September 2 I drew the paid line at writing. I was careful in the same way as before. Things you'd already written stayed visible. You could still read them, and the ones marked done stayed marked. A locked device said why at the top of the list, because a + button that does nothing looks broken.

![Where the paid line sat, from August 30 to now]({img}/boundary.png "Each column is a day the line moved. Writing is the row that should never have turned orange.")

## Eight ways around the lock

That afternoon I switched it on for real, and found the lock leaked in eight places. Only the + and one swipe checked it. Everything beside them went straight through: tapping a row to mark it done, the long-press menu, the steps screen, the list of finished to-dos, the shared lists, a row on the rainbow that quietly made a new to-do when tapped, text arriving from another app's share button, and a Control Center button that did nothing at all when locked.

Plugging them one by one would have left a ninth. So I wrote one rule and made every path follow it:

> Seeing and leaving are always allowed. Writing, changing and widening are not.

That rule did some good. You could stop sharing a list even while locked, because being kept inside something you'd already joined isn't a purchase. Text shared in from another app didn't vanish. It waited in a box, and the lock notice said how many were waiting, so the app didn't look like it had swallowed them.

![Eight paths that skipped the lock, sorted by the rule]({img}/leaks.png "Everything on the right had been open while the + was shut.")

It was a careful rule. It was a careful rule about the wrong thing. At 4:35 that afternoon I numbered the build and called it, in the commit, the build that starts selling.

## The first screen

Before the night was out, I looked at it on a fresh install.

![The first screen of a fresh install, night of September 2]({img}/first-screen.png "A drawing made from the two strings in the code that day. It isn't a screenshot.")

A new person had nothing to read, so "read-only" meant "nothing". They couldn't write a single line to find out what the app did. And the empty-list hint, written for a list where the + was always there, still told them to tap it.

The commit at 1:09 in the morning says it plainly. Writing is the body of this app. Charging for it isn't selling an extra. It's locking the app. A new user would be asked to pay before they knew what for.

So I moved the line to crossing. Writing became free forever. What you paid for was the moment a thing you wrote here showed up on the other device. The notice stopped being a wall. It changed from a lock to two arrows, and it only appeared when something you'd written really hadn't crossed. The value that decided whether you could write was set to always true, with a note beside it: don't make this false again.

The Mac got the same change three seconds later.

## Who was here before

That still left the promise from August 31. People who were already using the app would stay unlocked. I had made it true with a guess. The app looked for to-dos on the device, and if there were any, it marked you as an old user.

The guess was wrong in two ways. To-dos arrive through iCloud, so at the moment the app opened they might not have come down yet, and the count was zero. And the app stamped "checked" before it looked at the data, so one wrong answer could never be corrected. The same person on the same phone could get a different answer depending on that morning's connection.

At 11:28 on September 3 I removed it. Locked or open came down to one question: did you buy it? The commit says what that costs:

> People who were unlocked automatically in 1.1.0 will be locked by this update. I'm dropping it knowingly.

I put that in the App Store notes for the next version too, in plain words: "If 1.1.0 unlocked you automatically, this version locks again." Saying it seemed better than changing it quietly.

Eight minutes earlier the Mac had fixed a cousin of the same bug. A cached "did they buy?" answer said no both when the answer was no and when nobody had asked Apple yet, so on first launch it told paying customers they were on the free version. Now "don't know" was its own answer, and the screen said "Checking…" instead of guessing.

## A switch that only turned one way

The worst part of September 3 was on the Mac, and I fixed it at 3:38 in the afternoon.

I'd turned on the Mac's selling switch in the build I was using every day. The product didn't exist in App Store Connect yet, so nobody could buy it. So nobody had bought it. So the Mac decided nothing should cross, marked everything new as private and closed what it had already shared. On the iPhone, everything from the Mac disappeared.

Then I found something worse while undoing it. Switching the flag back off didn't reopen anything. The code that closed things only ran while selling was on. Turn selling off and it did nothing, so what it had closed stayed closed.

![The switch before and after the fix]({img}/switch.gif "Top: the old rule, where closing stuck. Bottom: the rule since 3:38 that afternoon.")

The fix was to make one value decide both directions. Not selling: open. Selling and bought: open. Selling and not bought: close. Restart the app and everything that had been closed opened again and came back on the iPhone.

The file that held the switch had a warning at the top about exactly this accident. The switch had to be on for review builds. On when you send the build for review, I mean. Not in the build you live in.

## Selling what piles up

![Commits about the paid line, September 2 and 3]({img}/two-days.png "Commits about payment only. The rest of those two days was other work.")

Two weeks later, on September 16, the Mac made crossing free again. What it sold instead was a different kind of thing: what you can only see once your weeks have piled up. Trends from the last eight weeks of reviews. Copying another week's plan into this one. And the release build kept the paid features hidden until the products existed in the store, because opening something for free and then locking it is the same taking I had written about on August 31.

Two days after that, buying on either device started opening both. The two apps were separate in the store, so a receipt on one meant nothing to the other. The one that bought left a small "paid" note in the same iCloud space, and the other read it.

On September 19 I removed what was left of selling the crossing on the iPhone. The note I left in its place explains why it stays free. The Mac's paywall already listed "sync with iPhone" as free. If the iPhone sold it, someone using both apps would be told two different things. And it would be blocking something that used to work, which reads as taking, not selling.

## The line now

The app writes the line in one sentence: what you need to live today is free, and what only shows once it piles up, or goes outside the app, is paid. The rainbow, the to-do list, splitting into steps, the step order, the timer and syncing with the Mac are free. Looking back further than the last two weeks is paid. So are the widgets, bringing in your calendar and sharing your schedule.

That sentence came out of the night the line sat on writing. Its first half is a promise to the person on a fresh install who hasn't decided anything yet. The second half is what I'm allowed to ask of someone whose weeks are already in the app.

[Rainbow of Desire is on the App Store]({app}). The + sits at the top of the main screen, and it's free on the first day and every day after.
