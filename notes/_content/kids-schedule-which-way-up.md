---
title: The calendar scored higher upside down
description: A daycare calendar photographed sideways gave my app nothing. My first fix picked a direction by how much it looked like a calendar, and upside down won.
date: 2027-01-21
app: Kids Schedule
page: CalendarSnap
store: 6789881830
tag: calendarsnap
image: https://m1zz.github.io/CalendarSnap/img/en/og.jpg
---
Turn a page upside down and most people stop reading. The text reader built into an iPhone doesn't mind. It will hand you the words from an upside-down page, neatly spelled, without mentioning that anything is wrong.

That would have been useful to know before August, when I was trying to teach an app which way up a photo was.

The app is [Kids Schedule]({app}). Daycares in Korea hand out a monthly calendar on paper, with a trip here and a birthday party there. You photograph it, and the app puts the whole month in your phone and reminds you the evening before. It does that by finding the row of weekday names and the dates under it, rebuilding the grid, and working out which box each bit of writing sits in.

![One calendar read in four directions, with the number of weekdays, dates and events found each time]({img}/four-ways.gif "A calendar I drew for this article, run on a Mac through Apple's text reader and the app's own code. Look at the top two numbers when it's upside down.")

In July it passed on the photos I had, including one calendar with 32 events on it. Then came a photo of an August calendar, taken sideways. The app found no events at all.

## Enough text to stop looking

I had thought about sideways photos. The app would read the picture as it came, count the lines of text, and if there were fewer than fifteen it would turn the picture and try again. My assumption was that text read the wrong way would come out as almost nothing.

This photo gave 37 lines the wrong way round. That was well past fifteen, so the app was satisfied and never turned it.

Those 37 lines were real text. They just weren't much use. Among them were four date numbers, where the right direction had 22.

![Date numbers read from the real photo: 4 in the direction the app chose, 22 in the right one]({img}/real-numbers.png "Counts from my notes on the fix. The real photo isn't shown anywhere in this article.")

A count of lines tells you that the reader found something to read. I'd been treating it as proof that the page was the right way up.

## Twenty-two dates agreed, and I threw them out

Turning the photo wasn't enough. Even read in the right direction, it still gave zero events, because there was a second bug waiting behind the first.

August 1, 2026 is a Saturday. So the first week on the page has a single date in it, a lonely 1 in the last box, and on this calendar a picture was sitting on top of it. The app never saw a 1. The first row it could see began with 2.

The app doesn't trust any single number, because numbers get misread. It lets them vote. Each date it can read says where the month must have started, and the most popular answer wins. This time all 22 gave the same answer: the 1st belongs one box before the beginning of the calendar.

![August 2026 with the first week hidden]({img}/hidden-first.png "Drawn from the bug. The answer was correct for a calendar whose first row had gone missing.")

That's a strange thing to say, and it's also exactly right. The arithmetic for every other date worked perfectly from there. But I had written a check that the month must start somewhere in the first seven boxes. Minus one isn't, so the app threw away the grid and everything in it.

I had put that check there to catch nonsense. What it caught was a unanimous and correct result that I hadn't imagined.

With both fixed, the photo went from 0 events to 24. Seven were one-off events. The other 17 came from a small timetable printed beside the calendar, the kind that says music is on Mondays at three, which the app spreads across the month.

## Looking like a calendar

To pick a direction, I replaced the line count with a score that knew something about calendars. Ten points for each weekday name in a row across the page, and one for each date number. If a direction reached 70, that was a calendar, and the app could stop there.

It was a better question than "is there text?", and it was still the wrong one. Two days later I had a calendar that scored like this:

![The right way up scored 62, upside down scored 70]({img}/scores.png "From my notes on August 20. The higher score was the useless one.")

Upside down won by eight points, and landed exactly on the mark I'd set for "stop looking".

It's fair, by the rules I had written. The weekday names are still in a straight line when you turn the page over. The numbers are still numbers. And the right direction had lost points for something silly: the reader had seen Mon as "Men", which isn't a day, so it didn't count.

What breaks upside down is the arrangement. The weekday row ends up under the dates, and runs from Saturday to Sunday.

![What the text reader returned in each direction]({img}/two-readings.png "The real output for my drawn calendar. Each number is placed where the reader said it was. A couple go missing, and that's normal.")

The part of the app that rebuilds the grid can't do anything with that. It expects the weekdays to run from left to right with the dates below them, gets neither, and returns nothing. The app then fell back on reading the page line by line, as if it were a letter, and came up with two events. Both were wrong.

That's worse than zero. When the app finds nothing, you know to try again. When it finds two, you might believe it.

## Asking for the thing itself

So I stopped scoring directions on their looks. The app now takes each direction all the way through. It reads the text, rebuilds the grid, pulls out the events, and counts them. The direction with the most events wins. The calendar score is only there to break a tie, and the line count comes last.

That sounds slow, and it isn't. Reading the text out of a photo is the part that takes time. Turning that text into events costs next to nothing beside it, so there was never a need to guess from the outside.

It can still stop early. If a direction gives eight or more events, that's a real month, and the others aren't tried.

I also taught it a few more ways a weekday gets misread, so "Men" is now a Monday. After that I turned the real photo through all four directions and got 24 events each time.

## Running the old versions again

For this article I drew a calendar with the same traps in it, hidden 1st included, and gave it to all three versions of the code, held four ways.

![Events found by three versions of the code with the page held four ways]({img}/three-versions.png "The blue band is the weekday row. These count events placed on a date. Where it says 0, the app would have fallen back to reading line by line.")

The top row is the app I had in July. It fails even when the page is straight, because of the hidden 1st.

The middle row is something my notes from August don't mention. My first fix handled a page lying on one side and failed on a page lying on the other. The app tries the directions in a fixed order and stops at the first one that looks good enough. On one side it meets the right answer first. On the other it meets the upside-down one, which scores 99 against 100 for the right way up, and stops there.

On August 17 I had checked the fix against a photo of one calendar, lying on one side. It gave 24 events, and I wrote that it was verified. It was, for that side.

## What the app still can't tell

Both fixes are in version 1.0.3, and that's still how the app picks a direction today. You can edit what it found before you save, and if the page covers several classes, it drops the events that belong to the others.

![Taking a photo, checking the events, and seeing today]({img}/app.png "Kids Schedule today, with sample children and a sample notice.")

Counting events works when there's a grid. A plain letter from the daycare doesn't have one, so every direction gives zero, and the choice falls back down the list until it reaches the number of lines. That's the same test that failed on the August photo. My notes have no case of it failing on a letter. In July they had no case of it failing on a calendar either.

The app does show you the list before it saves anything. If a month comes back with two events in it, don't believe it.

Reading photos is free in [Kids Schedule]({app}), however many you take. Hold the page any way you like.
