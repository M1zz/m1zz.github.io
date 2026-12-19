---
title: The camera only has to look once
description: My app counts the minutes you spend in daylight. First it filmed the whole walk. Then one glance decided what the whole walk was worth.
date: 2027-01-03
app: Photosynthesis
page: SunlightTracker
store: 6758931631
tag: photosynthesis
image: https://m1zz.github.io/SunlightTracker/img/en/og.jpg
---
When you step out of your front door at noon, you know you're outside before the door has closed. You don't check again at the corner, and again at the crossing. You know, and from then on only the time changes.

My app checked thirty times a second.

I make [Photosynthesis]({app}), which counts the minutes you spend in daylight and shows them as a small sun with twelve rays. The more of your daily goal you've spent outside, the more rays light up. Until this December it was called Sunny Sunflower, and there was a flower in it, which comes up below. This is about how it decides that you're outside, and how long it took me to see which part of that job belonged to the sensor and which part belonged to a clock.

## Borrowing the camera

Your iPhone already measures the light around it. That's how the screen knows when to dim. Apps aren't given that number, so mine had to find another way in.

The way in is the camera. To take a properly lit picture, a camera works out how long to let light in and how strongly to boost it. In bright light both numbers are small. Read them, do a little arithmetic, and you get a rough brightness in lux, the usual unit for how much light falls on something. The app never keeps a picture. It runs the camera at its lowest quality and only reads the settings.

Anything over 300 lux counts as outdoors. It's an estimate, and the app says so in its settings.

The first version, from the evening of February 8, used that estimate in the obvious way. The camera stayed on for the whole walk. Bright meant the minutes were running, dark meant they stopped.

## Seven minutes out of twenty

A camera that's always on costs battery, and that was the reason I wrote down for changing it. When I went back to the old rules for this article, I found they had a second problem.

That version decided you'd gone indoors after six dark readings in a row. It took a reading from every frame, about thirty a second, and averaged the last ten. So half a second of darkness was enough to end your walk. A thumb over the lens would do it, or a sleeve.

The next bright frames started a new walk. Then each piece was rounded down to whole minutes, and pieces under a minute were thrown away.

![The same walk under the first rule and the second]({img}/walk.gif "A made-up walk with sixteen short cover-ups, run through the rules of both versions. Twenty minutes outside, seven of them counted.")

I made up a twenty-minute walk where the lens gets covered sixteen times, for two to six seconds each, and ran it through a copy of those rules. The app recorded seven minutes.

The sensor was doing more work than it needed to, and all that work was making the answer worse. Each extra reading was another chance to be wrong about something that hadn't changed.

## Look, then count

The first version lasted about an hour and a half, going by the commits. The second one went in at half past midnight.

In it, the camera has one question to answer: are you outside? Once it has seen enough bright readings in a row, the app writes down the time and turns the camera off. When you press stop, it takes one time away from the other. Nothing has to run in between for a subtraction to work.

That meant giving something up. With the camera off, the app can't see you go back in, so you have to tell it. In exchange, nothing that happens to the lens in the meantime can end your walk. A hand in the wrong place doesn't send you indoors.

Two minutes after that commit I made another one, switching from the back camera to the front. The back one gives a better measurement. But if the app only needs one look, it should be able to take it while you're holding the phone normally and looking at the screen. Good enough and in the right place beats precise and pointing at the floor.

So by one in the morning the minutes were right. And that same afternoon I built something on top of them that was wrong until November.

## One glance, the whole score

On top of the minutes I put a battery. Sunlight charged it, and you handed the charge to a sunflower to keep it from wilting.

Bright light charged it faster than shade. The formula was minutes, times average brightness, divided by 3,000.

It reads sensibly, until you ask where the average comes from. I had turned the camera off the night before. There was no average. There were the few readings from the moment you stepped out, and the whole walk was scored on those.

Say you start the app under a tree, where it reads 500 lux, and then walk for half an hour in the open. Your battery gets 5%. Start it ten steps later, in full sun, and the same half hour fills it completely.

In July I made that better without seeing what was wrong. After the first look, the camera now stayed on for 90 seconds, and then came back every two minutes for 20 seconds, as long as the app was on the screen.

![How long the camera is on during half an hour outside]({img}/camera.png "Worked out from the timers in each version. Once the phone is locked or you switch apps, the camera can't run at all.")

That's about a fifth of the time, and it gave the score more than one glance to go on. But I'd had to add a rule that dark readings didn't count, because a phone in a pocket is dark. So the score was still made from whatever the camera happened to see whenever it happened to see something.

## A second witness

Then I added a device that doesn't report brightness at all, and the formula had nothing to hold on to.

An Apple Watch keeps its own record of time in daylight, and with your permission an app can read it from the Health app. On November 4 I added that as a switch in settings, off until you turn it on. With it, minutes outside arrive without my camera, and without the app being open.

Two witnesses bring a new kind of mistake, though. If you walk for 18 minutes with the phone counting and the watch on your wrist, both of them saw it. So the app asks for the watch's record in five-minute pieces, and removes whatever overlaps with a stretch the phone already counted.

![A lunch break counted by the phone and the watch, with the overlap removed]({img}/overlap.png "An invented lunch break put through the app's own rule. The number in each box is minutes of daylight in that five-minute piece.")

That part worked out neatly. The battery didn't. The formula wanted a brightness and the watch had none to give, so I typed one in: 5,000 lux, which I called the brightness of a clear day.

At that point the same half hour had several prices. From the camera, it depended on the glance. From the watch, it was always 50%, because of a number I'd picked. And if you'd left your phone at home and typed the time in afterwards, your minutes went up and the battery didn't move at all.

![What thirty minutes outside was worth, before and after]({img}/worth.png "The old formula and today's, run on the same thirty minutes. The brightness figures are examples. The formula and the watch's fixed 5,000 are from the code.")

Nobody standing outside for half an hour would call those three different things.

## Take the brightness out

On November 15 I removed brightness from the score. The battery fills with time, and time only. Reach your daily goal and it's at 100%, whether the minutes came from the camera, the watch or your own memory.

I left a comment above the new line of code, which says that brightness is only for telling whether you're outside, and how bright it was doesn't matter. It had taken nine months to write that down. The camera's job had been one yes-or-no question since the night of February 9, and I'd kept asking it for a number because the number was there.

With a single way to fill the battery, a lot around it had no reason to exist. Charge used to be collected first and handed to the sunflower in a second step. That went, and so did the sunflower, the tips that floated around it and the hint telling you to tap twice. What you'd saved up was moved across once, so nobody lost any. The next day I took the brightness gauge off the main screen too.

The short looks every two minutes are still there. They fill in the brightness you see in the statistics, and they have no say in your minutes.

![Today's screen, the statistics, and the watch]({img}/app.png "The app with sample data. The screens are from early December, a few days after the redesign.")

## What's on the screen now

On December 1 the main screen became one sky with a sun in it, a number, and a button. The number is how long you've been outside today. Next to it there's a large plus.

The plus used to be a small link near the bottom. It adds time the app didn't see: the walk where you forgot your phone, the hour in the garden. It had been a fallback for when the camera wasn't used, off to the side of the real thing. But once every minute counts the same, it isn't second best. Someone who says they were outside for half an hour is at least as good a witness as a camera that looked up for a second.

Once the battery is full it runs down by 2.5% an hour, so a full one lasts 40 hours. How bright the day was doesn't come into it anywhere. A grey Tuesday fills the battery as well as a blue one, as long as you were out in it.

Counting, the goal, the minutes from your watch and your history are free in [Photosynthesis]({app}). Widgets, the live view on the lock screen and monthly statistics are in the paid version. The camera asks for permission once, looks at the light, and leaves the rest to the clock.
