---
title: A fortnight of "that's not how leave works here"
description: My leave tracker knew what a day off was. Then people in other countries began writing in, and each message took away something the app had assumed.
date: 2027-03-23
app: Goldweek
page: Goldweek
store: 6755983135
tag: goldweek
image: https://m1zz.github.io/Goldweek/img/en/og.jpg
---
On September 29, everything my app knew about weekends was one line of code. If the day is a Saturday or a Sunday, you aren't working.

The line was new that day, and it fixed a real fault. Thirteen days later it was gone. In its place was a much longer question, and the settings screen had a new first question of its own: how do you work?

I make [Goldweek]({app}), an iPhone app that keeps count of your leave and shows where a day off will join a public holiday to a weekend. For that it has to answer one thing about every date on the calendar. Would you have been at work?

![One week off counted for six different working lives, appearing row by row]({img}/week.gif "Six people take the same week off. The counts come from the app's rule, run in a small script.")

## The line I'd just written

Until the end of September, Goldweek counted squares. Book Friday to Monday and it took four days from your allowance, weekend included.

The repair was to stop counting squares and count working days. I gave the app one place that decides whether a date is a day off, and made every screen ask it. The whole answer was three checks: is it Saturday or Sunday, is it a day you added yourself or part of your own school break, is it a public holiday in your country.

It looked finished. A rule that short tends to.

## A week of messages

The first one in my commit log is from October 6, from someone in South Africa. Their country wasn't in the app, and they wanted to type in their own holidays. By a quarter past three that afternoon there was an entry at the end of the country list for everywhere else. It has no holidays until you add them, and a switch to make one repeat every year.

It's a small feature. What it did was remove the first thing the app took for granted, which is that it knows where you are.

The second came from the Middle East, and it was about my line. In Saudi Arabia and Qatar the weekend is Friday and Saturday. My rule would have charged someone there a day of leave for resting on a Friday and handed them Sunday for nothing. A little over two hours after the first change, the app had three Gulf countries, each with its own weekend, and people who'd entered their own country could pick theirs.

Then somebody asked whether they could choose if they work at weekends at all.

I hadn't thought of that as a setting. But the picker already existed for the do-it-yourself country, so 75 minutes later it was open to every country: your country's usual weekend, Saturday and Sunday, Friday and Saturday, Thursday and Friday, one day only, or none. The code still saves that choice under a name that says it's for custom countries. It was, for an hour and a quarter.

![A table of nine assumptions with the time each was removed and where the message came from]({img}/assumptions.png "Nine things the app believed, in the order it stopped believing them.")

## Whose holiday is it?

The next morning's message was from Spain, and it went after the third check, the one about public holidays.

Spain's regions set some of their own. If you live in Catalonia and work in Madrid, a day can be a holiday on your street and a normal Wednesday at the office. I had one box for "your region". It needed two, and it needed me to decide which one your leave follows.

It follows work. The holidays where you live show on the calendar as an empty ring, something to know about without being a day off. There's a switch that says you rest on those too, and it starts off, because I couldn't guess.

That evening the same idea came back bigger. Someone's head office was in another country, and its holidays mattered to their week. So the second box now takes a whole country.

In between those two, a public servant wrote about something I'd never have found by myself. At their workplace you can't take leave in the days around a public holiday. For an app whose main trick is finding the day next to a holiday, that's a hard thing to hear. The setting that came out of it blocks one, two, three or five working days either side, and the app stops suggesting them. If you book one anyway it warns you and lets you.

## A day that isn't a day

At 8:36 that night the word "day" went.

In Italy there's a kind of leave you take by the hour. You leave two hours early and it comes out of a balance. Goldweek had whole days and half days.

So a leave can now be hours and minutes, and the app asks how long your working day is. It starts at eight hours. Two hours is a quarter of a day until you tell it otherwise. Five days later another message from Italy pointed out that the working day isn't the same length all week, so you can set it by weekday. One hour on a seven-hour Friday is a seventh of a day.

Seventeen minutes after the hours, the Netherlands. This person works part-time and has Fridays off. A Friday isn't their weekend and it isn't a holiday, and it certainly shouldn't cost them leave. Some weeks they swap it for another day.

I added weekdays you never work, and a way to move one for a single week. In the place that answers the question, that took two changed lines. Part-time days simply join the weekend. That's the benefit of having asked in one place. The Friday person and the Friday-and-Saturday country arrive at the same answer by different doors.

![The three checks from September 29 above the nine that the same code makes today]({img}/rule.png "The top list is the rule I thought was complete.")

## Thirty hours of yes

Look at the times in that table. From the first change to the eighth is under thirty hours. I said yes to every message. Each was from a person the app had been quietly wrong about.

But I'd been answering letters, and I hadn't looked at the result from the chair of someone who works Monday to Friday in an office. For them, Settings had just grown a second home region, a rule about holidays they'd never heard of, a length for their working day, and a row of weekdays asking which ones they don't work. The build of October 9 shows that row to everybody. Each of those was the answer to one person's message, and to everyone else it was a question about a life they don't have.

There was a smaller mess inside the count as well. Goldweek keeps snapshots of your records so you can go back, and restoring one turned half days into whole ones. The snapshot had never stored how long a leave was. The commit that added hours put that right, because by then a length was something every leave had to carry.

## Ask how they work first

On October 12 the app got a question that comes before the others. How do you work? Fixed days, part-time, or shifts.

![Three cards for the fixed, part-time and shift patterns and what each one opens]({img}/pattern.png "The third one arrived with the question, after a message from someone on shifts.")

Pick fixed and you see nothing more. Part-time opens the weekdays. Shifts was new that day, for people whose days off change every week: you mark dates as work or off, a week at a time, and those marks win over everything, so a public holiday you're rostered on costs a day of leave like any other. Hourly leave got a switch of its own in the same change. Off, the hour buttons and the working-day setting disappear.

The pattern you pick also decides what's counted. If you set Fridays off as a part-timer and later switch to fixed, the app keeps your Fridays but stops using them.

The note I left beside that code gives the reason in one line: people record their days off in different ways. I hadn't added a pile of features that week so much as found out that "a day off" was a pile of questions, and I'd put them all on one screen for everyone. Asking the pattern first means most people answer one of them and never see the rest.

## Still one place

The messages didn't stop. In November someone told me their leave year begins on the day they were hired, the 21st, and someone in the United States explained leave that builds up a little with each payday. Both are in.

The thing from September that survived is the shape, one place that answers and every screen asking it. The line itself was gone within a week. I'd guessed at how people work from a single case, and the place I'd put the guess turned out to be worth more than the guess.

![Goldweek's calendar today, with weekends and holidays coloured for the country chosen]({img}/app.png "Today's app.")

[Goldweek is free to download]({app}), and keeping track of your leave costs nothing. If the week it draws isn't the week you work, that's a message I'd like to get. The form is in Settings, under Help.
