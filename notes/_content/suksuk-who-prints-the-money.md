---
title: A central bank at the kitchen table
description: My pocket money app gives a family its own currency. For five weeks this autumn, the parents weren't the only ones who could print it.
date: 2027-01-05
app: SukSuk Allowance
page: FamilyBank
store: 6790130891
tag: suksuk
image: https://m1zz.github.io/FamilyBank/img/en/og.jpg
---
Why can't sand be money? Because there's tons of it everywhere. A cow is valuable enough, but it's too heavy to carry to the shop. And a family's own coins are worth something only because the parents don't print them whenever they feel like it.

That's lesson two of ten in an app I make, written so a parent can read it out loud to a child. For five weeks this autumn, the app itself broke the last rule. A child's phone could ask for coins and get them.

The app is [SukSuk Allowance]({app}). A family makes up its own currency, calls it beans or stars or whatever they like, and the parents run the bank. Children get paid in it, spend it at a shop the family sets up, save it, and try investing it. This is about what it takes to make invented money behave like money, and about the door I left open.

![A child's phone asking for coins under the old rule and the new one]({img}/ask.gif "A drawing, not a screen recording. The balances come from running the two versions of the rule. The wording of the replies is shortened.")

## Where a coin comes from

Most pocket money apps could be a notebook. There's a number for each child, and it goes up and down. The first version of this one, from July 12, already wanted to be something else. The comment above the function that pays allowance says, in brackets, "parent = central bank".

You can see it in what the function does. It adds the amount to the child's wallet, and it writes a line in the ledger. It doesn't take the amount from anybody. No parent has a balance that goes down on payday. The coins didn't exist a moment ago, and now they do.

Spending is different. When a child buys thirty minutes of games from the family shop, the coins leave one wallet and arrive in another. Nothing is made and nothing is lost. Putting money into savings works the same way, from one pocket to the other. Interest is new money again.

![Which actions make coins, move them or remove them]({img}/supply.png "Taken from the app's money engine. Gains and losses on practice investments also change the total.")

By that first evening there was a Market tab that added it all up: every wallet, all the savings, everything invested. It's labelled money supply, the same thing a real central bank watches. If you've been generous this month, that's where it shows.

## A year is too long

The bank sets interest, and here I had to leave real banks behind.

Put 1,000 coins in a savings account at 5% a year and come back in a week. You've earned about one coin. It's correct, and there's nothing to look at.

The rates in this app are weekly. It starts at 5% a week, and the parent can move it anywhere from 0 to 20. The 1,000 coins are 1,050 after one week and 1,216 after four. The guide for parents suggests putting half of the child's wallet into savings, then looking at the interest together a week later. That only works if there's something to see.

![1,000 coins at 5% a week and at 5% a year]({img}/week.png "The weekly line uses the app's own sum, rounded to whole coins each week.")

The curve gets steep. After half a year it's 3,557. Anyone running this bank should know that before promising 20%, which is why there's a calculator next to the lessons where you can drag the rate and watch what happens by week 52.

## Making money weaker

The first version also let prices rise. There's a price index that starts at 100, and a weekly rate that begins at 2%. A thousand coins left in a wallet are still a thousand coins, but after 26 weeks they have the buying power of 598. Saved at 5%, they come out ahead, at 2,125.

![What 1,000 coins can buy over 26 weeks, in a wallet and in savings]({img}/power.png "The same formula as the inflation experiment in the Learn tab, at its starting settings.")

It's a lot to explain in one sentence to somebody who has just learned to count change. The lesson uses a balloon with a slow leak.

The index is a thermometer, though. It doesn't reach into the shop and change the price tags. The shop has its own rule: a snack has a real price in Korean won, and one number, the exchange rate, turns that into coins. The note under the inflation slider asks the parent to raise the prices of snacks and toys a little as the index climbs. The bank announces inflation, and a person has to go and make it true.

## Twelve hours of talking to the wrong person

The first commit is from 9:38 in the morning. It had lessons, and they were addressed to the child. They were tidy little essays about barter and scarcity, with words like "durability" in brackets.

At 9:44 the same evening they'd all been rewritten. The reader was now the parent. Each lesson became something to say, something to ask, something to do together in the app, and one line to remember. "Would a Lego brick pass the five tests?" is one of the questions.

The app had been trying to teach. A bank at home already has someone there to do that, so the app's part is to hand them a script that takes ten minutes.

That evening also brought the child's phone. A parent can turn a device into one child's screen, with their wallet, their investments and their history. Leaving that screen takes the parent's PIN. Giving allowance had been behind the PIN from the first morning, and now the whole phone was. The setup screen says it plainly: only people who know this PIN can pay out allowance or change the interest rate.

## The other way in

On November 3 I taught the app to listen to Siri. You could say the name of the app and ask it to give a child their allowance, without opening anything. It went through exactly the same function as the button did, so every coin got its line in the ledger.

It was the same function. It wasn't the same door. The button sits behind the PIN, and the function knows nothing about PINs. It just makes coins. The PIN had always been checked on the way to the button, and Siri doesn't walk that way.

So on a phone set up as a child's, the screens were locked and the voice wasn't. You could ask for a thousand coins and get them. You could ask again. The most it would give in one go was ten million.

The ledger would have shown every coin. That's some comfort, but a central bank that finds out from its own records that somebody else has been printing is not in a good position.

## Closing it

The fix went in on December 8, and it's only a few lines. Before it makes anything, the request now looks at whose phone it's on. On a child's phone it stops and says to use a parent's device. Asking for a balance still works there, but only for that child's own. On any phone, both requests now need it to be unlocked first.

A week and a half earlier I'd written the app's first tests, 33 of them. Until then, an app whose whole job is handling money had nothing that would notice if the sums changed. Some of those tests read like rules for a small country. Paying moves money without creating any. The first deposit into an empty account doesn't collect interest for the ten weeks before it.

They all passed, and the Siri door was open the whole time. The tests asked whether the bank could count. None of them asked who was allowed to walk into the vault.

![The parent's actions, the market and a child's account in the app today]({img}/app.png "The app today, with a made-up family.")

## What the parents hold

There are only a few things to decide when you run this bank. You choose the name, how much a coin is worth, what interest it pays, and how often you give in and make more. The app does the sums every week, and those are never the hard part.

The currency, allowance, the shop, weekly interest, three practice funds and all ten lessons are [free in SukSuk Allowance]({app}), for up to two children and ten things on the shelf. Rising prices, barcode payments and syncing between devices are in the Pro plan. Prices are entered in won for now, wherever you live.

Lesson two still ends the same way. Your coins are worth something because you keep your promise about making them. It's the one part of the bank I can't write any code for, but at least the phone in your child's hand isn't making them anymore.
