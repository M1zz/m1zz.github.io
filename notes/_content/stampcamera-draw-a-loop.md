---
title: One day on the pick screen
description: After I took the punch frame off my sticker camera, it needed a screen that asks what you want to keep. I changed that screen twelve times in 23 hours.
date: 2027-03-15
app: Punching
page: StampCamera
store: 6779659029
tag: stampcamera
image: https://m1zz.github.io/StampCamera/img/en/og.jpg
---
Put your finger on a photo and drag it round in a circle. Where does the circle end? Not where it started. Your finger lands a little short, or a little past, or a few millimetres to the side. A phone that waits for the two ends to meet exactly will wait forever.

My app had to decide how close was close enough. That decision is one of twelve I made about the same screen between ten in the evening on November 20 and nine the next night.

I make [Punching]({app}), a camera that cuts stickers out of what it sees. Until November 20 you aimed through a small window in the middle of the screen, and whatever was inside it became the sticker. That evening I took the window away. You shoot the whole scene, and afterwards the app shows you what it found and asks which ones you want. This is about that asking screen, and the day it took to settle.

## Twelve versions in 23 hours

Here's every change to the pick screen in those 23 hours, from the commits.

![Twelve changes to the pick screen between the evening of November 20 and the evening of November 21]({img}/day.png "The coloured dots are the two things that turned around: what lights up, and how you draw.")

Most of them added something small. A green tick on what you've chosen. A bin to drag suggestions into. A way to pick which sticker book they go into, right next to the Add button. Two things didn't add up like that. They went one way and then back, and those are what this is about.

## What lights up

When the screen opens, the photo is dimmed, and some parts of it are bright. The question is which parts.

At 23:54 on the first night, only the thing you'd picked was bright. The chosen sticker also appeared large in the middle of the screen, as its real cut-out shape, so you could see exactly what you were about to get.

Two hours later, at 01:56, both were gone. The commit says the big picture in the middle was covering the photo. With it out of the way, every object the app had found was now bright, and the one you'd chosen had a glowing edge.

At 20:35 that evening it went back. Everything you haven't ticked is dark again. Only the chosen ones are bright.

![The same scene lit three ways: only the chosen object, everything found, and the chosen object bright with outlines on the rest]({img}/light.png "A drawing of the three rules. In the app the dim is a 60% black layer over the photo.")

The commits record what changed and not why. But the order of the commits shows something. Between the second and third versions, at 15:44, I'd added a thin white outline around everything the app had recognised. The commit says it was there to show how far each tappable thing reached. Once the outlines were doing that job, brightness didn't need to. It could go back to meaning one thing: you picked this.

Before the outlines, a dark photo told you nothing about what you could tap, so everything had to be bright. After the outlines, a bright photo told you nothing about what you'd chosen. The third version gives each of those jobs its own mark.

## The button I added and took away

The app doesn't always find what you want. Maybe it found the dog and you want the dog's ball. So at 22:42 on the first night there was a button called Draw. You pressed it, drew around something with your finger, and that shape became a sticker.

The cut followed your finger exactly. If you drew a loose circle round a cup, you got a round sticker with a cup in it and a ring of table around the cup.

Two hours later, at 00:43, I changed what happens to a drawn shape. The app now looks inside your loop for an object, using the same map of objects it used to light things up. What it keeps depends on how much of the object you got.

![Four loops on the test map and what each one keeps]({img}/inside.png "These are the four cases from the app's tests, run through the same rules. Orange is the loop, dark green is the sticker.")

If most of an object is inside your loop, more than 60% of it, you get the whole object, even the bit your finger missed. If you drew round a lot of background, the background is dropped. If you only went round part of something, you get that part, cut along the object's own edge where it has one and along your line where it doesn't. And if there's nothing inside at all, it goes back to the old way and cuts the shape you drew.

That made drawing forgiving enough to stop being a mode. Thirty-five minutes later, at 01:18, the Draw button was gone.

## When a line is a loop

Without a button, the app has to work out what your finger means. On a photo you might tap, you might swipe, or you might draw round something. These all start as a finger touching the glass.

The rule I settled on is short. A quick touch picks the object under your finger. A line only counts as a loop if it's at least 36 points across and 36 points tall, and its end comes back near its start. "Near" means within 44 points, or within about a third of the loop's shorter side if that's more. Anything else is thrown away.

While you're drawing, the line shows you which side of that rule you're on.

![A finger drawing a circle that turns from dashed white to solid yellow when it closes, then a straight swipe and a half circle being thrown away]({img}/loop.gif "The rule from the app, run on drawn strokes. The line turns solid when the ends are close enough.")

It's dashed and white until the end comes close to where you started. Then it turns solid yellow, which means that if you lift your finger now, this is a shape. On the circle the tests use, 160 points across, that happens with about the last ninth of it still to go. The tests check four cases: a full circle counts, 330 degrees counts, 200 degrees doesn't, and a straight line doesn't. A fifth test says a very small circle isn't a loop at all, because someone who draws that small was trying to tap.

## Showing it once

A rule like that has a problem. Nobody knows it's there. The screen used to have a button with a word on it. Now it had nothing.

At 15:44 the hint at the top was rewritten to say it plainly: tap something that's lit up, or circle anything with your finger. And if you've never drawn a loop that worked, a small hand appears in the emptiest part of your photo for a few seconds and draws a dotted circle there. The app looks at eight possible spots and picks the one with the fewest found objects under it, so the hand isn't drawing over the thing you came to photograph.

The first time you close a loop yourself, it stops. It doesn't come back.

## The card that covered everything

One more thing went that day, and it was older than the pick screen. Since June, a card had come up over everything to show you the sticker you'd just made.

At 15:17 that went too. Now when you press Add, each sticker you ticked pops up and flies into the book, one after another, and nothing covers the screen.

![The pick screen in the app today, with two stickers chosen]({img}/pick.png "From the app's store screenshots. The photo is a sample.")

## What I haven't checked

The tests went from 100 to 118 to 130 over those two days, and they cover the rules in this post. They don't cover a person in a hurry.

My to-do list still has open lines from that night. Does drawing pick the right thing when you draw carelessly? Is the brush the right thickness when you rub out an edge? Those are questions for a finger on a real phone, and I haven't ticked them yet. The rules above are what the app does. How it feels is still on the list.

If you'd like to see the little hand draw its circle, open [Punching]({app}), take a photo with a few things in it, and wait a moment before you touch the screen. It will keep showing up until you draw a loop of your own.
