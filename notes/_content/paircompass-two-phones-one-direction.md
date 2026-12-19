---
title: Two phones, one direction
description: I rebuilt a people-finding app for couples living far apart. Then two people in the same neighbourhood opened up a hole in it.
date: 2027-01-18
app: PairCompass
page: PairCompass
store: 6808478977
tag: paircompass
image: https://m1zz.github.io/PairCompass/img/en/og.jpg
---
Suppose the person you miss is 1,150 kilometres away. An arrow on your phone can point at them and be right to within a fraction of a degree, even if it only knows where they are to the nearest half kilometre.

Now put the same person 120 metres away, with the same half-kilometre blur. The arrow can point behind you.

I make [PairCompass]({app}). Two people share a code, each phone shows an arrow toward the other person, and when both of you turn to face each other at the same moment, both phones respond. It started as a tool for people who were nearly in the same place. I rebuilt it for people who aren't, and for a week in December it couldn't handle anyone who was close.

![Someone walks toward me while the arrow drifts further and further from the truth]({img}/approach.gif "Someone walking toward me from 3 km, with their position rounded the way the app rounded it. The grey arrow is the truth. Drawn from the app's own maths.")

## An app for a department store

The first version is from July 28, and it was for meeting up. Two to four people share a code and find each other, down to the last few metres.

It was very serious about this. Far away it used GPS. Inside about 15 metres it switched to the short-range radio in newer iPhones, which measures distance in centimetres. It even read the air pressure to work out whether your friend was on another floor, because in a department store somebody can be two metres away on the map and impossible to reach.

It also had a rule, written into the first commit. If a direction couldn't be trusted, the app wouldn't draw a guess. It would say it didn't know. When you're using an arrow to find somebody, a wrong one sends you down the wrong corridor.

On December 1, at 23:48, I committed all of it, with a note saying this was the state before the redesign. Sixteen minutes later the next commit took the radio, the air pressure and the floors out.

## Turning toward, from far away

The new app had a different job. You aren't going to walk to this person. You just want to turn toward where they are.

The arrow follows the shortest path over the globe, so if both of you turn to your arrows, you really are facing each other along one line. Each phone decides for itself whether it's pointing the right way, within 10 degrees, and tells the other. When both say yes at once, that's the moment the whole app exists for.

![Three screens: finding the direction, the other person looking, and both at once]({img}/app.png "The December 2 version, with a sample partner.")

A direction doesn't need an address. So the phone rounds your position to a grid with steps of about 500 metres before it sends anything, and your exact spot never leaves it. At a few kilometres that moves the arrow by a few degrees. Across an ocean it moves it by nothing you could notice.

So giving up precision cost the app nothing, as long as the two people were far apart.

## Making it beat

In that version, facing each other gave you a lit dial and a soft tap once a second. On December 7 I tried to make it feel like more.

The tap became two, a strong one and a weaker one 0.2 seconds later, like a heart. The dial swelled with it and the background brightened and dimmed. If the other person was already looking your way, the last 60 degrees of your turn clicked under your fingers, each click a little harder than the one before.

I wanted both phones to beat together. The obvious way is for one to tell the other "now", but a message over the internet takes as long as it takes, and by the time "now" arrives it's later.

So they don't tell each other anything. Each phone waits for the next whole second on its own clock and beats then. The clocks already agree closely enough, so the hearts do too.

![Two phones start at different moments and fall on the same beat]({img}/heartbeat.png "A drawing of the rule in the code: wait for the whole second, beat, and beat again 0.2 seconds later.")

That repeating beat lasted two days. On December 9 I replaced it with a button. While you're facing each other, you press it and a light flies off toward the other person, and their phone knocks three times as it lands. The swelling dial is still there, but now it moves when one of you sends something, not because a second has passed.

## The people it left out

All of this hung on the arrow, and the arrow came with a condition.

I'd kept the old rule. With positions rounded to 500 metres, a direction means little up close, so under 1.5 kilometres the app didn't draw one. It said you were close by, and that the direction isn't accurate at this distance.

That was honest. It also switched off everything else. With no arrow there was no facing, so there was no beat, and the day wasn't counted among the days you'd faced each other. If you both lived in the same part of town, or one of you had finally come to visit, the app had nothing for you. July's version would have taken you to the right floor.

![Typical error of the arrow at six distances, for both kinds of rounding]({img}/error.png "I ran the app's rounding on random pairs of people. At 1.5 km the coarse grid is fine. At 100 m it's close to guessing.")

I fixed it on December 9, or thought I did. When somebody in your group is within 2 kilometres, both phones switch to a finer grid, with steps of about 25 metres, and ask GPS for a better reading. Further away nothing changes. If someone is already that near you, they know roughly where you are anyway.

The receiving phone needs to know which kind of position it got, and I didn't add a label for that. Every point on the coarse grid is also on the fine one, but few fine points are on the coarse one. So the phone looks at whether the number lands exactly on a 500-metre step.

The limit dropped from 1.5 kilometres to 40 metres plus whatever error GPS admits to.

## Three hours later

That fix went in at 16:26. At 19:29 the same day I added a new feature: you could belong to more than one group and switch between them.

The app shows one group at a time. The others still need to know where you are, so it sends them your position once a minute. I wrote that part to send the 500-metre version, always.

So if I was looking at one group, and a person from another group was around the corner and trying to find me, their phone got my coarse position. Their app did what it should with that and refused to draw an arrow. They could stand there as long as they liked. The thing in the way was which screen I had open.

I corrected that the next evening, at 19:58. The app now checks the other groups once a minute too, and sends the fine position to any of them with somebody near. The build with groups in it was packed up an hour after that, so this hole never shipped. The one I describe next did.

## Letting the arrow be wrong

Twenty-seven minutes after that, I took the old rule out.

Even with the fine grid there was still a circle of 40 metres and a bit where the app gave up. Inside a building, where GPS gets worse, the circle grows. That covers two people in the same house.

The rule had come from the July app, and there it made sense, because you were going to walk where the arrow sent you. This arrow only asks you to turn. The note I left in the code says that near each other, facing should be easy, not impossible.

Now the arrow is always there. When you're too close for it to be exact, the app says that roughly their way will do, and it accepts a much wider turn: 60 degrees to either side.

![How precisely you have to aim, at four distances, in December's first version and now]({img}/aim.png "The blue wedge is how far off you can be and still count as facing. At 3 km it's wider than at 300 m, because 3 km still uses the coarse grid.")

There's a price. Sixty degrees each way is a third of the circle, so at arm's length you can face each other by accident. The other choice was an app that goes quiet when the person you miss walks in.

![Distances at which each version drew an arrow]({img}/reach.png "Four versions. The July radio needed a newer iPhone on both sides. The December limit is drawn for GPS good to 10 m.")

Looking at the four versions side by side, the app ended up covering the same distances it started with. What changed is what the arrow promises. In July it meant "go this way". Now it means "they're over there, more or less", and that's all you need to turn around.

I haven't finished cleaning up, either. As I write this, the store page still says no direction is shown within a few dozen metres. That was true for about a day.

[PairCompass is on the App Store]({app}), and the arrow, facing each other and the signals are free. If nobody has your code yet, there's a pretend partner 1,150 kilometres away who looks in your direction for 22 seconds out of every 30.
