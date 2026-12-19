---
title: The hardest question in my app was "who has already paid?"
description: When my keyboard app went from paid to free, I promised early buyers they'd keep everything. Working out who they were took six months, three rejections and four sample snippets.
date: 2027-04-30
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
Apple gives every app a receipt that says when the person first downloaded it. On the test devices App Review uses, that date is August 1, 2013. Until October 19 my app read the date, saw that it came long before the day the app went free, and treated the reviewer as one of its oldest paying customers.

I make [ClipKeyboard]({app}), a keyboard for the things you type over and over: your address, your account number, a reply you send all the time. Until February 2026 it was a paid app. Then it became free, with a paid upgrade. At that moment I made one promise. People who were already here would keep everything. This is about how many times the app got the easy-sounding half of that wrong, which was working out who those people were.

## The promise

The free version went live at 00:14 on February 21, Korean time. On April 22, before I started limiting what the free version could do, I wrote what the commit calls the safety net.

The app had two ways to recognise someone from before. If Pro had ever been on, it wrote a mark that said "paid before", and that mark stayed for good. If there was at least one snippet saved when the new version first started, it wrote another mark that said "existing user". Both marks lived on the phone, and either one lifted every limit.

Both rules sound reasonable. Every problem in the rest of this post comes from one of them.

## Paying twice

The first crack showed in May. Someone who had bought the paid app and then reinstalled it, or moved to a new phone, started with an empty app. There were no snippets and no marks, so the app saw a new person and asked them to buy Pro.

On May 29 I added a check that didn't depend on the phone. The receipt is tied to the Apple ID and records the date of the first download, so anyone whose date fell before the switch had bought the paid app. There's also a field for the version someone first downloaded, which would have been tidier. On iOS it holds a build number, not the version people see, so I couldn't trust it.

I set the line at midnight on February 22, a day after the switch, and the code comment says why. Missing a real buyer was worse than letting in a few people who downloaded on the first free day.

The day before, App Review had rejected a build for a related reason. The button to restore an earlier purchase only existed on the purchase screen, so someone who had already paid had to walk into a sales pitch to get back what they owned. I put the button in settings as well.

## Two changes, four days apart

In August I reorganised everything the app does when it starts. That's a story of its own. One detail matters here. The steps now run in a fixed order, data first and the check on what you've paid for second.

That put "plant the sample snippets" before "count your snippets", on August 16.

For a couple of weeks in August, new installs got no samples at all. I'd taken them out so the first screen could be an empty list with a guide. On August 20 I put them back, four of them, so the tutorial had real things to point at instead of asking people to make their own first.

Neither change went near the payment code. Together they did this.

![The first launch of a new install, before and after August 20]({img}/launch-order.gif "The same two steps in a different order. The check only asks whether there are snippets. It can't tell who made them.")

A brand-new install started, planted four samples, then asked whether this person had any snippets. It found four, so it marked them as an existing user and opened everything for good, on a phone that had owned the app for under a second.

## The check

I found it on September 17, while going through every path by which the app decides someone has paid. There were three wrong answers.

- New installs had been marked as existing users since August, because of the samples.
- Refunds took nothing away. The "paid before" mark was written whenever Pro was on, so someone who bought Pro and then got their money back kept it.
- A half-price offer went the other way. It sold a separate product, and the app only looked for the full-price one, so someone who paid half might not get Pro at all.

The second and third had plain fixes. Every product that's meant to unlock Pro now counts. The "paid before" mark is only written for people whose receipt says they downloaded before the switch, and marks already on phones are checked against the receipt once.

The first needed more care. The people with the wrong mark hadn't done anything. They'd installed an app and found it all open. If I just removed the mark, the next launch would hide some of their snippets from the keyboard, and that looks exactly like the app deleting them. So everyone whose receipt showed a download after the switch had the mark taken away and got a seven-day trial in its place, unless they'd already had one. They got two notices, one straight away and one on the last day of the trial, saying the free plan starts tomorrow. Nothing they had saved was deleted.

## A mark that only lived on one phone

Nine days later someone wrote in. They had reinstalled the app, Pro was gone, and the restore button did nothing.

The commit I wrote the next day explains who they were. They hadn't bought anything. They were one of the people the samples had let in. Their Pro had been a mark on the phone, reinstalling wiped it, and the new counting rule didn't write it again. Restore asked Apple, which had no purchase to give back. From where they stood, something they had was gone and the button for getting it back was broken.

That showed me what was wrong with the whole design. Anything the app worked out on the phone could vanish, and restore could never bring it back, because restore only knows what Apple knows. A promise to keep something for life can't rest on something a reinstall erases.

So from September 27, lifetime Pro came from one place, the date on Apple's receipt. The app stopped writing the "existing user" mark altogether. I also stopped counting a flag left behind by the old paid version. The date already covers everyone who had that version. And restore now says one of three things: restored, nothing to restore, or couldn't reach the App Store. Before, it could say nothing at all.

In October someone who had bought the app before the switch wrote that restore told them there was nothing to restore. Straight after a reinstall the phone may not have a receipt yet, so the app had nothing to read and reported that as "no purchase". Since October 15, restore asks the App Store for a fresh receipt. If it still can't read one, it says it failed, instead of telling someone who paid that they never did.

## The reviewer who had always paid

The last two problems came from App Review, and both arrived on the same version.

On October 16 the purchase screen started selling two plans, Plus and Pro, side by side. The next day build 33 was rejected. The reviewer had opened settings, found a line saying Pro was already active, and couldn't reach the screen where you subscribe.

The cause was a line from April. So that beta testers could try everything, the app opened all features for any copy installed from Apple's test environment. App Review installs from the same environment. By that rule, every review device since April had seen the app fully unlocked. I limited the automatic unlock to builds I install from my own Mac. Builds 34 and 35 followed the same day.

35 was rejected too, for the same screen, and this time the receipt was the reason. Test receipts carry a first-download date of August 1, 2013. My new and careful rule said that anyone who downloaded before February 22, 2026 had bought the paid app, and the reviewer made it by twelve and a half years.

![A timeline from 2013 to 2027 with the cutoff date and three receipts]({img}/receipts.png "The test receipt lands on the right side of the rule for the wrong reason.")

On October 19 the rule got one more condition. The receipt has to come from the real App Store. A test receipt can still buy things, the way a tester would, but it can't inherit anything. Phones that had already been marked under the old rule get checked again. If I hadn't done that, a device that had been told yes once would never be asked a second time.

## Five people, six rules

While writing this I took the rule from each of those dates, wrote it into a small script and ran it on the same five people.

![Five kinds of user under the access rules of six dates]({img}/five-people.png "Green means every limit was lifted. The September 17 trial only went to installs that had been wrongly opened.")

The column I keep looking at is August 20. Everyone is green: the person who paid in 2025, the person who got a refund, the person who installed yesterday and the person whose job is to check that the app can be bought. An app that says yes to everybody doesn't look broken from the inside. Nobody writes in because something they didn't pay for is open.

![Rejections, messages and changes from May to October]({img}/timeline.png "Dates from commits. The two messages both came after a fix took something away.")

When people did write, it was after a fix had taken something away, and both times they had a point. One of them had been told by my own app that they had Pro. The other had paid.

## Where it stands

The rule fits in a sentence now. You have lifetime Pro if the App Store's own receipt says you first downloaded ClipKeyboard before February 22, 2026. Everything else comes from a purchase Apple knows about, so restore gives the same answer on any phone, every time.

There's one exception, and it's written into the code. A phone that still carries the old "existing user" mark and has never managed to read a receipt, say because the first launch after updating was offline, keeps the mark until a receipt comes through. That's so a real early user isn't locked out by a bad signal. Nothing writes that mark anymore, so it can only get rarer.

If you bought ClipKeyboard back when it cost money, you don't have to do anything. If you're new, the samples are still there on day one, and these days they're only samples. [ClipKeyboard is on the App Store]({app}).
