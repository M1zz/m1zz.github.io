---
title: Start with the number you already know
description: My app for shop owners asked for costs one at a time, so it told a struggling restaurant it was rich. Asking for a rough total first fixed the answer.
date: 2027-01-29
app: Shop Check
page: OwnerProfit
store: 6843874174
tag: ownerprofit
image: https://m1zz.github.io/OwnerProfit/img/en/og.jpg
---
Picture a small restaurant that sells ₩26 million of food a month. The first version of my app would look at that and tell the owner that their pay this month was ₩26 million.

It wasn't a bug in the sums. Pay is sales minus costs, and no costs had been typed in yet. So the app took nothing away from twenty-six million and showed the result in its biggest letters.

The app is [Shop Check]({app}), and it exists to make the opposite point. Sales aren't profit. A shop can be busy all day and leave its owner with less than the minimum wage, and the app is there to show that number, per month and per hour. It isn't for bookkeeping. You're meant to open it about once a month and see whether things are okay.

It took one day to see to it that the first answer wasn't nonsense. What changed was the order of the questions.

## Every blank counted as zero

In the first version, from December 5, costs came as a list of six: ingredients, people, the place, fees, taxes and everything else. You opened each one and typed what you paid. The app added them up, took the sum away from your sales, and called the rest your pay.

That's correct once all six are filled in. Until then it's wrong, and always in the same direction. A cost you haven't typed yet is treated as a cost you don't have. The emptier the form, the richer you look.

Here's the sample shop I use for the app's screenshots. On the left is the first version's rule. On the right is the rule the app has now, given the same six costs in the same order.

![Two versions of the app as six costs are typed in one at a time]({img}/fill.gif "Both rules copied from the app's code and run on the same made-up shop. The grey part of the left bar is money the first version never mentioned.")

On the left, the pay starts at ₩26 million and falls with every line. After ingredients it's 16.2. After three of the six, it's still ₩9 million, which would be a very good month. You'd have to reach the last line before the number meant anything, and nothing on the screen told you that.

Look at where it ends up, too. With every box filled, the left side says ₩2.9 million. The right side says ₩2 million. The last ₩900,000 is money that goes out each month and doesn't belong to any line the owner could name. The first version had no way to show it, because it only knew what it had been told.

## People know the total before the parts

Ask someone what they spent on their last holiday and you'll probably get an answer. It'll be round, and it'll be roughly right. Ask them to split it into food, taxis and tickets, and they'll need a while.

A shop is similar. The sales figure is on the card terminal. What went out of the account in a month is something an owner can at least guess. How much of it was vegetables is a much harder question, and my list opened with the hard ones.

So on December 6 the app got a new section near the top of its first screen, called "Start with the totals". It has two boxes, monthly sales and monthly costs, and a line underneath saying that rough numbers are fine.

Type 26 million and 24 million, and your pay is ₩2 million. That's the answer after two numbers. It's as rough as your guess is, but it's in the right neighbourhood, and the first version needed nearly every line to get close.

After that, filling in the details does a different job. Your pay doesn't move when you enter the ingredients. What moves is the split between the costs you know and the costs you don't. At the start, all ₩24 million is unknown. Put in ingredients, people and the place, and 7 million is left. Put in everything you can think of, and the sample shop still has ₩900,000 with no name.

That number gets a colour of its own. The app puts it in orange and says that spending you can't explain is where money leaks.

## The rule was already in there

The odd part is how little code this took. The first version already knew how to keep a guess.

If you typed a figure for ingredients and later split it into meat, vegetables and sauces, the app held on to your first figure. It added up the parts, compared them with the guess, and listed the gap as unsorted. That's the same idea, working from day one, for every box on the list.

It just couldn't happen for costs as a whole. A guess was saved at the moment you split a box, and I'd shipped the costs already split into six. There was never an empty box at the top to type a guess into.

![Ingredients could keep a guess in the first version, and the cost total couldn't]({img}/one-level-down.png "The first version's rule, one level apart. The most useful place for a guess was the one place it couldn't go.")

The app even asked for a gut feeling elsewhere. Under the basic settings there was a box for what you think you take home, so it could compare that with the result later. It wanted your guess about the one thing it was going to work out for you, and had nowhere to put your guess about the thing it needed.

The change was about twenty lines in the part that does the arithmetic. If a box has nothing inside, the number you type is the amount. If it already has parts, the number you type is kept as your guess for the whole, and the parts are measured against it.

## When the guess is wrong

A rough total raises an obvious question. What if it's too low?

Say the owner of the sample shop guesses ₩20 million instead of 24. The app starts by showing ₩6 million of pay, which is too kind. As the costs go in, nothing changes for a while, since they still fit inside the guess. Then the fees go in, the lines add up to ₩21.25 million, and the guess is no longer possible.

![Monthly pay after each cost, for the first version and for two different guesses]({img}/wrong-guess.png "The same six costs, three ways. Once the lines add up to more than the guess, the app goes with the lines.")

From there the app believes the lines. It tells you the items inside add up to more than the total you entered, counts the larger figure, and your pay comes down to match. A low guess ends at the same ₩2.9 million the first version ended at. So guessing low can't leave you worse off than not guessing. It only means you start from ₩6 million instead of 26. Guess too high and the extra sits in the unknown pile, in orange, where you can question it.

And if you don't know one of the six at all, there's a button for that. It fills the line with a rough average for your kind of business and marks it with a question mark, so it doesn't pass itself off as something you typed.

## Not everything is known by the month

The app reached the App Store on December 9 with the totals on its first screen. Two days later I fixed the same mistake again, in a smaller place.

Every box wanted an amount per month. But nobody pays for an oven by the month, and insurance often comes as one bill for the year. Daily sales are what you see when you close up at night. For all of those, the owner knew a number, and the app was asking for a different one.

Now each line lets you pick how you know it: per day, per month, per year, or paid once. The app does the conversion.

![Four amounts in the units an owner knows, turned into monthly amounts]({img}/units.png "Made-up amounts in Korean won, run through the app's conversion. Days come from how many days a week you say you work, here six.")

It also allows for a common slip. If you've typed a day's sales into the monthly box and then notice, you switch the unit to "per day" and the number stays as you typed it. Only its meaning changes. You told the app something true, so it shouldn't make you say it twice.

## Two numbers

![The result screen with the totals, and the costs screen with known and unknown]({img}/app.png "The sample shop in the app. At 286 hours a month, ₩2 million works out to ₩6,993 an hour, below Korea's minimum wage of ₩10,320.")

A form that starts with the details is easy to build, because that's the order the arithmetic runs in. Parts come first, then the sum. The person holding the phone has it the other way round. They've got the sum, more or less, and would like some help with the parts.

[Shop Check is free]({app}), with no account, and your figures stay on your device. It counts in Korean won and uses Korea's minimum wage. The version in the store is in Korean as I write this, and the English one in these pictures is finished and goes out with the next update. If you run a shop, you could answer its first two questions before the kettle boils, and the one after that is the interesting one: where did the rest go?
