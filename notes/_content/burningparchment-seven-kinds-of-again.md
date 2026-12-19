---
title: Christmas is just another birthday
description: I built a page that counted the Christmases, birthdays and New Years you have left. Three days later I took Christmas out, because it kept giving the same number as your birthday.
date: 2027-02-07
app: Burning Parchment
page: BurningParchment
store: 6758995390
tag: burningparchment
image: https://m1zz.github.io/BurningParchment/img/en/og.jpg
---
Say you were born in June 1990 and you live to 83. From today you have 47 Christmases left. You also have 47 New Year's Days, and 47 first days of spring. You have 46 birthdays, one fewer only because of where the last one falls.

For three days in November my app showed you all four of those numbers, one under the other, as if they were four different things to think about.

[Burning Parchment]({app}) shows your time as a sheet of parchment that burns. There are pages for the day, the week, the month and the year, each its own sheet. This is about one more page, the one that kept changing what it was for.

![The page's history, from October 14 to November 8]({img}/rebuilds.png "Every commit that changed what the page was. Orange marks the ones about Christmas.")

## A page for the time that's left

It started on October 14 as something narrower. You told the app which hours of your week were really yours, say weekday evenings and Saturday, and a parchment burned only while those hours were passing. The rest of the time it sat still and waited, with no flame.

On November 5, at 2:18 in the afternoon, I widened it. The page became "time left". Your free time was now one kind of thing it could count, and next to it were others, worked out from your birthday and how long you expect to live: Christmases, birthdays, New Year's Days, the first day of spring, weekends and full moons. Each one showed how many had already turned to ash, when the next one was, and the rest as a grid of small embers.

Three hours later I replaced the parchment on that page with a grid of dots you could count yourself, and added a way to make your own counts. You could say, for example, that you see your parents nearly every day until you're twenty and on a handful of days a year after that, and the page drew it.

Just before midnight the release notes for the next version went in. The first line in English was "Count the Christmases and birthdays left". On November 6 a build was made with those notes.

## The same number, four times

Here's what that list looked like for the person in the first paragraph. I copied the app's counting code into a small script and ran it from today.

![How many of each thing are left, as the November 5 page counted them]({img}/same.png "The app's own counting, life expectancy 83 (the default), counted from December 19, 2026.")

Christmas, New Year's Day, spring and your birthday all come once a year. However you dress them up, the page was saying one thing four times: you have about forty-seven years left. Weekends and full moons were different numbers because they're different lengths of time. The other four were the same number under four names.

On November 8 at 7:58 in the evening I took Christmas, New Year's Day and spring out. The commit says it in one line: they're "once a year", the same as a birthday, so they go.

What replaced them was a different way of choosing. Instead of picking days that mean something, the page picks beats that have different lengths. A day. A week. A month. A season. A year. Four years. Once in a lifetime.

![The seven beats and how far apart each one is]({img}/beats.png "The gap between one and the next, on a log scale. The birthday is the only one left from the old list of four.")

So the list became mornings, weekends, full moons, changes of season, birthdays, February 29 and Halley's Comet. Each one is there because nothing else on the list repeats at its pace. The birthday stayed as the one-a-year beat, because it's the one of the four that belongs to you.

Halley's Comet last came by in February 1986, before the person in the first paragraph was born. They have one left. The app's note says the next one is in the summer of 2061.

## A parchment for every beat

Seven minutes later each beat got its own small parchment. It's the same idea as the app's main pages, at a different speed. A sheet starts fresh at the last time the thing happened and is completely burned by the next time. The morning sheet burns through in a day. The weekend sheet takes a week, the full moon's a month. The Halley sheet takes seventy-six years.

![Seven parchments burning at their own speeds]({img}/burn.gif "A drawing, using the app's own calculation of where each beat is. Ten days pass in four seconds. Most of them barely move.")

A list of numbers tells you how many. Seven sheets burning at different speeds show the same time cut into different lengths. In one frame of the drawing, the morning is half gone, and so is the stretch between one comet and the next.

The same commit moved the page. Until then it sat between the day, week, month and year pages. Now it's at the very end, after the year, and you can turn it off in settings.

The free-time parchment from October didn't go anywhere. It's still the first thing in the row of choices along the top of the page, next to the list of everything you've counted, your own counts, the seven beats and a button to start a new count. It's the one sheet on the page that doesn't burn on a fixed clock. It burns when your hours are passing and waits when they aren't.

At 10:03 the beats got their details. Each one now says exactly how far apart it is and how regular it is. Full moons come every 29.5 days on average, anywhere from 29.3 to 29.8. Halley's Comet comes roughly every 76 years, anywhere from 74 to 79. February 29 comes every four years, except that it skips once a century and comes back once every four hundred years. Under each little parchment there's a countdown to the next one, in two units, like "15 days 19 hours". On the day itself it says it's today.

The full moon is the only beat that the app can't read off a calendar. It works it out from one known full moon, on January 21, 2000, and the average length of a lunar month, 29.530588853 days. Every sheet after that is that many days long. Halley's Comet is the opposite. There's no formula at all, just a short list of dates when it comes closest to the sun: 1910, 1986, 2061 and 2134.

## Counting the other way

There's one more change from that day.

The counts you make yourself had been getting more personal all day. At 11:06 in the morning they got templates for the people and things you'd want to count: parents, children, friends, travel, pets. Each template asks two or three questions and draws a curve of how much of that time you get each year. At 3:19 in the afternoon the people templates became one, where you write a name and choose who they are to you. For a person, the page stopped saying what fraction of your time together was gone and started saying how many more of their birthdays you'll be there for.

At 6:40 in the evening I added the other direction. Every one of those counts only ever went down. Now, next to the number that shrinks, there's a line that grows: days together. You can mark today with a date and, if you want, one line of text. Each day counts once. The commit title puts it as "next to what shrinks, something that piles up".

## The notes had already said Christmas

At 10:21 that night I rewrote the release notes for version 1.2.3 in all 24 languages. The commit says, without decoration, "Christmas is gone". The English list now begins with seeing how many full moons you have left, then keeping the days you share with the people you love.

The build made eleven minutes later, number 15 of version 1.2.3, has no Christmas in it at all. It has mornings and a comet instead.

If you want to see your own seven, [Burning Parchment]({app}) puts the page after the year. Your comet is probably the one with a single ember left.
