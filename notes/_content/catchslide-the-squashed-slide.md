---
title: The trapezoid remembers where you sat
description: A slide photographed from the front row is a trapezoid. Turning it back into a rectangle is easy. Getting the right rectangle took my app five months and a number from the lens.
date: 2027-04-04
app: CatchSlide
page: SlideSnap
store: 6790835318
tag: catchslide
image: https://m1zz.github.io/SlideSnap/img/en/og.jpg
---
Sit in the front row and photograph the screen above you. The bottom of the slide is closer to you than the top, so in the photo the top is narrower. You get a trapezoid.

Now pull its four corners out into a rectangle. How tall should that rectangle be? The photo doesn't say. A short slide seen straight on and a tall slide tilted away from you can make exactly the same trapezoid. Until December 17, my app guessed, and from the front row it guessed wrong.

I make [CatchSlide]({app}), a camera for lecture slides. It finds the slide in the picture, flattens it, and files it with the rest of the talk. I've written before about the finding part. This one is about what happens after the corners are known, and about a green line that drew one shape while the app cut another.

## Measuring the sides

For the first five months, flattening worked like this. Take the four corners. Measure the top and bottom edges and average them, which gives you a width. Measure the left and right edges and average them, which gives a height. Stretch the trapezoid into a rectangle with that width and that height.

Straight on, it's perfect. A 16:9 slide comes out 16:9. The trouble is that the far edge of a tilted slide doesn't only get narrower. The whole slide gets shorter in the photo, because it's leaning away. Averaging the sides fixes the width and keeps the squashed height.

![A 16:9 slide photographed from 40 degrees below, flattened by the old rule and the new one]({img}/squashed.png "The same four corners, two rules. The old one makes the slide 2.25 times as wide as it is tall. A real 16:9 slide is 1.78.")

At 40 degrees, the angle the app's tests use for a steep shot, the old rule turns a 16:9 slide into one that's 2.25 times as wide as it's tall. Everything on it is flattened by about a fifth. Circles become ovals, and the text gets wide and short.

![How far the old and new rules move away from 16:9 as the camera angle grows]({img}/angles.png "The old rule is only right at zero. The new rule is right at every angle the tests try.")

The old rule is only right when you're square in front of the screen. At ten degrees it's off by a little over 1%, which nobody would notice. At 25 degrees it's 9%. The front row of a lecture hall isn't ten degrees.

## What the lens knows

The missing piece is how far away things are, and a single photo has lost that. But it hasn't lost all of it.

When a camera looks at a flat rectangle, the way the four corners pull together depends on two things. One is how the rectangle is tilted. The other is the lens, specifically how wide it sees. A wide lens bends a tilted rectangle into a stronger trapezoid than a narrow one does. If you know the lens, you can run the picture backwards. You work out how much deeper each corner is than the others, put the slide back in front of the camera in three dimensions, and measure it there.

That's an old technique from people who scanned whiteboards with cameras, and the code cites their paper. What the app needed was the lens. An iPhone camera reports how wide it sees, and from that the app works out a focal length, measured against the long side of the photo. For the main camera it's about 0.75. Zoom changes it, because zooming in two times is the same as a lens that sees half as wide. So the app multiplies by the zoom you were using when you pressed the shutter.

Then it writes that number down with the slide. If you later drag a corner to fix it, the slide is flattened again with the same lens it was shot with, not a guess.

## Why the number matters

I checked what happens when the lens is wrong, using the corners the app's tests produce.

![Four cases: zoom ignored, zoom included, a focal length guessed short, and the same guess after snapping]({img}/lens.png "Grey is the true shape. The outline is what the rule made of it.")

Shoot a 4:3 slide at two times zoom and tell the maths it was the normal lens, and the result is 11% too wide. That's why the zoom goes into the number.

Small mistakes are different. The corners the app detects wobble a little from frame to frame, and a focal length a few per cent off moves the answer by a few per cent. So there's one more step. Slides are nearly always one of three shapes: 16:9, 16:10 or 4:3. If the answer lands within 3% of one of them, in either orientation, the app uses that shape exactly. A 1x lens guessed 9% short gives 1.82 for a 16:9 slide, which is 2.3% off, and that snaps back to 1.78. Anything further away than 3% is left as measured, because not every screen is one of the three.

There was one more choice in how to apply the fix. When the measured shape and the flattened image disagree, the app always stretches the short side. It never shrinks the long one. Shrinking would throw away pixels, and the pixels on a slide are mostly letters you'll want to read and search later.

## The same sum, run backwards

Once the app could put four corners back into three dimensions, it could also ask whether they made sense there. A real rectangle seen from any seat still has square corners when you rebuild it. An outline with one corner dragged off towards something bright doesn't. Eleven minutes after the flattening fix, that test was keeping shapes no slide could make out of the list of candidates.

I wrote about that side in the other post, so I'll leave it there. It's the same few lines of maths doing both jobs.

## The line that drew the wrong shape

Two hours earlier, late on December 16, I had changed what you see when the shutter fires. There used to be a white flash. Now a green line runs once around the area that was captured, starting from the top left, and when the line closes the flattened slide lifts out of that spot and flies into the thumbnail. The commit says the flash had made it unclear what had actually been taken.

Forty minutes later I found that the green line was answering a different question. It was drawn around the outline the live camera had been tracking, which is quick and rough. When the photo was saved, the app searched the full photo again and cut there. Most of the time the two agreed closely. When they didn't, the result was a neat, straight slide, and at the moment of capture the line had been drawn around a trapezoid that wasn't quite it.

It was worse with the phone on its side.

![The phone held sideways: the same corner numbers used on the photo as they are, and after turning them by 90 degrees]({img}/sideways.gif "A drawing of the mistake. The screen stays upright, so the photo is turned a quarter compared with what you see.")

The app's screen stays upright when you turn the phone, so the preview shows the scene turned by a quarter. The photo isn't. The app was taking corner positions measured on the screen and using them on the photo unchanged, as if the two were the same way up. The commit notes that cropping to a slide position you had pinned by hand had the same problem.

The fix was to change the order. When you press the shutter now, the live outline is put away and the app first decides where in the photo it will cut. The camera reports how many degrees the photo is turned compared with the preview, and every corner from the screen is turned by that much before it's used. Then the green line is drawn around that, the flattened slide flies out of that, and that same shape is what's saved. There's one outline from the moment you press, and the line shows you that one.

## What was already in the record

Looking back through the history, this wasn't the first sign. On October 27 there's a short commit with the same idea in it. The outline on the screen moves smoothly on purpose, so that it doesn't jitter, which means it trails a little behind the slide. When the app couldn't find the slide again in the saved photo and had to fall back on the live corners, the commit made it use the last detected corners, not the smoothed ones drawn on screen.

So the app had already learned once that what's drawn for your eyes and what's cut for the file are different things. In December I had joined them back together with a nice green line, and had to separate them again.

That's the part of the trapezoid problem I didn't expect. Flattening needed one extra number, from the lens. Showing you what was flattened needed every part of the app to agree on which four corners it was talking about.

[CatchSlide is free to download]({app}), and the first 10 presentations cost nothing. If a slide you shot before December 17 looks a little flat, open it and nudge a corner. It will be flattened again with the new sum, using the main camera's lens as its best guess, since older slides didn't have the number written down.
