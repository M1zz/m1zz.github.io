---
title: I removed every empty box from my food diary. Then I put five back.
description: In July I decided empty spaces were what made people quit a food diary. Over the next five months empty spaces kept coming back, and I had to work out which ones were allowed.
date: 2027-04-17
app: Sekki
page: RoutineCamera
store: 6755164924
tag: sekki
image: https://m1zz.github.io/RoutineCamera/img/en/og.jpg
---
Picture a box drawn for Thursday's dinner, with nothing in it. You ate something on Thursday. You just didn't photograph it. A week later the box is still there, tinted red with a red border, and if you use VoiceOver it tells you this is where your streak broke.

That box was in my app until July. I make [Sekki]({app}), a food diary made of photos. Sekki is Korean for the three meals of a day, and you keep it by photographing what you eat. This is about the empty spaces in it: how I decided they were the problem, took them all out, and then spent the rest of the year letting some of them back in.

## What a blank says

The design note I wrote in July lists three reasons people give up on a food diary. Perfectionism: if you can't fill it all in, why fill any of it. Avoiding bad days: the days you ate the most are the days you least want a record of. And plain tiredness from logging.

Then it names the cause it wanted to go after. The grid drew the boxes you were supposed to fill before you filled them. So an empty box read as a failure, and the note says no amount of softer colour would change that while the box existed.

I wrote the reasoning down. I didn't write down where it came from. The commit says the change rests on research into why people stop logging food, and it stops there.

## Taking them out

The first step came on July 24, and it was the most direct. Until then a day only counted towards your streak if breakfast, lunch and dinner were all there. Two meals logged was a broken streak. After that day, one meal was enough to keep the day.

The red went too. The box on the day your streak broke had a pale red background and a solid red border, and VoiceOver read it as "Your streak broke here". It became the same grey dotted box as any other empty one, and the spoken label became "Not logged, it picks up again with your next entry". In the stats, "longest streak", which can drop back to zero, was replaced by "days logged", which can only grow.

Two days later the grid went. The home screen became a feed: only what you'd logged, in time order, with nothing drawn for anything you hadn't. If you didn't log on Thursday, Thursday wasn't in the feed. The grid stayed behind a setting, for anyone who wanted it.

![The same week as the old grid, the July feed and today's photo strip]({img}/week.png "A drawing with a made-up week and the app's sample photos. The rules for what each version shows come from the code.")

I thought that was the answer. The feed had nothing in it that could be read as a failure, because it had nothing in it that wasn't done.

## The first one back

It was five weeks before I drew an empty box again.

The trouble with a feed of finished things is that it doesn't remind you of anything. The meal you're about to eat isn't in it until you've eaten it, and by then you may not have photographed it. On September 1 I added what the code calls a ghost: a dotted space for the meal that's coming up.

It follows rules I wrote out in the commit. It appears an hour before the meal time you've set and stays for two hours after. It shows one meal at a time, the earliest open one. It sits in the feed in exactly the place the meal would go once logged, so taking the photo fills it in where it already is. Tap it and the camera opens for that meal. And if the time passes, it goes away.

![A dotted space for lunch appears before the meal time and either fills or disappears]({img}/ghost.gif "A drawing of the feed, using the ghost's real window: one hour before to two hours after. The app draws the space with a dotted line.")

The commit gives the reason for that last rule in one sentence. It doesn't leave past misses behind, so that it doesn't build up a pile of empty spaces and add pressure. An empty space about the next hour is an invitation. The same space, kept after the hour has gone, is the red box again.

## Seven days of dots

The second one tested that line, and I'm not sure it passed.

On October 17 I added a card to the top of the feed. It was a small grid of dots: the meals you'd chosen to look after, down the side, and the last seven days across. A filled dot for a meal you logged. A grey dot for one you didn't. In today's version, today's missing meals get a dotted outline instead, because the day isn't over. Above it was a count of days where every chosen meal was there.

The reason is in a code comment. The feed only shows what you logged, so whether you're eating regularly has to be seen somewhere else. That's true. But a grid of meals by day, with grey where you didn't, and a count of complete days is the July grid with smaller boxes.

On November 4 the card became hidden by default. You can still open it from a button, and the goal bar that went with it was removed. The commit lists both changes and doesn't say why.

## A calendar of what you ate

The third return was a calendar, on November 20. The days you ate show a photo of that day's food instead of a number. At the top of the home screen a strip shows the last seven days the same way.

![The seven-day photo strip on Sekki's home screen today]({img}/strip.png "With the app's sample meals, every day in this week has a photo.")

The rules for the strip's empty squares are in a comment at the top of its file, and they're the clearest statement I've made of the whole idea. A past day with nothing in it is a quiet grey square, with nothing to say you skipped it. Today, if it's still empty, isn't an empty day. It's a space still to fill, drawn as an outline with a camera in it. The comment says the point is that when you open the app you see yesterday's photo and, next to it, room for one today.

That's the distinction I'd been feeling for since September, written down. A blank in the past is a fact, and the app shouldn't make it louder than any other fact. A blank in the present is a place to put something.

## Three boxes on the first day

In December two more came back, and both were boxes in the plainest sense.

On December 3 I added a first-launch screen. It shows a card for today with three boxes on it, breakfast, lunch and dinner, and asks you to tap each and take a picture. Each picture gets the same date and time stamp a real entry would. The point is to show how a day fills up, so the boxes are empty on purpose. These practice photos aren't saved. On the last page you can photograph the meal you're actually about to eat, or leave it for later.

That's the grid's original promise, three boxes that fill into a day, shown once, as something you do and not something you owe.

## The box someone asked for

The last return wasn't my idea. On December 14 I worked on a request from feedback. The person wanted an easier way to add photos for days they'd missed: tap a date in the calendar, tap breakfast, lunch or dinner, and add the photo straight away.

Until then, a free user could only open past days in the calendar if they'd eaten something that day. An empty day in an earlier month couldn't be opened at all. So the past wasn't only quiet. It was shut.

Now opening a day shows "Add a photo" at the top, with a row for each of breakfast, lunch and dinner that has no photo yet. For today, only meals whose time has already passed appear. For a past day, the sheet opens on your photo album first, since you're not going to photograph a meal from Tuesday.

That's a list of missing meals, and in July I'd have taken it out. The difference is who asked for it and where it lives. It shows up when you open a day to fill it in. It doesn't wait for you on the home screen.

## The rules I ended up with

Looking back over the five, I can write down what decided which empty spaces stayed.

![Dates when empty spaces were removed and when they came back]({img}/dates.png "From the commits, July to December.")

- A space about now can be shown. A space about the past isn't kept on the main screen.
- Past days that are empty are grey, the same as any other background. Never red, never counted against you.
- Counting what you didn't do belongs behind a button you choose to press.
- Showing what's missing is fine when you've come to fill it in.

On December 5 I wrote a version of this in a commit about daily reminders for diet rules: looking after, not watching over, and no scores, no warnings for falling short, no follow-up checks. That's the same idea in another part of the app.

It isn't all tidy. The stats still show a current streak, even if one meal is now enough to keep it. The old grid is still there behind a setting. And I can't tell you from the record what research the July note was resting on, only what it concluded.

The empty Thursday box from the start of this post doesn't exist any more. If you open [Sekki]({app}) on a Friday, Thursday is a grey square in a strip, and you have to tap into it to find out what was missing.
