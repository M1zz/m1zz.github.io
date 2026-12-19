---
title: I sent the products almost eleven hours before the screen that sells them
description: An App Review rejection for missing in-app purchases, traced back by commit times to one Thursday in November, and the two small rules it left in my app.
date: 2027-04-12
app: CoolTime
page: CoolTime
store: 6755988507
tag: cooltime
image: https://m1zz.github.io/CoolTime/img/en/og.jpg
---
On November 10, App Review sent my app back. The reviewer had been given nine things to buy inside it: Plus weekly, Plus monthly, Plus yearly, and six more. They couldn't find any of them.

There was nothing to find. The build they had was made at 11:55 on the morning of November 6. The screen that sells those nine things went into the code at 10:38 that night.

I make [CoolTime]({app}), an app that puts a game-style cooldown on spending. You say how long to wait between two takeaways, or two new pairs of trainers, and a dial goes dark when you use it and slowly fills back up. This is about the week it got a paywall, and how I found out the paywall wasn't in the build that went to review with it.

![November 6 into 7, from the commit times]({img}/day.gif "Commit times from the history. The build for review was made before the plans existed.")

## One Thursday

The order of that day is all in the history.

At 11:55 I made build 4, version 1.0.4. At 8:54 in the evening I wrote its release notes. They're about Siri, which can now tell you whether an item is ready to use, about finding items from iPhone search, about daily backups and VoiceOver. Nothing about prices, because that build had none.

At 10:38 p.m. the plans arrived in one large commit. A free plan with up to five cooldowns, plus the warning before you break one, the notes, the costs, the notification when a cooldown ends, the overall statistics and a CSV export. Plus, which removes the five-item limit and sends a cheer at the halfway point. Pro, which adds home and lock screen widgets and a breakdown of how well you keep each cooldown. Each could be bought by the week, the month or the year, Plus could also be bought once for life, and there were two more for moving up to Pro for life. Nine products in all.

The same commit added a number to the code: the last build before the paywall. Anyone whose first download was that build or earlier keeps the widget and the statistics they already had, as Pro. The number is 4.

So the build the code itself describes as "before the paywall" is the one that went to review with nine in-app purchases attached.

![The nine products, and what build 4 said about itself]({img}/together.png "The comment is quoted from build 4's own code.")

There's a line in build 4 that makes this almost funny now. A file that describes how the app is set up has a comment about payments. It says there are none, and that there is no StoreKit or paywall code anywhere in the app. It was true. It was also the build the products were attached to.

## The rule written at five in the morning

Before any of that came back, there was one more thing I worried about, and it went in at 5:13 the next morning.

A paywall depends on things outside the app. The products have to exist in App Store Connect, they have to be approved, and the phone has to be able to load them. If a build reaches people before the products are live, the app knows there's a limit of five, but there's nothing to buy. You'd be blocked by a purchase you couldn't make.

So the rule is: if this phone has never once managed to load the Plus and Pro products, nothing is limited. Not the number of cooldowns, not the statistics, not the widget. The first time the products do load, the app writes that down in a place the widget can read too. From then on the limits apply, even if the phone goes offline for a while.

The widget has its own version of the same caution. If the app hasn't yet written down which plan you're on, the widget stays open. The comment explains why: an empty value means the app hasn't read your receipt yet, not that you're on the free plan, and someone who paid shouldn't see a locked widget just because they updated and haven't opened the app.

![Five situations run through the rule]({img}/guard.png "The app's conditions copied into a small table. The third column is the widget, which only reads what the app has written.")

Two minutes later, at 5:15, I changed the website. It had said "Every feature is free" since before any of this. It now says free for up to five items, and lists what Plus and Pro add.

None of this would have helped the reviewer. The rule is for people who can't buy. The reviewer could have bought, if the screen had been there.

## Eleven days

The rejection came on November 10. The guideline was 2.1(b), and the gist was that the reviewer couldn't find the in-app purchases.

My next commit about it is from November 21.

![The sixteen days between build 4 and build 5]({img}/weeks.png "What the commits in between were about, by date.")

In between, the history is busy with other things. The app's records started syncing through your own iCloud. A Vision Pro version arrived, and an Apple Watch app. There were rounds of App Store keyword changes. Nothing in the commits says why the reply waited, and I'm not going to guess.

When I did come back to it, I wrote a short document before touching anything else. Its first section is the cause, with the two commit times from this post. The second is a warning in bold: don't reply before a new build is attached. Build 4 would get the same rejection again, because no reply can add a screen to a build that doesn't have one.

Then the steps. Rename the rejected version from 1.0.4 to 1.0.5, because the release notes already say 1.0.5. Make sure the new build number is above 4, so it falls after the "before the paywall" line. Walk through the purchase steps once on a test device. Check that all nine products are still attached to the submission. Then reply.

The reply in that document is short. It apologises, says the build they reviewed was uploaded before the purchase screen was added, and then gives the path: home screen, the gear icon at the top left, Settings, the first row. It lists which card shows which product. Two of the nine only appear in certain situations, an upgrade for people who already own Plus for life and a lifetime offer for people with an active subscription, so the reply explains how to make each of them appear.

## Making the note travel with the build

The last part is the one I think about most.

That path through the app, home screen to gear to Settings to the first row, was written for one reply. Next time there's a new product, or the settings screen moves, the person reviewing it will have the same question, and I'd have to remember to answer it again.

So on November 22, at 10:01 p.m., I moved it. The path now lives in the file that holds the app's store text, under a heading for review notes, next to the description and keywords. Whenever the app is submitted, that section goes into the notes field for the reviewer. It isn't something I type in by hand any more. It's part of the app's paperwork, and it's checked into the same place as the code it describes.

Six minutes later, at 10:07 p.m., I made build 5.

The document ends with two sentences for next time. When you submit in-app purchases, attach a build that contains the screen that sells them, and check that the commit the build was made from comes after the paywall commit. And for products that only appear under certain conditions, write down in the review notes how to make them appear.

The first of those is the whole story in one line. I had the right products and the right screen. They just went out in the wrong order, by ten hours and forty-three minutes.

## Where things are now

In [CoolTime]({app}) you can keep cooldowns on five things for free, with the warning before you break one, the notification when a cooldown ends, your overall statistics and a CSV export. Plus takes away the limit. Pro adds the widgets and the per-item breakdown. If you first downloaded the app up to build 4, the widget and the statistics stay open for you. And if you ever open it on a phone that can't reach the App Store's products, it won't lock anything at all.
