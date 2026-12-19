---
title: 5:23:41 is not a time of day
description: For eight months my countdown to bedtime ticked in hours, minutes and seconds. Then I noticed it read like a clock, and that after bedtime it started counting up.
date: 2027-04-16
app: Burning Parchment
page: BurningParchment
store: 6758995390
tag: burningparchment
image: https://m1zz.github.io/BurningParchment/img/en/og.jpg
---
[Burning Parchment]({app}) shows your day as a sheet of parchment that burns from the moment you wake up to bedtime. Under the fire there is a number: how long you have left. On the home screen widget, from May to October, that number looked like this: 5:23:41.

Since October 15 the same widget says "5h 23m". This is the story of the eight months the countdown ticked, from the Dynamic Island in February to October, most of which I spent making the seconds work, and the day I took them out.

![The same widget, before and after]({img}/same-widget.png "Drawn for this article from the widget's layout. The parchment is simplified.")

## Seconds that move by themselves

A widget on iPhone doesn't run all the time. The app hands the system a list of entries in advance, each one a picture of the widget at a certain moment, and the system swaps them in when their moment comes. If you want a number to change every second, you'd need 3,600 entries an hour.

There is a way around that. The system has a timer text that counts by itself. You give it a date, and it draws the distance to that date as hours, minutes and seconds, ticking every second, without the app doing anything. On February 10 the Dynamic Island got exactly that: a countdown to bedtime, ticking once a second, in a small monospaced font.

On May 14 I gave the home screen widget the same thing. The commit's reason was that the countdown would stay live to the second, even after a change in settings, without waiting for the system to ask the widget for new entries. In the record of those months, a countdown that moved every second is what I kept building toward.

## Two clocks that disagreed

A ticking widget raises a question a static one doesn't: ticking towards what? The app and the widget each had to know when bedtime was, and they didn't always agree.

The first disagreement, on May 13, was a quiet one. The widget read the bedtime hour from storage shared with the app, with 23 as the fallback in case nothing had been saved yet. But the way it read the value returns 0 when there's nothing there, not "nothing". So the fallback after it never applied, and a widget with no saved settings counted down to midnight.

![The default that never applied]({img}/midnight.png "From the May 13 commit. The keys are the real ones.")

The same day the widget started working out bedtime from the number of seconds the app said were left, so both would start from the same point. On May 25 it went back to calculating from the bedtime hour and minute directly. A comment from that day says the other path had a timing race that caused mismatches. On May 29 the commit for version 1.0.5 listed a mismatch between the widget and the app, and the fix went the other way again: the widget would read the exact bedtime the app had saved, and prefer it.

That is three different answers in two and a half weeks to the question of where bedtime comes from. Every one of them was in service of the seconds. A widget showing minutes can be a few seconds off and nobody sees it. A widget ticking next to the app, a second apart, looks broken.

## A clock that leaned

On August 18 the widget's countdown sat off to one side.

![The timer keeps room for its longest self]({img}/width.png "From the August 18 commit. The box is drawn here to show the space the system reserved.")

The system's timer text reserves enough width for the longest number it might ever have to show, so that it doesn't jump around as the digits change. Inside that reserved box, the text started at the left. So a countdown that I had centred was centred as a box, and leaned as a number. The fix set the alignment explicitly for each widget size: centred in the small and large widgets, left in the medium widget and on the lock screen, where it lines up with the text above and below.

None of this would have come up with a plain line of text.

## October 15

On October 15, in a commit mostly about four new kinds of fire, the widget section starts with this: the widget showed clock numbers like 5:23:41 instead of a time left.

Three things were wrong with the timer text, and the commit names all three.

The first was how it read. "5:23:41" has the shape of a time of day. On a home screen, where the real clock is right there, a number in that shape reads as another clock.

The second was what happened after bedtime. The timer text counts towards a date. When the date passes, it keeps going, the other way. The widget's entries are a minute apart, so until the next one arrived with the sleeping screen, a widget for an 11 PM bedtime could show 0:01, 0:02, 0:03, counting up from bedtime like a stopwatch.

![Passing bedtime, old and new]({img}/bedtime.gif "Drawn for this article. Each frame is ten seconds apart.")

The third was a crash. The Live Activity used a timer that counts over a range, from now to bedtime. If it was drawn in the short moment after bedtime and before the app had ended it, the range ran backwards, from now to the past, and that could crash.

The widget's fix was to stop asking the system to tick. It already made one entry per minute for the next two hours. Now each entry carries its own words, "1h 23m" or "23m", and nothing moves between them. Minutes are rounded down, so close to bedtime it says "0m" until the next entry brings the sleeping heart. It is up to a minute less exact, and it never counts the wrong way.

## The island at the top of the screen

The Dynamic Island took two more days.

On October 25 I changed when it appears. It had been there all day, and the commit gives the reason that mattered: touching the top of the screen kept opening the app, because tapping a Live Activity does that and it isn't something an app can change. So the countdown now appears only in the last hour before bed by default. You can switch it off, or choose all day.

On October 26 it lost its seconds too. The commit says the timer's "1:23:41" read like a time of day. The countdown now uses the system's relative style, which writes it as a length of time, and once bedtime has passed it says "Sleeping" instead of counting anything. The Live Activity also now tells the system that it goes stale at bedtime.

![Eight months of the countdown]({img}/months.png "Dates from the commits.")

## What the seconds were for

The main screen still shows seconds, under the fire, while the app is open and running. That is the one place where a second can actually be watched going. A widget and the island are glanced at. Burning Parchment is about the shape of a day, how much of the page is left, and at a glance "5h 23m" says that.

What the seconds did do was create work. Two sources of bedtime that had to agree to the second. A reserved width that pushed the number sideways. A count that ran on past zero. A range that could run backwards. Each of those was a reasonable fix to a real problem, and none of them would have existed with a line of text that changed once a minute.

One more piece of that work disappeared on November 2. The app had still been saving the exact bedtime for the widget every second. The widget had stopped reading it on October 15, so the app stopped writing it.

## Today

The widget now changes once a minute, and the Live Activity shows hours and minutes for the last hour and then says you're asleep. The fire is still the part that moves.

If you'd like a day that burns down quietly on your home screen, [Burning Parchment is on the App Store]({app}). The widgets and the countdown on the lock screen come with it.
