---
title: Is the store open tomorrow?
description: I cut my app down to one answer and made it free. Then I found out how many ways a single answer can be wrong.
date: 2027-01-17
app: DontGoMart
page: DontGoMart
store: 6450387984
tag: dontgomart
image: https://m1zz.github.io/DontGoMart/img/en/og.jpg
---
In most of Korea, the big supermarkets shut on the second and fourth Sunday of every month. In parts of Gyeonggi it's Wednesdays. In Ulsan it's one of each, and on Jeju it's a Friday and a Saturday. Nobody keeps that in their head, so you find out in the car park.

I make [DontGoMart]({app}). You pick your store and it tells you when not to go. That's a yes or a no, which sounds like the easiest thing an app could be asked to say.

By June this year the app was saying a lot of other things as well.

## Everything around the answer

You could keep a shopping list in it. You could star your favourite stores, and switch the list of closed days between a week and a month. There was a banner near the bottom of the main screen asking you to unlock Pro.

The banner was there because I had put locks on things in February. A free user could follow one store, and the list held five items. Reminders before a closed day were locked completely. Think about that last one for a second. The app exists so that you don't drive to a closed store, and the part that could stop you was the part you had to pay for.

On June 24 I took most of it out. The shopping list went, and so did the stars, the week and month switch, and a second set of screens that had been sitting in the project unused. That one commit added 819 lines and removed 2,228. The next day I opened every lock. Any number of stores, your own stores, reminders, all free.

![The main screen's sections before and after the cut]({img}/home.png "A diagram, with the sections in the order the code had them on each date.")

What was left got the space. Each closed day became a page from a calendar, with the number big and Sundays in red. Next to it I added words, because "D-17" makes you do arithmetic and "tomorrow" doesn't.

That was the plan, anyway. With nothing else on the screen, there was nowhere for a bad answer to hide, and I had several.

## "Sunday"

The words went like this. Today, tomorrow, in two days. Then this week and next week. Anything further away just got the name of the day.

For a store that closes on Sundays, that meant a column of cards saying Sunday, Sunday, Sunday.

![Four closed days as the June wording and the July wording described them]({img}/sunday.png "The two versions of the rule, run for the same Thursday. Orange is where the June version only said the day.")

Each card did have the date on it. But the bold line, the one I had added so you wouldn't need to read the date, said "Sunday" about a day more than two weeks off. Anyone glancing at that would take it to mean the coming one, and stay home for nothing.

I fixed it on July 9 by counting the weeks: "in 3 weeks, Sunday". It's a clumsy phrase. It's also the first version that told you which Sunday.

## The widget that got stuck on one date

A lot of the value of an app like this is in never opening it. You look at the widget and go.

Back in February the widget had a simple fault. The app wrote a sentence for it, such as "closed tomorrow", and the sentence stayed there until you opened the app again. The next day it still said tomorrow. I changed it so the app handed over a date instead, and the widget did its own counting.

One date, though. Once that day had passed, the widget had nothing else to count towards. It fell back to its plainest line, which in English is "Mart Closed". If you didn't open the app, it would go on saying that every day, on days when the store was wide open.

![Seventeen days of widget messages without opening the app, under the two versions]({img}/widget.png "Both rules replayed for a store that closes on the second and fourth Sunday.")

Since June 25 the app leaves the widget a list of the next 24 closed days, and the widget picks the nearest one that hasn't passed. You can ignore the app for months and it still moves along.

Look at the lower row, though. There's still a run of pink in the middle, and I'll come back to it.

## Nine o'clock

Then there were the reminders, the part I had just set free.

By default the app warns you three days ahead and again the day before. On July 9 I was tidying that up. There were two separate reminders on the day before, saying nearly the same thing, and there was a switch for one of them that did nothing at all. You could turn it off and the reminder still came.

So I removed the duplicate and connected the switch. It was a sensible clean-up, and it broke the reminder for anyone who had never touched the settings.

When an app asks an iPhone for a saved setting that was never saved, the phone doesn't say "there isn't one". It answers "off" for a switch and zero for a number. My settings screen knew that and filled in the defaults, so it showed the switch on and the time as 09:00. The code that booked the reminders had a default written down too, but in a way that could never take effect. It read "off" and zero.

As long as the switch did nothing, the "off" didn't matter. Once I connected it, the app believed it.

![Which reminders were booked, compared with what the settings screen showed]({img}/alerts.png "For a store closed on Sunday, if you turned reminders on and changed nothing else. Dates are when the code changed, so the update on your phone came a little later.")

For two months, the day-before reminder was shown as on and never sent. That's the one that says the store is closed tomorrow and today is a good day to shop. The zero was older. Since November 2025, a screen promising nine in the morning had been sending its reminders at midnight.

I fixed both on September 9. The code now asks whether anything was ever saved before it believes the answer. While I was there I found one more limit. An iPhone holds at most 64 waiting reminders per app and quietly drops the rest, so the app now books the nearest 60 and leaves the far future for later.

None of this ever showed up on screen. The screen said 09:00, with a switch that was on.

## This Sunday, next Sunday

While writing this, I ran today's wording for every day leading up to December 13, a closed Sunday, and found something I hadn't noticed.

The app can't say "this Sunday". On an iPhone set to Korea or the United States, a week begins on Sunday. So from Monday to Thursday, the coming Sunday belongs to next week, and the card calls it "next Sunday". On the Saturday eight days before, it's "in 2 weeks".

![The same closing day approaching, with the two names the app gives it]({img}/countdown.gif "Today's rules, replayed day by day. The card and the widget are both right about the date.")

Meanwhile the app has a widget just for Sundays, and it calls the same day "This Sunday". So does the answer you get from Siri. They mean the next Sunday that comes along, which is what people mean too. You can see the other version in my own App Store screenshots, where the card you send to friends says D-8 and "in 2 weeks" a few millimetres apart.

The pink run in the widget is the same sort of problem. When the next closing day is a week or more away, the small widget still says "Mart Closed", with no hint of when. I fixed which day it was looking at and never reread the sentence.

I haven't repaired either of these as I write. Both come from a phrase that made sense to me because I already knew the date.

## The short version is harder

The app didn't stay as bare as it was in June. In October it learned the days off of restaurants you go to. In November paid plans came back, for things like extra widgets and unlimited custom stores. The closing days, today's answer, the calendar and the reminders are outside of that and stay free, and people who had the app when everything was free kept everything.

There's also a new main screen you can switch on in the settings, where the date fills most of the top and turns red on a closed day. Under it, the next closed day is written as a date and a number of days left. It has no weeks in it. I didn't plan that as a fix, but a line like that can't get Sunday wrong.

![DontGoMart now: today's answer, the month, and the card to send]({img}/app.png "Today's app, photographed on Saturday, December 5. December 13 is eight days away.")

Cutting the app down took two days. Finding out whether the one thing left was true has taken since June, and I'm on my third meaning of the word Sunday.

[DontGoMart is free to download]({app}). If your store isn't in the list, you can add it with its own pattern of days. Trust the number on the card, and for now, read the words next to it twice.
