---
title: A cooldown you're allowed to break
description: I put a game's cooldown timer on takeout and shopping. A game can lock the button. My app can't, so it keeps score, and the score has a blind spot.
date: 2027-05-04
app: CoolTime
page: CoolTime
store: 6755988507
tag: cooltime
image: https://m1zz.github.io/CoolTime/img/en/og.jpg
---
In a game, you throw the fireball and its icon goes dark. A shadow sweeps around it like a clock hand. Until the sweep is done you can hammer the button as much as you like, and nothing comes out.

Now try that with fried chicken. You ordered on Friday and it's Sunday. The delivery app is right there and it would love to help. No icon is dark.

[CoolTime]({app}) is my attempt to paint that shadow on real things. You add something you spend money on, say how long to wait between two goes, and press Use when you've had it. The circle goes dark and slowly fills back up. The first version, from December 2, 2025, came with a set of suggestions: food delivery every three days, a café every two, clothes every two weeks, electronics every six months. Its welcome screen said it outright: like skill cooldowns in a game.

![A dial with a pizza darkens when it's used, fills over three days, and is broken on day two]({img}/sweep.gif "A drawing of the app's rule with food delivery set to three days. Breaking on day two starts the three days again.")

## The button that isn't grey

There's one place where I couldn't copy the game. A game owns the fireball. I don't own your dinner. If my app refused to let you press Use on a Sunday, the chicken would still arrive, and the app would simply not know about it.

So on a cooling item, the button isn't disabled. It's orange, it has a lightning bolt, and it says Break. Press it and a sheet comes up with the time left and one warning: using it now will lower your compliance rate. There's a box that asks why, which you can leave empty, and a place for what it really cost. Then you press Break cooldown, and the app writes it down.

![The home screen with orange Break buttons, and the sheet that opens when you press one]({img}/break.png "Screenshots from the current version, with sample data. Prices are in won.")

Two things happen at that point. The use is marked as a broken one, forever. And the wait starts over from zero. If you were two days into three, you aren't one day away any more, you're three.

That sheet has barely changed in a year. In the first version the warning had a headline too, "On cooldown!", sitting just below the time left. On November 29 I went through the app removing things that were said twice, and the headline went. When I split the app into free and paid in November, the warning stayed on the free side, along with the note and the cost.

There's a way around it, I should say. Press and hold a cooling item and the menu offers Reset cooldown. The item is ready again at once, with no sheet, no question and no mark. It's useful when you pressed Use by accident. It's also a back door, and it's been there since the first version.

## What the score can see

Since the app can't stop you, the compliance rate has to do the work the grey button does in a game. The sum is short. Take the number of uses, subtract the broken ones, divide by the number of uses.

Here are three people with the same rule, delivery every three days, over a 30-day month.

![Three rows of orders over thirty days with compliance rates of 100, 50 and 91 percent]({img}/rate.png "Worked out with the app's own formula. The three people are made up.")

The first orders every third day on the dot. Ten orders, 250,000 won, and a perfect 100%.

The second orders on day one, gives in two days later, and then stops for the rest of the month. Two orders, 50,000 won. Their rate is 50%, and it stays at 50% through nearly four weeks of not ordering anything.

The third gives in on the same day as the second, then goes on ordering every three days. Eleven orders, the most of anyone. They finish on 91%.

The rate only looks at uses, so it only moves when you use something. Not ordering leaves no trace in it. If you've slipped once and want the number to go back up, the one way to do it is to buy the thing again, on time. In a game that would make sense, because you're supposed to throw the fireball. The cooldown is there to pace you. Here, for a lot of the list, never pressing the button would be the best result there is.

## Counting what didn't happen

There is a second number beside it, the estimated savings for the month, and that one does try to count the orders you didn't place. It's been there since the first version as well, and its formula hasn't changed, apart from a guard against absurdly large amounts.

It works out how many times the rule would allow in 30 days. For delivery, that's ten. It subtracts the times you've used it this month, subtracts one more, and multiplies what's left by the price.

Try it on the first of the month. You've done nothing yet. Ten minus zero minus one is nine, times 25,000 won. The app says you've saved 225,000 won.

![Estimated savings start at 225,000 won on day one and fall to zero for someone who follows the rule]({img}/savings.png "The same formula for two of the people above. Below, what each suggested item shows before you've used it once this month.")

From there, every order takes 25,000 off until there's nothing left, including the ones that kept the rule. The person with the perfect 100% ends the month at zero. The welcome screens promise that every time you keep a cooldown, the app shows how much you saved. What the number does each time you use something on schedule is go down.

It also can't see slow things. An item you allow once a month comes to one minus zero minus one, so it's always zero. Electronics every six months, at 500,000 won, is the most expensive thing to give in to in the shopping list, and it will never add a single won. Coffee, at 6,000, opens every month on 84,000.

The trouble is what it compares you with. It measures you against the most your own rule allows. To know what you saved, it would have to know how often you ordered before you had a rule, and the app never asks.

It's labelled as an estimate, and the second person does get some credit here, 175,000 won. But the two numbers don't agree about who had a good month. Compliance picks the first person. Savings picks the second.

And I kept giving them more room. In the same clean-up on November 29, I took the counts of ready and cooling items off the top of the home screen, because the lists below already show them. What's left up there is compliance and savings. A day later I added a link under the savings figure that hands it to another app of mine, Toesagak, to show how much sooner you could quit your job.

## Before the phone comes out

There's one place where neither number gets a say. It's the moment before you press anything, when you want to know if you're still waiting.

The awkward thing about asking a phone is that the shop is also on the phone. I wrote that at the top of the Apple Watch app in November: take the phone out, and the shopping app is within reach one more time. The watch is for seeing the answer on your wrist and being done.

![The watch app showing a list of cooldowns and a ring with 1 day 20 hours left on food delivery]({img}/watch.png "The watch app. It shows what's cooling and what's ready.")

It shows the list, the ring and the time left. If you press Log a Use too early, it asks once: still cooling down, log it anyway? One button says Log It. The other says I'll Wait. Siri answers the same question out loud, and asks the same thing back if you tell it you've used something early.

I'll Wait does nothing. It closes the question and the ring carries on. It isn't counted anywhere, so neither of my two numbers will ever know you pressed it.

That's the press the whole app is for, and at the moment it goes unrecorded.

You can put cooldowns on five things for free in [CoolTime]({app}), and the warning and the watch app come with that. The circle is right about how long you have left. Go easy on the savings figure, especially on the first of the month.
