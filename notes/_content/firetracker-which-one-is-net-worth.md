---
title: Which one is net worth? I swapped the words three times
description: Two words, total assets and net worth, and an app that kept getting them wrong. Over four months the labels flipped, the help page disagreed with the app, and a forecast quietly counted debt.
date: 2027-04-28
app: Toesagak
page: FireTracker
store: 6779654854
tag: firetracker
image: https://m1zz.github.io/FireTracker/img/en/og.jpg
---
Say you own ₩300 million worth of things: a flat, some savings, a few shares. You also owe ₩100 million. Ask anyone at a bank and they'll give you two numbers with two names. Your total assets are ₩300 million. Your net worth is ₩200 million, what's left once the debt is paid.

For more than five weeks this summer my app had those names the other way round. For four and a half months the help page on its website did too, and for part of that time the app and the page disagreed with each other.

I make [Toesagak]({app}), an app for working out when you can afford to stop working. The name is Korean, roughly "looks like it's time to quit". You list what you own and what you owe, and it gives you a date. Almost every number in it starts from one of those two words. This is how I got them wrong, more than once, and what each mistake did to the numbers people were looking at.

![The same household labelled in five different ways]({img}/labels.png "What the app and its support page called the same two amounts at different times. Dates from the commit history.")

## The first version was fine

On June 4, the first week of the app, the asset screen got a switch with two sides, Total assets and Net worth. It only appears if you have entered a debt, because without one the two numbers are the same. That part was right, and it's still how the switch works now.

The trouble started on the dashboard, with a card meant to answer a smaller question: what changed since the last time you looked?

## Debt counted as an asset

At one in the morning on June 8 I rewrote that card and wrote a rule into it. The commit says it in one line: debt is also an asset. Total assets = assets + debt. Net worth = assets − debt. If your debt goes up by ₩11 million, total assets go up by ₩11 million and net worth goes down by ₩11 million.

The help text on the card explained why. Debt is part of your list, it said, so when it grows, the amount of money you're working with grows too.

Here's what that rule does, played out on the household from the start.

![Debt rises by 11 million and two rules report different changes]({img}/debt.gif "The June 8 rule and today's rule, given the same change. The household is made up. The rules are copied from the app's code.")

Nothing was bought. Nothing was sold. A loan simply got bigger, and the June 8 card told you your total assets had grown. Under the normal meaning, total assets didn't move at all.

It gets worse the other way. Borrow ₩11 million and spend it on shares, and the shares already appear on your list of things you own. The rule then adds the loan on top, so the card says total assets went up by ₩22 million. The same money is counted once as the shares and again as the debt that paid for them.

In the same commit, the big number on the asset screen changed its label from Total assets to Sum of assets. So on June 8 the word total meant one thing on the dashboard, and on the asset screen it had been taken off the number it used to name.

## Seventeen minutes of being right

Three days later, at 1:00 a.m. on June 11, I rebuilt the change card as bars running left and right from zero. This time the rule was the ordinary one. Assets go right, debt goes left, and net worth is what's left between them. The help text even gave the correct example: borrow ₩11 million to buy shares, and assets go up by ₩11 million, debt by ₩11 million, net worth by nothing.

At 1:17 a.m. I made another commit called "unify the terms". It took that correct card and renamed its rows. The bar for what you own became Net worth. The bar for what's left after debt became Total assets. Then it carried those names across the whole app: the trends tab, the asset screen, the breakdown page, the switch.

The comments I left in the code say I was matching "the user's terms". The commit doesn't say whose terms those were, or why they won. What I can see is the result. From that night until July 19 the app used the swapped names nearly everywhere it showed them. It was consistent, and it was backwards.

![Two events run through three sets of rules from the app's history]({img}/rules.png "Worked out with the change rules as they were in the code on each date.")

The table above is the clearest way I've found to see it. The June 8 rule gets the total wrong. The June 11 names get both rows wrong, but in a tidy way, which made them harder to notice. Each row on its own looks reasonable. Only next to the others do you see that the app has given three different answers to the same question.

## A help page written on the worst night

The next night, June 12, I gave the app its name and put up a support page with a short FAQ. One of the questions was what the two words mean. The answer was written while the app was at its most consistently wrong, so it matched the app: net worth is the sum of what you own, total assets is that minus your debt.

On July 19 I put the names back. The commit for that day says the terms were standardised so that total assets is always at least as large as net worth. The release notes for version 1.0.1, written the same night, admit that some screens had shown them reversed before.

Nobody touched the FAQ.

![A timeline of where the words were wrong]({img}/timeline.png "Each red stretch begins and ends with a commit.")

So from July 19 the app said one thing and its own help page said the opposite. It stayed that way until October 24. The fix is one line in a long commit that translated the app and its website into 24 languages, listed between the language pages and a shortened promotional text. The answer had been on the page since June 12.

## The switch that left and kept working

The bottom line on that timeline is a different kind of mistake. This one didn't swap a word. It changed a number.

In September I cut the dashboard from twelve cards to eight. One card I removed was asset composition, because the asset tab shows the same chart with the same words. It was a fair cut. But that card had the Total assets and Net worth switch on it, and when the card went, the switch went too.

The year-end forecast on the dashboard still read the switch. It started from whichever number the switch was set to, and with nobody able to touch it, it stayed on its default. The default was total assets.

So from September 11, if you had a loan, your projected wealth at the end of the year started from everything you owned, with the debt still inside it. For the household in this post, the forecast began ₩100 million too high. A small label next to it did say it was based on total assets. There just wasn't any longer a way to change it, or any reason to suspect you should.

It was fixed on October 16, in the same commit as a new first screen. The fix in the code is one line. The forecast always starts from net worth now. The comment I left next to it says the dashboard has no switch, so the forecast has to start from the number with the debt taken out, and that before this it had been inflated by exactly the debt.

The same commit fixed two other names that had drifted from what they measured. A card called "since last month" was really comparing with last week. "Recent savings rate" was the rate you planned, not the one you had. The same kind of thing every time: the label said one thing, the sum did another.

## Six cards in five days

There's one more thing in the June commits that I want to put on the record, because I think it explains the rest.

![Six designs for the same dashboard card]({img}/cards.png)

Between the night of June 7 and the night of June 12, the change card had six designs. A bar chart. Plain numbers. One stacked bar. Bars from zero. A switch with a rolling total. Bars that slide into each other when you flip the switch. Every commit was about how the card should look, and in the history the definition moves along with the drawing. The rule that counted debt as an asset arrived with the plain numbers. The stacked bar arrived with total = net + debt. The bars from zero arrived with debt on the negative side, and the renaming came seventeen minutes after them.

The last of those six commits also fixed something real. It made sure the bars always add up to the list of items under them, so you can see which asset or loan made the change. That's the right instinct. The numbers should be checkable against something. The words weren't checkable against anything except my memory of what they'd meant the night before.

## What it says now

![The asset screen with the total assets and net worth switch]({img}/app.png "The current asset screen, using the app's sample data.")

The switch on the asset screen reads Total assets, then Net worth. Total assets is everything you own. Net worth is that minus your debt, so it can never be the bigger of the two. The breakdown page spells out the sum with your own numbers in it, total assets minus debt, so you can check it against the list below. The year-end forecast starts from net worth, every time, and the help page says the same thing the app does.

None of that is clever. It's two words used the way a bank uses them, written down once and then left alone.

If you have a loan, open [Toesagak]({app}) and flip that switch. The gap between the two numbers is your debt, and that's the whole check. In late June you'd have seen exactly the same gap, with the names on the wrong sides of it.
