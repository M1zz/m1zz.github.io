---
title: What was that salary really worth?
description: A 20% raise was a pay cut in the US and a real raise in Japan. I put 19 countries' prices in my app, then had to decide what it says when it doesn't know.
date: 2027-05-06
app: Toesagak
page: FireTracker
store: 6779654854
tag: firetracker
image: https://m1zz.github.io/FireTracker/img/en/og.jpg
---
Say you earned $4,000 a month in 2019 and $4,800 in 2024. That's a 20% raise over five years, and it's also a small pay cut. American prices went up by 22.7% in the same time, so just to stand still you'd have needed $4,908.

Nobody tells you this. The number on the payslip got bigger every time.

I make [Toesagak]({app}), an app for working out when you can afford to stop working. The name is Korean, roughly "looks like it's time to quit". It keeps track of what you own and tells you a date. On August 1 I added a calculator to it that does the sum above for any salary you remember, in nineteen countries. The sum itself is one division. What took the rest of the year was everything the app didn't know, and what it did about that.

![A $4,000 salary from 2019 grows with prices until it passes $4,800]({img}/worth.gif "US prices from the table in the app. The salaries are made up.")

## One raise, nineteen answers

You take the salary and divide it by that year's price level. Do it for two years, compare, and you have what economists call the real wage. Korea's labour ministry defines it the same way.

So the only thing the app needs is a list of price levels. The app carries one for each country, from 1995 on, made by a small script that asks the World Bank. I run it again when a new year of figures is out.

Here's the same 20%, over the same five years, put through all nineteen lists.

![What a 20% raise from 2019 to 2024 was worth after prices in 19 countries]({img}/raise.png "The app's sum, run in a script on its own price tables.")

In Japan or Switzerland that raise was a good one. In Germany it was almost exactly nothing. In the UK you'd have gone backwards, and in India you'd have lost nearly a tenth of what you could buy.

The table has two holes I know of. Taiwan isn't in this World Bank series, and neither is a single figure for the euro area, so neither is in the app.

## The year that hasn't been counted

Prices for a year are only settled after it's over. But the salary people most want to check is the one they have now.

My first table handled that with a guess. It was for Korea only, pieced together by hand, and for 2026 I'd filled in a number based on the central bank's forecast. It looked just like the other numbers in the list. The same day, according to my to-do list, I threw the table out and let the script write it. The forecast went with it. Now every list stops at the last year that's been published, and any salary after that is measured with that last year's prices.

For Korea that's 2025. For the US it's 2024.

![US price levels from 2019 to 2024, then the 2024 level repeated]({img}/lastyear.png "The US list in the app today.")

That's more honest, but it isn't harmless. Put in $5,000 for 2024 and $5,300 for 2026, and the app says you're 6% better off, because as far as it knows prices stood still for two years. There's a sentence about this under the explanation, and I still think the headline number should carry the warning itself. A forecast would've been wrong by a little. This is wrong in one direction, always the flattering one, and it's the newest raise that gets flattered.

I found another gap while checking this article. My release notes said that work abroad is calculated with that country's prices. That holds if all of your salaries come from one country. The country is one setting for the whole list, so if you earned yen for three years and then came home to won, switching to Japan turns every row into yen. It doesn't convert anything, it just changes the sign next to the number. You can check one country at a time, and the notes should've said so.

## The app that wouldn't open

The salary calculator went into my project at 21:05 on August 1. Thirty-two seconds before it went a fix for something much worse: the app was quitting the moment you opened it.

The cause was about as far from salaries as you can get. On July 22 I'd given the app permission to use iCloud, so that people could send me feedback from inside it. That was the only reason. But the part of the system that stores your records looks at that permission too. If it finds one and you haven't said otherwise, it assumes you'd like your records synced, and switches syncing on.

Syncing has rules about how records are laid out, and mine didn't follow them. So the records failed to load. And for that case I'd left in a line that a lot of projects start with, the one that says: if this fails, stop the app.

The fix is one setting that says not to sync. I can't tell from my history whether the broken version reached anyone's phone. The 1.0.2 release notes do say it was fixed.

![What happened when the app couldn't open its records, at three dates]({img}/open.png "Three stages of the same failure.")

Look at the middle row, though. I'd removed one reason for the records not to open and left the app's answer to all the others as it was. It took me until November 2 to change that. Now if your records can't be opened, the app leaves the file alone and starts anyway with an empty page. It tells you that nothing has been deleted, but that what you add now won't be saved.

Until then, anyone in that spot would've had an app that closed itself every time, with all of their records sitting safely inside and no way to know it.

## A raise that cost you money

There was one more number in the app that looked surer than it was.

Another calculator draws your money over your whole life, and for that it has to turn a salary before tax into one after tax. Since June it had done it with six rates. Under 30 million won a year you keep 90%, under 50 million you keep 86%, and so on down to 62%. The rate applied to the whole salary.

![Take-home pay under the old six rates and under the real rules]({img}/steps.png "Both rules run in a script for salaries from 70 to 90 million won.")

So there was a cliff at every step. One won short of 80 million, the app said you'd take home 65.6 million. With that last won, you took home 60.8 million. A raise of one won cost you 4.8 million. Real tax doesn't work like that, because a higher rate only touches the part above the line.

It lasted until December 7, the day I added other currencies. Left alone, a salary in euros would have been measured against those Korean steps. I replaced the six rates with the actual rules, first for sixteen countries and then for thirty-two, checked against official calculators or payroll calculators wherever I could find one.

And this time I wrote down what to do about the rest. Switzerland isn't in the list, since the same salary can differ by 15% after tax depending on which canton you live in. If you use euros in a country I haven't done, the app doesn't pretend you're German. It says it isn't calculating tax and asks you to type in what you take home. For the US and Canada it warns you right under the result that state and provincial tax is missing.

## What it says now

![The quit date, a loan calculator and the basis for take-home pay]({img}/app.png "Toesagak today, with sample data. Every figure on these screens is invented.")

That screen on the right is the one I'd like the salary calculator to learn from. It shows which rules it used, for which year, what it left out, and where each rule came from. The salary calculator knows its list ends in 2024, and it should say so next to the answer, where you'd see it before you feel good about your raise.

Tracking what you own and seeing your date is free in [Toesagak]({app}), and so is the take-home calculation. The salary calculator is part of the paid Plus plan. The sum, as you've seen, fits on the back of a payslip: 4,800 divided by 4,000, divided by 1.227. Under 1 means it wasn't a raise.
