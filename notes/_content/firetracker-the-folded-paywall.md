---
title: The paywall I built, folded away, and rebuilt
description: In October I built a paid tier for an app people had already paid for. Six days later I switched it off with one line. When it came back in November, most of the work went into protecting the people who'd bought it.
date: 2027-03-28
app: Toesagak
page: FireTracker
store: 6779654854
tag: firetracker
image: https://m1zz.github.io/FireTracker/img/en/og.jpg
---
Imagine you paid for an app in October. A week later an update arrives, you open a calculator you've used before, and it shows you a lock and a price.

That almost happened with my app. The code for it was written, merged and sitting in the main branch for about twenty-two hours. Then I turned it off with a single line, and the reason in the commit is short: this is a paid app right now, so open every Pro feature.

I make [Toesagak]({app}), an app for working out when you can afford to stop working. The name is Korean, roughly "looks like it's time to quit". You list what you own and what you owe, and it gives you a date. This is the story of its paywall, which I built, folded away the same week, and built again a month later. The second time, most of the code wasn't about selling anything. It was about recognising who had already paid.

## Three features in one afternoon

On October 13, on a separate branch, I split the app into free and paid. The commit sets out a principle at the top of a new file: everything you need to answer the app's one question, when can I quit, stays free. Recording your assets, the dashboard, the Journey tab, the life-cycle calculator, backups and the app lock are never locked. There's no limit on how many assets you can add, because if you can't enter all of them the answer is wrong.

The paid part was called Toesagak Pro, a one-time purchase. It covered four calculators, unlimited saved calculations, a trade ledger and adding holdings from a screenshot. Within the next fifty minutes two more commits added four more things to it: a preview of the day you quit, a report every three months, a home screen widget and iCloud sync.

There was a rule for people who already had the app. Anyone whose first download was build 5 or earlier would keep everything, because they'd used those features before any lock existed. The app checks this by reading the App Store receipt, which records the build you first downloaded.

## Meanwhile, on the main branch

While that branch waited, the main branch kept shipping. On October 16 it got a new first screen, a monthly reminder, and a widget of its own, for version 1.2.0. That widget wasn't behind anything. It came with the app.

![Two branches, each building its own widget, merged on October 19]({img}/branches.png "Commit times from the history. The orange branch is the one with the paywall.")

On October 19 at 1:06 a.m. I merged the two. The merge commit starts with "the two branches fixed the same places separately" and then lists what it kept from each. There were now two widgets, one free and one sold as part of Pro. The free one had already gone out with 1.2.0. So the merge kept the main branch's widget, dropped the other, and for that reason took "home screen widget" off the list of Pro features.

It also moved the line for who keeps everything. According to the merge commit, builds 6 and 7 had gone out with the widget, screenshot import and the calculators included. So anyone who first downloaded build 7 or earlier would keep them. The cut-off went from 5 to 7.

That's where the mistake becomes visible, if you run the rule on actual people.

![Five people run through three versions of the rule]({img}/who.png "Each column is the check in the code on that date, run on the same five made-up people.")

Look at the second row. Someone who bought the app at build 8 paid the App Store price, like everyone before them. Under the merged rule they're past the cut-off, so the calculators they paid for would show a lock. The same goes for anyone who bought later. Moving the number from 5 to 7 protected two more builds of buyers and did nothing for the next one.

The October rule had a second hole, in the third row. It needed to read the receipt, and if it couldn't, it said no. Updating on a plane meant you'd be locked out until you got a signal.

## One line

At 11:15 that night I added a single setting, paywall enabled, and set it to false. The commit message is the line I quoted at the start. With it off, nothing is locked, the paywall never appears, and the Pro section disappears from Settings.

The comment I left next to the switch says what to do when it comes back on: the first build with a paywall must be newer than the cut-off, so the people who bought before it keep what they bought. Nine minutes later the 1.2.0 build sent to the store was cut with the switch off. The history shows no build between the merge and the fold, so as far as I can tell the locked version never left my machine.

Folding it away had a cost, and the next feature showed it. On October 29 I built gifting, so you could buy Pro for someone else. The settings rows for it only appear when the paywall is on. The commit explains why: with the paywall off, everyone already has Pro, so a gift has nothing to unlock. It sat there hidden, finished, with nothing to do.

![Which features were open, locked, Plus or Pro at three points]({img}/tiers.gif "Feature lists from the code at each point. The free core, recording what you own and seeing your date, isn't shown because it never changed.")

## When it came back

On November 7 the paywall came back in a different shape. The app became a free download, with a free plan, Plus and Pro, each sold as a subscription or for life. The commit doesn't say why the model changed. What it does say, in its title, is the condition I'd attached to it: people who paid for the app get Pro for life.

That condition turned out to be most of the work. "Paid for the app" is easy to say and awkward to check. The new rule goes in an order.

![The order in which the app decides that you already paid]({img}/flow.png "From the current code. Every yes ends in Pro for life.")

First, is there a mark in the keychain? The keychain is the place on the phone where apps keep passwords, and unlike normal app data it survives deleting and reinstalling the app. If the mark is there, you're Pro and nothing else is checked.

Second, can the app read the receipt? If it can, and the first build you downloaded was 12 or lower, you paid. Build 12 was the last one sold as a paid download. A comment above that number warns that the free version must be a later build, and must go out on the same day the price drops to zero.

Third, if the receipt can't be read, which mostly means you're offline, the app asks a different question. When this version first opened on your phone, were there already assets or records in it? Someone who just downloaded a free app has an empty one. Someone who's been using it for months doesn't. The answer is written down at that first launch and never changes, so adding assets later doesn't count.

Whenever any of these says yes, the mark goes into the keychain, so the question is answered once.

Run the same five people through it and every buyer comes out with everything open, including the one updating on a plane and the one who deleted the app and put it back.

## The widget went back into Pro

There's one thing in the November tiers that looks like the mistake from October. The widget, which the merge took off the Pro list because it had been given away, is back in Pro.

The difference is who it affects. Everyone who had that widget for free got it in a version they paid for, and every one of them is now Pro for life under the rule above. The people who meet the lock are new, free downloads who never had the widget. Nobody loses something they had.

The same commit added one more guard, aimed at the other side of the shop. If the app has never once managed to load the Plus and Pro products from the App Store on a device, it doesn't lock anything there. That covers a build that reaches people before the products exist, so nobody gets blocked by a purchase they couldn't make. Once a device has seen the products, the locks work as normal, even offline.

The gift that had been hiding since October 29 came out at last. There was finally something for it to open.

## What it costs now

Recording what you own, every asset and every debt, and seeing the date you could quit is free in [Toesagak]({app}), the same as it was on October 13. The calculators and the trade ledger are in Plus. The preview of the day you quit, the quarterly report, iCloud sync, importing holdings and the widget are in Pro. If you paid for the app before it went free, you don't need to do anything. Open it, and the app works out for itself that you already did.
