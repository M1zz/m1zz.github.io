---
title: An empty answer is not a refund
description: Someone used a code for my timer's paid plan and was asked to pay anyway. One of the three causes was a rule that erased a purchase whenever the App Store had nothing to say.
date: 2027-03-12
app: Rereminder
page: Rereminder
store: 6752551268
tag: rereminder
image: https://m1zz.github.io/Rereminder/img/en/og.jpg
---
When an app asks the App Store what a person has bought, there are at least two ways to get the answer "nothing". One is that they bought it and got a refund. The other is that they bought it, and the store can't tell you so at the moment, because they've signed out of their account, or the phone was just reset, or the store hasn't finished waking up.

The two answers look identical. Until September 5 my app treated both as a refund.

The app is [Rereminder]({app}), a timer that rings before the end as well as at the end. It has a paid plan called Pro. This is about the worst thing a paid plan can do, which is to ask someone for money they've already paid.

![The same four events under the old rule and the new one]({img}/latch.gif "Step 2 is the whole bug. The store says nothing, the old rule writes that down, and a paying user sees a price.")

## The message

The report said that someone had used a promotional code and the app was still telling them to pay.

I followed it and found three causes. They had one thing in common. Each only showed up when Pro arrived from outside the app.

That's more common than it sounds. If you tap my buy button, the app is right there when the purchase completes, and everything updates. But there are other ways in.

![Four ways Pro can arrive from outside the app]({img}/outside.png)

In each of those, the purchase happens somewhere else, and the app has to go and find out. My app turned out to be bad at finding out, in three separate ways.

## A record I kept to be safe

The first cause was the one that did lasting damage, and I'd written it as a safety measure.

Asking the store takes a moment and needs a connection. So the app keeps its own small record that says "this person has paid". I put it in the Keychain, the part of the phone that survives deleting an app, so that Pro would come back straight away after a reinstall, without waiting for the store.

The rule for keeping that record up to date was one line long. Whatever the store says now, write it down. If the store says Pro, the record says paid. If the store says nothing, the record says not paid.

That second half is the bug. I had built the record to cover the moments when the store can't answer, and then I let the store erase it in exactly those moments. One empty reply, and the note that was supposed to outlast a reinstall was gone.

## Up is certain and down is not

The repair starts from an observation about evidence.

When the store says "this person has Pro", that's reliable. Nothing makes it say so by accident. When the store says nothing, it might be a refund, or it might be any of the innocent reasons from the start of this article. The same silence covers all of them.

So the record can't be symmetric. It goes up on the store's word. To bring it down, I need a better reason than silence. The term for a switch like that is a latch.

The better reason exists, but it's in a different place. The list I'd been reading is the list of things you currently own, and a refunded purchase simply isn't on it. That's why I couldn't tell the cases apart from there. The store also keeps a full history of purchases, and in that history a refunded one is still listed, marked with the date it was taken back.

So now, when the record says paid and the store's current list comes back empty, the app reads the history before it does anything.

![The five cases of purchase history and what happens to the record in each]({img}/revoked.png "These are the five cases in the app's tests for this rule.")

The first row matters most. An empty history is the absence of evidence, and the function returns "no" for it. I left a comment there, saying that returning "yes" would bring back the bug this code was written to fix. A single sign-out would wipe a paying user's purchase.

The fourth row is there for people who ask for a refund and later buy again. As long as one purchase in the history is still good, they've paid.

## Two functions nobody called

The other two causes were about timing.

Redeeming a code always goes the same way. You leave the app, the App Store opens, you redeem, you come back. For the app to notice, it has to ask the store again when it returns to the front. I had written a function to do that, and when I searched the project for the places that called it, there were none.

![Two functions with no callers, and where they're called now]({img}/callers.png)

A second function, the one that loads the products and prices, had no callers either. That one could leave the paywall showing a price that was an empty string.

The third cause was in the screens. The check for "is this person Pro?" was a plain lookup that views read once when they were drawn. After a purchase, a restore or a code, the answer changed, and the screens weren't told. A padlock stayed on a feature you now owned until you quit the app and opened it again. Five screens read that check, and all five now watch for the change.

Any one of the three would have been enough to put a "pay" button in front of someone who had just redeemed a code. I can't tell from the report which one it was.

## The same hole, one promise over

Thirteen days later another message came in. This person had had lifetime Pro, and now it was gone.

They hadn't bought it. When I first added paid features in February, I gave everyone who already used the app Pro for free, permanently, since they'd come when everything was free. That promise needed a record too, and I had stored that record in the app's ordinary settings.

![Where the two kinds of entitlement were stored, before and after September 18]({img}/kept.png)

Ordinary settings are deleted with the app. If you were one of those early users and you removed the app and installed it again, your promise went with it. The clues the app had used in February to recognise an existing user were stored in the same place, and they went too. So nothing was left to restore it from.

I'd spent September 5 making the purchase record hard to lose, and I had not looked at the record beside it. The two are promises of the same weight. One was in the Keychain and the other was in the settings.

Now the free-for-good record is kept in both places, and either one is enough. A second Keychain mark, which is given to people who paid early or were promised Pro, also counts as proof. The app checks for all of these at launch and when you tap Restore Purchases. There's a line in Settings too, "Had Pro before but it is gone?", which runs the same check when you tap it.

## What I chose not to automate

There was an easier fix, and I didn't take it.

I could have run February's recognition test again on anyone who seemed to have lost Pro. But that test only meant something on the one day it first ran, when the paid version had just arrived and a phone either had a history with the app or didn't. Months later, a brand new user builds the same kind of history within days. Running it again would hand out lifetime Pro to people who installed last week.

So recovery looks only at records in the Keychain. That leaves some people the code can't help. If you reset your phone, or reinstalled before the Keychain copy existed, there's nothing on the device to find. For them the line in Settings says so, and asks them to write to me through the feedback form on the same screen. I sort it out by hand.

It's slower than an automatic guess, and I think that's the right cost. A wrong "no" to someone I made a promise to is bad, and I can put it right when they write. A wrong "yes" to everyone can't be taken back.

## Where it is now

The plans have changed since September. There are yearly subscriptions alongside the one-time purchase, and a subscription can't be a latch, because it's supposed to end. It gets a mark with an expiry date instead. The same rule from this article applies to it. An empty reply from the store doesn't remove the mark. It closes by itself when the date passes, and it's removed early only when the history shows a refund.

Twelve tests guard these rules now. The first one in the file is named after the thing I'd got wrong, and it checks that an empty list is not a refund.

[Rereminder]({app}) is free to download. If you ever paid for Pro and you're looking at a price, open Settings and tap "Had Pro before but it is gone?". If that doesn't bring it back, write to me from the same screen.
