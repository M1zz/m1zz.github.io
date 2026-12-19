---
title: The reviewer got an error, and I fixed the wrong thing
description: App Review couldn't buy my app's upgrade on an iPad. I fixed the code first. The products it was trying to buy didn't exist in the store at all.
date: 2027-04-25
app: Rainbow of Desire
page: ScheduleDensity
store: 6755280882
tag: rainbow-of-desire
image: https://m1zz.github.io/ScheduleDensity/img/en/og.jpg
---
On September 29 someone at Apple picked up an iPad Air, opened my app, tapped the upgrade and got an error. The build was turned away. On my Mac, the same button opened the payment sheet every single time.

I make [Rainbow of Desire]({app}), an iPhone app that draws how full your weeks are as a rainbow, with a to-do list beside it. In September I changed how it charges, from one purchase to a yearly plan, a monthly plan and a lifetime option. This is about the three weeks of App Review that came after, and the rejection where I fixed something real that wasn't the problem.

![Seven times the store said no, from September 10 to October 17]({img}/rejections.png "Each row is one rejection or stop, with the app it hit. Only the first was inside the app itself.")

## An error on someone else's iPad

The rejection was under guideline 2.1(b): the reviewer had tried to buy Rainbow Pro on an iPad Air running iPadOS 27, and the purchase failed.

I read that as a code problem, because code is what I was looking at. When an app asks to buy something, the system has to decide which window to show the payment sheet in. My purchase code left that choice to the system. An iPhone has one window. An iPad can have several, and there the guess can miss. A sheet in the wrong place looks like a failure.

It was a real weakness, and the fix was neat. The paywall already knew which window it was in, so I made it hand that over when it started a purchase. I had to update the shared purchase code my apps use to allow it. The commit is from 10:58 that morning. Build 20 went to review with the fix in it.

## The same rejection

The next day build 20 came back with the same rejection, for the same reason.

That was useful, in a way. The window fix was in that build, so the window wasn't it. Whatever was failing had to be somewhere I hadn't looked. My note in the to-do file from that day says it in one line: now suspect App Store Connect.

App Store Connect is the website where a developer tells the store what an app sells. Each product there has an ID, a price and a review status. The app asks the store for products by ID, and the store answers with whatever it has.

So I went and looked at what it had. The paywall was asking for three IDs: yearly, monthly and lifetime. App Store Connect had none of them. It had one product, the old one-time unlock I'd been selling since the end of August, approved and waiting. The paywall asked for three things, got nothing back, and showed an error.

## Why my Mac never saw it

The reason the button worked for me was a file.

Xcode lets you keep a local list of test products in your project, so you can try a purchase flow without touching the real store. When I ran the app from my desk, that file answered. It had all three products, with names and prices, because I had written them there. The paywall asked, the file said yes, and the payment sheet appeared. Every time.

![Where the paywall's question went]({img}/two-paths.png "On my desk a local file answered. On the reviewer's iPad the real store did, and it had none of the three.")

The reviewer's iPad had no such file. It asked the real store. The real store had never heard of those IDs. I had made them up in one place and never created them in the other.

![The paywall asking for its three products, before and after]({img}/paywall.gif "The same three questions, asked of the local file, of the store on September 30, and of the store after the fix.")

None of this showed up in anything I ran. The code compiled. The test purchases went through. The only machine that could have told me was the one in the review room.

## What the fix actually was

On September 30 I made the paywall ask for products the store really had.

Creating them had its own surprise. The yearly ID I'd been using, ending in `.pro.yearly`, couldn't be used. App Store Connect said it was already taken by another subscription. The new one ends in `.pro.annual`, and the comment above it says it isn't `.yearly`, so I don't try again.

For lifetime I didn't make anything new. I reused the old one-time product. It was already approved, so there was nothing more to review, and people who had bought it before became lifetime Pro without me having to do anything for them.

I also made the paywall harder to break. If the plans don't load, it shows a button to load them again instead of an orange warning. If the first request comes back empty, it tries once more a second and a half later. If the plan you picked isn't there, it picks one that is, so the buy button is never a dead button.

That day I also put this note above the switch that turns the plans on:

> Before submitting this build, all three must be standing in App Store Connect as "Ready to Submit". Otherwise the paywall comes back empty-handed with an error, like 1.1.8.

## Paying for subscriptions

Moving to subscriptions turned out to bring a list of other things the store wanted, none of which lived in my code.

On October 3 the iPhone app was rejected under 3.1.2. An app with auto-renewing subscriptions has to link its terms of use and privacy policy in its store description, and say how renewal works. I added a short section to the description in the three languages its store page had then. The English description was already near the 4,000 character limit, so I cut a few sentences to fit it.

On October 15 the Mac app's review stopped for the same reason. I had fixed the iPhone description twelve days earlier and not the Mac's. This time the section went into all 23 languages.

In between, on October 13, the Mac's in-app purchase needed a review screenshot. I made them 640 by 920. The next commit, a minute and a half later, says they were refused, because 640 by 920 is an iPhone size. They became 2880 by 1800.

## A word on a screenshot

On October 17 the iPhone app was rejected under 2.3.7, and this one taught me something about words.

The sixth screenshot on the store page was about pricing. It said the heart of the app is free, and listed the extras. At the bottom, in small grey letters, it said "Yearly with a free week · Monthly · Lifetime".

![The six store screenshots, and the one that went]({img}/screenshots.png "Five stayed. The sixth was made in 23 languages and 3 sizes.")

I'd thought of a price as a number. To the store, "free", "free week" and "lifetime" are all statements about price, and price doesn't belong in screenshots, where it can go out of date. I took the sixth screenshot out of the template, so it's no longer made at all. That deleted 69 images, one for each of 23 languages in three sizes, and 24 more that were waiting to be uploaded. Price talk lives in the description now.

## The one I could guard against

There's an older rejection I keep thinking about, because it went the other way.

On September 10 the Mac app was rejected under 5.1.1(iv). In settings there was a button labelled "Allow calendar access". Pressing it brought up the system's own permission prompt straight away. The guideline's point is that if your button already says "Allow", the person has half agreed before the real question appears.

![The calendar button before and after]({img}/allow.png "Left, the button that was rejected. Right, what replaced it, and the words that now stop the build.")

The fix was to put the explanation first and change the button to "Continue". If someone has already said no, pressing again does nothing, so the button sends them to the right page in System Settings instead.

That rejection was about words in my own code, so I could put a guard on it. A small script now runs with every build of the Mac app. If "Allow", "Grant", "Authorize" or their Korean equivalents turn up in the app's text, the build stops. It still runs today.

I couldn't write a script like that for the iPad rejection. The mistake wasn't in anything the build could read. It was in the gap between a file on my desk and a website I hadn't opened. The note above the switch is the nearest thing I have to a guard there, and it only works if I read it.

[Rainbow of Desire is on the App Store]({app}). If you tap the upgrade on an iPad today, the payment sheet opens in the window you're looking at. The first fix was never the answer to that rejection, but it was worth keeping.
