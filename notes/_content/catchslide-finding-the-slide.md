---
title: A slide is just a rectangle. Finding it was the hard part.
description: How a camera app for lecture slides went from straightening crooked photos to a harder question: which of these rectangles is the slide?
date: 2026-12-18
app: CatchSlide
page: SlideSnap
store: 6790835318
tag: catchslide
image: https://m1zz.github.io/SlideSnap/img/en/og.jpg
---
You're in a side seat. The slide changes, you lift your phone, and you get a photo of a trapezoid: the slide, part of the wall, and the back of someone's head. Weeks later you need it, and it's somewhere between a selfie and a receipt.

I make [CatchSlide]({app}), a camera that does one thing about this. It finds the slide, flattens it, and files it with the rest of the talk.

![CatchSlide turning a slide photographed at an angle into a flat one]({img}/straighten.gif "The whole idea in four seconds: the original photo, then the straightened slide.")

That's the part that fits in an App Store screenshot. This is about the rest: what I thought the problem was, where that turned out to be wrong, and what changed in the app each time I found out.

## Five months, mostly the last two

The first commit is from July 14. Here is every week since.

![Commits per week, from July to December]({img}/weeks.png "244 commits. Most of what follows happened on the right-hand side.")

The quiet weeks on the left are a finished-looking app. It found four corners, straightened the picture and grouped photos by talk. By late July you could search the words on your slides. It had a home screen widget.

The busy weeks on the right are what happened after I started looking harder at where it failed.

## The problem I started with

The first version treated this as a geometry problem. Find four corners, map them to a rectangle, crop the room away.

Flattening a slide once you know its corners is the easy half. The hard half is that a lecture room is full of rectangles. There's the screen. There's a window open on the screen. There's the cabinet the TV sits in, and the shelf under it. Each one is a perfectly good rectangle, and only one of them is the slide.

The rest of the room doesn't cooperate either. Someone's head covers the bottom edge. You're too close, so a corner falls outside the frame. The slide is dark and so is the TV around it, and the edge you need is a black line on black.

So the question changed. It wasn't "how do I straighten this?" anymore. It was "which rectangle is the one you came here for?"

## Building rooms to fail in

You can't fix this by pointing your phone at your own desk and seeing if it feels better. I needed rooms where I already knew the right answer.

So I had the computer draw some. Twelve lecture rooms, each with one thing that tends to go wrong: heads in the way, a corner off screen, a washed-out projector, a TV in a cabinet, a dark room full of noise. Because the rooms are drawn, the exact position of every corner is known. Each frame gets fresh camera noise and a little hand shake, and I count how often the app's outline lands on the real slide.

On December 16 I used them to test a detector that worked harder. The old one trusted the first decent rectangle. The new one fits a straight line to each edge, so it can work out a corner even when that corner is hidden behind a head or outside the picture. When the first guess looks weak, it gathers more candidates and compares them.

The score went up.

## Better on average, worse in your hand

Then I ran two real photos through it: a TV inside a cabinet, and a monitor seen from an angle. I replayed each one as thirty noisy, shaky frames, the way a camera would see it.

In both, the app found the slide. In both, it never took the picture.

Auto capture waits for the outline to hold still before it shoots. The outline wasn't holding still. The detector would find the right rectangle, then a slightly different one, then the first one again. Here's the same thing happening in one of my drawn rooms, where the bottom left corner is out of frame:

![Three versions of the detector running on the same shaky frames]({img}/lock.gif "Real output from three versions of the code on the same 30 frames. Green is right, orange is wrong.")

The old version on the left is calm and wrong every time. The one in the middle is my improvement. It's right about two times in three, and it keeps changing its mind. From the outside, that's a green outline that flickers and a shutter that never fires.

While writing this I went back and ran all three versions again, one square per frame:

![Frame by frame results for three test rooms and three versions]({img}/strip.png "Three of the twelve rooms. Across all twelve, right frames went from 313 to 340 to 358 out of 360.")

Look at the bottom group. The dark slide in a black frame was fine before I touched anything. My improvement broke it, and the average hid that, because two other rooms got so much better. A detector with more candidates also has more to waver between.

## The fix was to be stubborn

No single decision was the trouble. The trouble was making a fresh one on every frame.

A person in a lecture doesn't do this. Once you've seen where the screen is, you don't look for it again every time someone coughs.

So now the app holds on. If the outline from the previous frame still has at least 85% of the evidence behind it, it stays. It only moves when something is clearly better, not slightly better. That's the version on the right, and the two real photos that started all this now lock by the fifth frame and stay locked.

## Holding on to the wrong thing

Being stubborn has an obvious problem. The monitor photo now locked quickly and firmly onto one bright window near the top of the screen.

So the next day's changes ask something different. Instead of "does this look like a slide?", the app asks "could a real slide look like this from where I'm standing?"

![Four outlines, two that a real slide could produce and two it could not]({img}/shapes.png "Sit to the side or down in front and you get one of the first two. No seat in the room gives you the third.")

A flat rectangle seen through a known lens can only turn into certain shapes. The phone knows its own lens. So the app takes the four corners, works backwards, and checks whether a real rectangle with sensible proportions could have made them. If one corner has been dragged off by a lamp, the math doesn't close, and that outline is out, however crisp it is.

That helped with the monitor too. An outline around one window is wider and flatter than any screen. When the app sees a shape like that, it slides the faint edge outwards until the proportions make sense, and the photo now comes out as the whole display.

The same math fixed a much older mistake. Slides shot from below came out squashed. I had been measuring the sides of the trapezoid, when I should have been working out the shape it came from. Now a 16:9 slide comes back as 16:9, even from the front row.

## The part that wasn't about cameras

All of that is about people who are pointing the app at a slide. Two weeks earlier, at the start of December, I had looked at how many people ever do.

![Of 100 devices, 34 opened the app again and about 8 had a slide]({img}/first-day.gif "From my own usage records up to December 1, scaled to 100 devices.")

About two thirds of devices opened the app once and never again. Of the ones that did come back, roughly one in five had a slide saved. I had been working on the corner cases of a step that most people never reached.

A better detector does nothing for someone with no slide in front of them. And that's most people on the day they install it. You hear about the app, you download it on the sofa, it opens a camera, and there is nothing to photograph.

## Four first screens in one day

I had already been working on this from the other end. On November 25 I built the app's first-run screen, then replaced it three times before the end of the day.

![The four versions of the first-run screen]({img}/tries.png "The fourth one is the one that shipped.")

The first was a drawing you tapped through. It explained the app and proved nothing. The second used the real camera, which was honest and useless on a sofa. The third added a photo album and a sample slide as ways out, so the first thing you met was a choice.

The fourth puts everyone in the same lecture room. The view sways as if you're holding the phone. The outline hunts, tightens and locks, and you catch the slide. What you see is the app's own detection and straightening running on that scene, not an animation of it. You don't need a lecture, and you don't need to choose.

Then the usage numbers showed me what came after it was just as empty. So in December the slide you catch in that room stays in the app as an example, and the last step offers two doors: shoot one now, or bring in lecture photos you already have. If your camera roll is already full of crooked slides, you shouldn't have to wait for the next lecture to get something out of this.

## Something I took out and put back

Not every wrong turn was about detection. CatchSlide could record audio while you shot, so you could tap a slide later and hear what was being said at that moment.

![The recording feature was added, removed, and brought back smaller]({img}/record.png)

The recording carried on in the background, and App Review objected to that. On November 9 I took recording out completely.

Then someone wrote to ask how to record a lecture with the app. They had looked for it and couldn't find it. Eight days after removing it, I put it back in a smaller form. It records while the app is on screen. If you leave, it closes that file, and it starts a new one when you return.

The rule was never a no to the feature. It was a no to one part of it.

## Finding it again

There's one thing that hasn't changed since the first month, and it's the reason to bother with any of this. You don't need a slide when you photograph it. You need it three weeks later, when you remember one phrase and nothing else.

![Searching for the words "user interview" across every saved slide]({img}/search.gif "Every slide's text is read on the phone, so one remembered phrase is enough.")

Straight edges are nice to look at. They also make the words readable, and that's what makes search work. Getting the rectangle right was never really about the rectangle.

## What I still don't know

- **Whether the new first day works.** The change is out. I don't have enough to say it moved anything yet.
- **What happens to slides after the lecture.** I can count how many are saved. I can't tell you how many were worth saving.
- **How it does in rooms I haven't seen.** Two real photos changed the app more than twelve drawn rooms did. I expect the next two to do it again.

That last one is where you can help. If you have a slide photo the app gets wrong, it's the most useful thing you could send me.

[CatchSlide is free to download]({app}), and the first 10 presentations cost nothing. Try it from the worst seat in the room.
