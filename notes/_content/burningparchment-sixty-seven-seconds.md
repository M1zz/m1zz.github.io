---
title: The fire was redrawing everything
description: I kept making the fire in my app richer, then tried to make it cheaper. The real cost was somewhere else: the fire's clock made the whole screen recalculate 30 times a second.
date: 2027-03-04
app: Burning Parchment
page: BurningParchment
store: 6758995390
tag: burningparchment
image: https://m1zz.github.io/BurningParchment/img/en/og.jpg
---
[Burning Parchment]({app}) shows your day as a sheet of parchment that burns from the moment you wake up to the moment you go to bed. A line of fire crosses the page, the burnt part falls into a small pile of ash, and a countdown underneath tells you how long you have left.

The fire is the whole idea, so for most of this year I treated it as the place to spend effort. This is the story of what that cost, how I first went after the wrong part of the cost, and the one line of the commit history I still can't fully explain: on November 27 I wrote that the app had been frozen for 67 seconds an hour.

## A richer fire, every month

The record of the fire getting heavier is easy to read, because every step had its own commit.

![When the fire got heavier and when it got lighter]({img}/timeline.png "Dates and descriptions from the commits.")

On February 10, the burning heart on the bedtime screen got 35 ember particles drawn on a canvas, eight flames instead of three, and a glow in three layers. In October the fire got colour themes. On October 15 it got four kinds: a candle, which is the default, a wildfire, a smoulder and sparks. Two of those run as small programs on the graphics chip, with noise for the flicker and a glow around the edge. On October 25 the candle became realistic. The commit lists a flame that rises, an edge that glows like coal, a scorched band along it, light thrown on the paper, and a faint smoke.

None of these commits came with a measurement.

## The first sign: settings stuttered

On November 2 the settings screen stuttered when I scrolled it. That is the first sign of the cost in the commits, and the fix went after the most visible waste.

Settings opens as a sheet over the main screen. The parchment underneath kept burning at full speed the whole time you were in there. The same was true behind the deadline screen, the fragments, the ash urns and the screen where you blow the fire out, and even when the app wasn't in front. In the new flame picker, a carousel of cards with a real fire burning on each, the cards that had scrolled off to the side were burning too.

![Settings over a burning parchment]({img}/behind.png "Two real screenshots, placed together for this picture. The numbers are the ones in the commit.")

The fix was to stop drawing what nobody could see. The covered parchment stops. Screens with nothing moving, like the one after you put the fire out, stop redrawing. In the carousel only the centre card burns, and cards off screen stop. The commit records that with settings open, in the simulator, the app went from about 65% CPU to between 12 and 18%.

The same afternoon I cleaned up two more things in the same spirit. The app had been saving values every second for the widget that the widget never read, and asking the widget to reload every minute. Both went. Nineteen places that each made their own date formatter started sharing one.

## Then I made the fire cheaper

Seven minutes later I added a setting called light flames.

![Half the drawings, the same speed]({img}/steps.png "The flame's clock moves 0.05 per frame in the code. The light fire draws every other frame and takes two steps.")

A light flame is drawn 15 times a second instead of 30. So that it doesn't burn slower, each drawing moves the fire's clock two steps instead of one. The fire still covers the same distance in a second, with half the pictures. The setting is free, and its description in the app says it draws the flame less often to save battery and reduce heat.

I also wrote a small monitor for it. While the parchment is visible and burning, it reads how much processor time the app has used, every ten seconds. If the average over a minute is above 60% of one core, or the phone reports that it's getting seriously hot, the app asks you once whether you'd like to switch to light flames. It never asks again. The commit says the main screen went from about 28% to 22% in the simulator with the light flame on.

Looking back, this is where I was pointed the wrong way. Everything I did that day assumed the cost was the fire. The covered parchment was a real waste, but the light flame was a way to have less fire. The threshold in the monitor still carries a comment saying it hasn't been tuned on a real device.

## A detour through the build

On November 8 I worked on speed of a different kind. Four functions were taking more than 200 milliseconds each just to type-check when the app was compiled, the slowest at 753. One file had grown to 3,143 lines. I split the functions and the files. That made building the app faster and left the running app as it was, though the same commit also stopped two things that happened during drawing: decoding the same saved value several times on one screen, and making a date formatter each time today's date was needed.

It was useful work. It just wasn't the problem.

## November 27

The fix that mattered touched two files. Its commit message ends with the words "frozen 67 seconds an hour", and the body lists three causes.

The first was the fire's clock. The main screen kept the flame's phase and its particles as part of its own state. The clock ticked 30 times a second, and each tick told the screen that its state had changed. So 30 times a second, the whole screen worked itself out again: the countdown text, the progress bar, the readings from the bedtime schedule, everything around the parchment, along with the fire.

![What recalculated on every frame, before and after]({img}/redraw.gif "Drawn over the real main screen. The orange frame is what was recalculated 30 times a second.")

The fix gave the clock its own small object and put a frame around only the drawings that read it: the flame, the embers, the ash and the burnt edge. Everything else on the screen stopped hearing about the clock. The fire itself didn't change at all. It is the same flame, at the same 30 frames, doing the same work. What changed was how much of the app believed it had to start over each time the flame moved.

The second cause was the bedtime schedule. Once a second it wrote the progress, the seconds remaining and a handful of other values, whether they had changed or not. The way these values were published, writing a value tells everything watching it to update, even when the new value is the same as the old one. So once a second, the whole app redrew. Now it writes a value only when it is different.

The third was the Live Activity, the countdown that can sit on the lock screen. If you had turned it off, or the system had refused it, the app tried to start it again every second. Now it tries once per bedtime.

## Where 67 seconds comes from

I want to be careful here. The number is in the commit message and nowhere else in the repository. The commit doesn't say how it was measured, on which phone, or over how many hours. I've kept it out of the claims I make about the fix and in the table only as what the commit said.

![Every number the commits recorded]({img}/numbers.png "Three measurements, two in the simulator. The freeze was not measured again after the fix.")

What I can say from the code is that each of the three causes ran all day, and that none of them was the fire being too detailed. On November 2 the main screen with the normal fire measured about 28% in the simulator. Some of that was the fire. How much was the screen recalculating around it, I can't say, because nothing was measured again after the 27th.

## What I'd tell myself in February

The light flame is still in the app, and the monitor still asks once. They aren't wrong. Some phones are older than others, and a fire that is drawn half as often is a reasonable thing to offer. But I built them because I believed the fire was expensive, and I believed it because the fire was the thing I had been adding to all year.

The fire was never the expensive part. The expensive part was that everything on the screen had to hear about it.

If tonight you'd like to watch your day burn down, [Burning Parchment is on the App Store]({app}). The candle is the default, and you can make it lighter in settings if your phone gets warm.
