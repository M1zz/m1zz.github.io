---
title: I checked 45 countries against the gazette
description: I thought public holidays were rules to calculate. A one-day error in Singapore sent me through every country in my app, and the mistakes were mostly announcements I hadn't read.
date: 2027-02-25
app: Goldweek
page: Goldweek
store: 6755983135
tag: goldweek
image: https://m1zz.github.io/Goldweek/img/en/og.jpg
---
In Singapore, Deepavali in 2027 is on Thursday, October 28. Until November 8 my app had it on the Friday.

One day doesn't sound like much. But the app exists to find the day of leave that joins a holiday to a weekend, and here the one-day error removes the answer. With a holiday on Friday there's nothing to suggest, because the long weekend is already there. With a holiday on Thursday, Friday is exactly the day the app is there to point at.

![The last week of October 2027 with the holiday on Friday, then on Thursday with Friday as a day of leave]({img}/week.gif "The same week, as my app had it and as it was announced.")

I make [Goldweek]({app}), an iPhone app that keeps count of your leave and shows where a day off will stretch a holiday the furthest. It can only be as right as its list of holidays, and for most of this year I had the wrong idea about where such a list comes from.

## Holidays looked like arithmetic

A lot of public holidays really can be worked out. Christmas is December 25. Easter has a formula, and Good Friday is two days before it. Lunar New Year follows the Chinese calendar, which the phone already knows. If a holiday lands on a Sunday, many countries move the day off to Monday, and that's a rule you can write down as well.

So that's how I built it. Each country was a set of rules, and when a date was wrong I went looking for the rule I'd got wrong.

For a while the method worked. On September 29 I fixed a batch of them across four countries. Korea had changed its law in 2023 so that Christmas on a Saturday earns a day off in lieu. Two Korean holidays can fall on the same date, and then there's a substitute for that too. In Japan a substitute holiday keeps moving until it finds a day that isn't already a holiday. Every one of those was a rule I'd written too simply, and each fix was a better rule.

The same commit had something in it that didn't fit, and I didn't make much of it. China's days off are published each year by the State Council, and no formula gives you them. I typed in the notices for 2024 to 2026 and had the calendar say, for any year after that, that the dates weren't confirmed yet.

Five days later China showed me why. To build its long holidays, the government declares certain Saturdays and Sundays to be working days. My app had been treating those as ordinary weekends, in its suggestions and in its count of leave, on days when people had to be at their desks.

At the time China was the only country the app handled that way, and I left it at that.

## A message from Singapore

In November someone wrote about Singapore's dates for 2027.

Singapore is another country that publishes a list. The Ministry of Manpower had put out the 2027 dates on June 18. My table stopped at 2026, so for 2027 the app fell back on calculating, and for holidays that follow the Islamic and Hindu calendars a calculation is an estimate.

![Three Singapore holidays in 2027, with the calculated date beside the announced one]({img}/singapore.png "Each one is a day out.")

Hari Raya Puasa was a day early and Deepavali a day late. Hari Raya Haji was a day early as well. That one did the least harm, because the calculated date was a Sunday and the app gives Monday off in lieu of a Sunday.

The dates had been public for almost five months. I hadn't got a rule wrong. I just hadn't gone and read the list.

That changes the question. If Singapore's list had come out and I'd missed it, what else had been announced that I was still guessing at?

## Every country, that night

![Five commits from 11:47 on the night of November 8 to 11:05 the following night]({img}/audit.png "Times are from the commits.")

The Singapore fix went in at 11:47 pm. Fourteen minutes later came the commit for everything else. I'd compared 2026 and 2027 for all 45 countries against two open holiday datasets, and wherever they disagreed with my app, I went to the government's own announcement to see who was right.

The results don't have much in common except their source. China had published 2027, working weekends included. Korea had made Labour Day a public holiday from 2026, with a substitute when it lands on a weekend. Taiwan gives December 31 off when the following January 1 is a Saturday. Chile and Colombia each had a law that adds or moves a day off next to a weekend. South Africa had declared November 4 a holiday for local elections.

None of those can be calculated. Each one was a decision somebody made, and it was written down in a notice or a law that I could have found.

The one I think about most went the other way. In Ireland, when a public holiday falls on a weekend, my app had been moving the day off to the next weekday, the way many countries do. Irish law doesn't. It says you're owed something for the day, such as a paid day off or extra pay, and leaves the choice to your employer. I had applied a tidy rule to a country that doesn't have it, and the app had been handing people a Monday off that their employer was under no obligation to give them.

## Eleven of nineteen

The next evening I did the same for regions, 68 of them, and Spain was where it hurt.

Spain's regions each choose some of their own holidays, and the full list is published in the state gazette every October. I knew this. When I added Spain in September, my commit said the 2026 table was the gazette's.

![Spain's nineteen regions, with the days added to and removed from my 2026 table for each]({img}/spain.png "Green days were holidays I didn't have. Orange days were holidays I'd made up.")

Eleven of the nineteen regions didn't match it. Fifteen days were missing and two were in my table that shouldn't have been. Madrid lacked both November 2 and December 7, and in 2026 both are Mondays. That's two three-day weekends the app didn't know about in the capital. Valencia had Maundy Thursday, which isn't a holiday there that year, and didn't have March 19, which is.

I can't tell you where my first table came from. The commit says the gazette and the table says otherwise. What I can say is that the second time I worked with the gazette's text open beside the code, and the 2027 table went in the same day.

Australia, Scotland and two American states had gaps too, though smaller ones. Scotland had a holiday for the World Cup in June 2026.

## A test that reads the calendar

Fixing the tables was a day's work. What I wanted was to never again be five months behind a list without knowing it.

So there's now a test that knows when the lists come out.

![Five countries with their announcement seasons and the month from which a missing table fails the test]({img}/seasons.png "The orange line is the first month the test complains.")

It covers the five places where the app depends on a yearly announcement. For each one I wrote down when the announcement season ends. From that month on, if next year's table is still empty, the test fails and says which country and which year.

A test isn't normally supposed to look at today's date, because then it passes one day and fails the next without anybody touching the code. This one does it deliberately. The thing it's checking for is time going by while I do nothing.

## The days nobody can announce early

Some holidays don't have a season. Korea's local election day in 2026 was a one-off, and a commit of mine from May corrects it from June 4 to June 3. A government can declare a day off a few weeks ahead.

A new version of an app takes days to reach people. So since November 2 the app can be sent a correction without one. I can add a day, take one away or rename one for a country or a region. Phones pick it up when the app is opened, checking at most every twelve hours, and they keep what they last received if they're offline.

And you don't have to wait for me. You've been able to add your own holidays and hide any of mine since May.

## What the list is now

I still calculate what can be calculated. Easter hasn't needed an announcement in a long time. But where a government publishes the dates, the app carries the published table, and the code beside each one says which notice it came from. For a year that hasn't been announced, the calendar tells you so.

The check found mistakes in both directions. Some were days I didn't have, and some were days I'd invented. The invented ones are worse, I think, because someone could plan around a Monday off that isn't theirs.

[Goldweek is free to download]({app}), and keeping track of your leave costs nothing. Singapore usually publishes the following year's list in June. If I haven't typed in 2028 by next August, a test with Singapore's name on it goes red.
