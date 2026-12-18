---
title: The paywall said 4.8 stars. Nothing had measured it.
description: For seven months the payment screen in my app carried a rating, a user count and a discount that were all typed in by hand. Taking them out led to a product the store couldn't sell.
date: 2026-12-18
app: Hantam
page: PixelMe
store: 6449769987
tag: hantam
image: https://m1zz.github.io/PixelMe/img/en/og.jpg
---
Five yellow stars, then "4.8", then "10K+ creators". That line sat near the top of my app's payment screen, and it looks like the kind of thing an app reads from somewhere. It didn't. It was a line of text in the code, the same way a heading is. No rating was looked up, and no creators were counted.

It went in on March 3, along with a green badge on the yearly plan that said "Save 64%", and a line under the plans promising a 7-day free trial. The badge was also typed in. So was the trial. On October 18 I took all three out.

I make [Hantam]({app}), an iPhone app that turns a photo into a pattern for fuse beads or cross-stitch. In March it was still called PixelMe and was a pixel art editor. In October it was renamed and rebuilt around patterns, and as part of that I rewrote the payment screen from nothing. This is about what I found in the old one, and the mess behind it that only showed up once the screen was honest.

## What was on the screen

![The old payment screen and the new one, redrawn from the code]({img}/paywall.gif "Simplified and redrawn from the code, not screenshots. The old screen also had weekly and lifetime plans.")

Three things on the old screen were fixed text.

The first was the rating and the user count. Nothing in the app could have known either one. The comment Xcode generated for the "10K+ creators" string, when it was pulled into the translation file, called it "a description of the number of creators who have used the app". On October 9, while I was filling gaps in the Korean translation, both strings got Korean versions. Nine days later they were gone from the screen.

The second was the trial. If you picked the yearly or monthly plan, the screen said a 7-day free trial was included, and the button said Start Free 7-Day Trial. It said that whether or not a free trial was actually set up for that product in the App Store, and whether or not you were still allowed one. Apple only gives an introductory offer to people who haven't had one before. The old screen never asked.

The third was the badge, and it's the one that taught me the most.

## Where 64% came from

"Save 64%" compares the yearly price with twelve months of the monthly price. That only means something if it's worked out from the two prices on the screen. Mine wasn't. It was typed in on March 3.

The app gets its real prices from the App Store when it can. When it can't load the products, it falls back to prices written into the code. Those fallback prices changed a lot in the spring. I went back through the history and lined them up.

![The fallback prices in the code at five points in time]({img}/prices.png "From the code at each commit. The last row matches what the store actually charged.")

On March 1 the monthly plan was 4,900 won and yearly was 29,900. A day later they were 6,600 and 49,000. On March 3 they changed again, to 6,900 and 29,900, with a weekly plan at 2,500 and lifetime at 89,000. That's the same commit that added the rating and the badge.

So I worked the badge out against every set.

![The yearly saving against each set of prices, next to the 64% the badge claimed]({img}/save.png "Each bar is one minus yearly divided by twelve months of monthly, rounded.")

Against the March 3 numbers, 64% is right. Against every other set, including the prices the store really charged, it isn't. The store's yearly plan saved 44%. The badge was correct for one afternoon's guess at what the prices would be, and it kept saying 64% while everything around it moved.

That's the pattern with all three. Each one was true, or meant to be true, at the moment it was typed. None of them was connected to the thing it described.

## The new screen asks first

The October 18 rewrite starts with a few rules written as comments at the top of the file. One says the trial line appears only when the App Store really has a trial and you qualify for it. Another says, in so many words, that numbers like ratings and user counts are not made up. A third explains why lifetime now comes first: crafts are a hobby people pick up now and then, so paying once suits them.

There's no rating and no user count. There's nothing for them to be read from, so they're not there.

The savings badge is worked out from the two products the store returned, monthly and yearly. If either one didn't load, there's no badge. If the saving rounds to less than five percent, there's no badge either.

The trial line only appears if the product in the store has a free trial attached, and the store says you're eligible for it. When it does appear, it gives the number of days the store says, not seven because I said so. Otherwise the button just says Continue, and the small print says what you'll be charged and when.

Two quieter changes went in the same day. Tapping something locked, like a larger board or more colours, now opens the payment screen. Before, some of those taps opened the settings screen and some did nothing. And the home screen got a way back to settings, where Restore Purchases is. Until then there wasn't one.

## The product that couldn't be a subscription

With the screen now asking the store what it actually sold, the store's answer turned out to be odd. The same night, at 23:22, another commit went in.

The monthly and yearly plans, com.pixelme.pro.monthly and com.pixelme.pro.yearly, had been created in App Store Connect as one-time purchases, not subscriptions. A product's type can't be changed once it exists. The only way out was new products. So a subscription group called Hantam Pro got two new IDs, com.hantam.pro.monthly and com.hantam.pro.yearly, and those are what the screen sells now.

The old IDs couldn't just go. Anyone who had bought them still had to be treated as Pro. So the app now keeps two lists. One is what it sells. The other is what it honours.

![Product IDs sold after October 18, and those only honoured]({img}/ids.png "The lifetime purchase kept its old ID, because it was always meant to be a one-time purchase.")

The comment above that list used to say product IDs were a contract with the store and existing receipts, so don't change them. It now says: an ID that has been sold is never deleted.

The same commit made the screen decide which plan is which, and whether to show a trial, from the product ID rather than from whatever the store happened to load. That way the screen stays right even if the products don't arrive.

## Three places asking the same question

The next morning, at 00:41, I cleaned up what was behind the screen. Whether you had Pro was being worked out in three places. One was the subscription code. The other two read a copy of the answer saved in the app's settings, under the name of an older one-time purchase. Those copies could disagree with the real one, so they went, and there's now one place that decides.

The same cleanup deleted two older payment screens that were still in the app, and the code for a "3 free conversions a day" limit that nothing used any more. It also removed the weekly plan from the paths that could sell it. Weekly had stopped being sold on October 18, but anyone who had it keeps Pro.

## Matching the store

The last piece was the fallback prices. After the rewrite they were 4,900 a month and 59,000 for lifetime. The store charged 6,600 and 77,000. On October 21 the code was changed to the store's real prices: 6,600 a month, 44,000 a year, 77,000 for lifetime. At the time, the app itself also cost 6,600 to download.

Those numbers only show up when the store can't be reached. But when they do show, they're the numbers you'd actually pay.

## What's there now

In November the app changed shape again, to a free download with paid plans, which is a separate story. The rules from October came with it. The prices on the payment screen are the store's prices. A trial or introductory price is only mentioned if the store has one for that product and you're eligible. There's no rating on it.

If you'd like to see it, [Hantam is free to download]({app}), and small patterns don't need the payment screen at all. Make one from a photo and the bead count at the bottom is the real one, worked out from your picture.
