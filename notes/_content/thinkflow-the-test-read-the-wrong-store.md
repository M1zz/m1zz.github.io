---
title: The test was never reading my file
description: A test of my app's yearly plan failed now and then. I blamed the simulator, then a setting in a file, then the app itself. Only one of those was wrong, and it was the first.
date: 2027-03-18
app: ThinkFlow
page: ThinkFlow
store: 6779270691
tag: thinkflow
image: https://m1zz.github.io/ThinkFlow/img/en/og.jpg
---
On December 1 I gave one of the tests in my app a way out. If it couldn't get a purchase to stick after three tries, it stopped, called the problem "the simulator's environment" and marked itself as skipped. Not passed, not failed. Skipped.

The thing it was skipping turned out to be the clearest sign of the real problem. The test had never been reading the store I'd written for it.

The app is [ThinkFlow]({app}), a notes app for thoughts that take more than one sitting. Since November 7 it has had a paid plan. You can keep five threads for free, and Pro gives you as many as you like, plus widgets and a thinking timer on the Lock Screen. Pro comes weekly, monthly, yearly, or for life.

This is about the test that checks that, and the three different things I blamed when it failed.

## A pretend shop

You can't spend real money every time you want to check a purchase screen. So Apple lets you write a small file that describes your products: their names, prices, subscription periods and offers. When a test opens that file, it gets a pretend shop. Buying is instant and free, and you can wipe the slate clean between tests.

ThinkFlow's file went in with the paid plan on November 7, along with a set of tests. Most of them check rules that don't need a shop at all, like the five-thread limit. A few use the pretend shop. One checks that every product the app sells is in the file, and that the yearly plan comes with the offer the file gives it: the first year at half price. Another buys the yearly plan and checks that Pro opens.

For three weeks that's all I knew about them. They were there.

## The first diagnosis: the simulator

On December 1 the yearly purchase test was failing often enough that I sat down with it.

The symptom was strange. The test would buy the yearly plan and then look for a record of the purchase, and there wasn't one. The list of transactions was empty. The error said there was no account. Buying something that leaves no trace looked like the pretend shop having a bad day.

![Three cards: December 1, December 8 and December 18, each with what was blamed and what was changed]({img}/diagnoses.png "From the commits. The first card is the only one that blamed something outside the project.")

So I wrote the test to cope. Try the purchase. If there's no record, try again, up to three times. If there's still nothing, skip, because with no purchase there's nothing to judge. And if there is a record but Pro doesn't open, still fail, because that would be the app's fault.

It's a reasonable-sounding rule. It separates "the test machine let me down" from "my app is broken", and only reports the second. The trouble is that it decides which is which from the symptom alone. I had decided an empty list meant the machine.

Three days later I made one more change, and this one was right: the tests that use the pretend shop now skip when they run on an actual iPhone. The file lives in the project on my Mac, and a phone running the tests can't see it.

## The second diagnosis: one value in a file

On December 8 the real reason turned up, and it had been there since the first day.

The pretend shop file has a small settings section at the bottom. Most of it is housekeeping. One entry is an internal app ID, and in ThinkFlow's file it was set to "0".

![The settings line in the StoreKit file before and after December 8]({img}/line.png "The only change in that commit. The products and prices didn't move.")

A value there tells Apple's tools that this file is a copy linked to the real product setup on App Store Connect, rather than a file you've written yourself. So StoreKit didn't use what was in the file. It went past the pretend shop to Apple's own test store, the sandbox, and showed the test the products set up there.

Those products are real enough, but they aren't the ones in my file.

![Where the test thought it was getting products, and where it actually got them]({img}/paths.png "From the December 8 commit. Each line in the pink box was a symptom I had seen.")

The sandbox gave prices in dollars. Its yearly plan had no first-year discount, so the check for half price failed. And when the test bought a subscription there, it got "no account". The empty list of transactions I had blamed on the simulator a week earlier was this.

The fix was to leave that value empty. Then the file is read as what it is, a local file, and the test sees the shop it was written for. The half-price check and the yearly purchase test started running properly again.

Put the two weeks side by side and the first patch looks different. The rule was to skip when a subscription purchase left no record. The sandbox gave exactly that, every time. So the condition I'd built to recognise a flaky machine was the condition that showed up when the test was talking to the wrong shop. For a week, the clearest sign of the problem was being reported as a skip.

## The third diagnosis: the app got there first

Ten days later, on December 18, the product check failed again. Not every time. Only sometimes, and more when the Mac was busy.

The file was fine this time. The problem was the app.

When a test runs, it doesn't run on its own. It starts the app first, and the test runs inside it. And every time ThinkFlow comes to the front, it asks Apple for the latest products and checks your purchases, in case you bought Pro on another device or got a refund. That's what it should do for a person. When a test opens the app, it means the app is asking the real sandbox for products at the same moment the test is setting up its pretend shop.

![Two runs of the same test, one on a quiet machine and one on a busy one]({img}/race.gif "Drawn from the explanation in the December 18 commit, not measured. The order of the bars is the point, not their length.")

On a quiet machine the test usually got its own shop first. On a busy one, the app's request could land first, the sandbox's yearly plan was picked up, and once again there was no half-price first year.

The fix was small. If the app has been opened by a test, it doesn't go and fetch products when it comes to the front. Everywhere else it still does.

## The same symptom, three times

Look at the cards again and something stands out. The symptom on December 8 and the one on December 18 were the same: the test saw a yearly plan with no first-year discount. Both times the cause was the same as well. Something other than my file was answering the test. The first time it was a setting that sent it to the sandbox. The second time it was the app, going there on its own.

And the symptom on December 1, the purchase with no record, came from the same place too. All three times, the test was being honest about what it saw. I kept assuming it was looking where I'd pointed it.

On December 18 the tests became part of a short list of things that have to work in every release. The one for purchases says: five free threads, a tip that unlocks nothing, and a yearly plan that shows its first-year price and opens Pro when you buy it. Every one of those checks runs against the pretend shop. It took three tries to make sure that's the shop it actually sees.

[ThinkFlow is free to download]({app}), and the first five threads cost nothing. Somewhere in the project there's a small file pretending to be a shop, and these days the tests are actually reading it.
