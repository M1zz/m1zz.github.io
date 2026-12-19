---
title: A tip jar the reviewer couldn't hear
description: I added a coffee tip to my free app and asked for it only on the day it saved you a trip. App Review sent it back twice, because the screen kept going quiet.
date: 2027-02-18
app: DontGoMart
page: DontGoMart
store: 6450387984
tag: dontgomart
image: https://m1zz.github.io/DontGoMart/img/en/og.jpg
---
Imagine you're checking someone's app before it goes on sale. In its settings there's a section asking for a small tip. You tap it. The section says it's loading, and it goes on saying that. From where you sit, the button does nothing at all.

My first rejection from App Review said the support button didn't respond, and when I read my code afterwards, that was one of the ways it could have happened. The second rejection came after I'd fixed it, and it was about the opposite case. The purchase worked, and still nothing happened.

I make [DontGoMart]({app}). In most of Korea the big supermarkets close on set days each month, and the app tells you whether your store is open today. In June I made every part of it free. In July I added a way to say thanks with money, and I spent three days learning that a payment button has to talk.

![What the screen said after you tapped, in three versions from July 12 to 14]({img}/says.png "Taken from each version's code. Pink means the screen gave you nothing useful.")

## Charging for thanks

The idea is in the first line of the commit from July 12: charge for gratitude, not for features. Nothing would be locked. Instead, on the one day the app had actually done its job, it would ask.

That day is easy to spot. If a store you follow is closed today and you opened the app, it has just saved you a drive to a dark car park. So on those days, and only those days, a small card appeared under the answer and offered to buy me a coffee. There were three sizes in the end, coffee, cake and a meal, at $0.99, $3.99 and $7.99. They could be bought again and again. A settings section offered the same three any day, for people who went looking.

The card didn't show up for everyone on every closed day. You had to have opened the app five times and done three real things in it, such as sharing a closing day with someone. That was the same bar the app already used before asking for a review. If you said "later", it left you alone for 30 days.

![The rules for when the tip card appears, in July and now]({img}/gate.png "The July rules from the planning note, and today's from the code.")

## Two silences before review

I didn't see either rejection coming, partly because I'd already been fooled by silence twice that same day.

The first was in my own test runs. The card never showed up. I checked the rules, the days, the counts. The rules were fine. My usual test setup had no list of products attached, so the app found zero tip options and quietly hid the card. Hiding it had been on purpose. A tip card with nothing to buy shouldn't be shown. It also meant that "broken" and "working as designed" looked the same.

The second was that once I attached the product list, the settings section sat on "Loading tip options" in my debug builds and never moved on. The cause was a file path in the project settings that went up two folders when it needed to go up three. One `../` was missing.

So by the evening of July 12, I had found two ways the tip could fail without a word, and fixed the two causes. I didn't change the fact that it failed without a word.

## The first rejection

The version went to review, and it came back. The reviewer had pressed the support button and got no response.

When I read the code with that in mind, it was obvious. If the tip options failed to load in the reviewer's setup, the settings section said "loading" forever. There was no state for "this didn't work". And if they did load and the purchase then failed, the app wrote a line to a debug log, which nobody but me would ever read. A parent approval request didn't get a word either.

I can't tell from my notes which of those the reviewer hit. The fix on July 13 covered all of them. Loading has a spinner now. If it fails, the spinner turns into a button that says the options couldn't load and lets you try again. A failed purchase pops up a message telling you so. If a parent has to approve it, the app says it's waiting. And if the store sent back a product with an empty name, or with its internal ID where the name should be, the app shows its own name for it instead, like "A cup of coffee".

## The second rejection

That build came back too, for a different reason. The tips were the kind of purchase you can make again and again. To the reviewer, it looked like you paid and then nothing in the app made use of what you'd bought.

That one was fair. In the July 12 version a successful tip replaced the card with a small thank-you card, and the settings showed a badge. Pay $0.99 and the screen changed a little. It didn't feel like anything had happened, because barely anything had.

So the purchase got a moment of its own. When a tip goes through, 60 pieces of confetti fall over the whole screen, a quarter of them coffee cups, cakes and hearts. A card springs up in the middle saying thank you, with the number of tips you've sent so far. The phone gives a short success buzz, and VoiceOver reads the thanks out. Tap anywhere to close it, or it closes itself after 4.5 seconds. If you've asked your phone to reduce motion, there's no confetti, only the card.

![The thank-you moment from July 14]({img}/thanks.gif "Redrawn from the app's own confetti code, with the same counts, timings and fall speeds.")

The card shows the count from the badge in settings, which already read "×3" if you'd tipped three times. That count is kept in iCloud as well as on the phone, because the store keeps no lasting record of tips that can be bought again, and a reinstall would otherwise wipe it.

## Coming back to say thanks

The same night I added one more thing that review hadn't asked for.

If you had tipped, then on a closed day, about three times a year, the app would show the confetti again with a different card. It says, roughly, that it hasn't forgotten you, and that it saved you a wasted trip today too. There's a button to send another coffee and a button to close it. It never shows more often than every 120 days, and only on a day the app had just been useful. The note in the code explains the limit: thanks repeated too often turns into noise.

That reminder is still in the app. It's the one part of the July work that is still only this app's.

## What it looks like now

In October the tip moved to a tip screen I share across my apps. The thank-you after a purchase now lives there, so the July confetti card was retired and only the reminder kept the confetti. Every old tip and old coffee purchase was carried over into the new count.

The rules for asking got stricter. The app still asks only on a day a store you follow is closed, and only after five opens and three real actions. On top of that it now waits 60 days after asking, 180 days after you tip, and after three "laters" it stops asking.

One thing changed under that moment that I should be honest about. In November the app got paid plans again. On a closed day, if you're on the free plan, the card that appears is an offer for Plus, and only people already on Pro see the request for a tip. The tip itself still unlocks nothing. The day I chose for asking hasn't moved.

![DontGoMart on an open day, and the month view]({img}/app.png "On an open day there is nothing to ask for, so nothing appears.")

All of the July fixes were about one habit. Each time a step failed, my code chose to say nothing, whether that meant hiding a card, waiting forever or writing to a log. On my own phone that looked tidy. To someone trying to pay me, it looked broken.

[DontGoMart is free to download]({app}). Most days it will tell you the store is open, and it won't ask you for anything.
