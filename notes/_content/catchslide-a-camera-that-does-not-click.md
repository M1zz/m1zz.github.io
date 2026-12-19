---
title: A camera that doesn't click
description: A shutter sound in a quiet lecture is rude, and in some countries the phone won't let you turn it off. Making my slide camera silent everywhere worked in September. It took until December to see what it had cost.
date: 2027-02-16
app: CatchSlide
page: SlideSnap
store: 6790835318
tag: catchslide
image: https://m1zz.github.io/SlideSnap/img/en/og.jpg
---
A slide camera gets used in the worst possible room for a camera noise. Someone is talking, everyone else is quiet, and you're taking a picture every couple of minutes. In a lot of the world that's fine, because the phone is on silent. In Korea and Japan, phones play the shutter sound even on silent, and an app can't simply switch it off.

I make [CatchSlide]({app}), a camera for lecture slides that finds the slide in the picture, flattens it and files it with the rest of the talk. This is how it stopped clicking, what that cost, and how long it took me to notice the cost.

![Four dates in the life of the quiet camera]({img}/dates.png "Each line is one change in the code, on the day it was made.")

## Silent by taking a different picture

On September 28 the app stopped taking photos.

That's what the change amounted to. An iPhone camera can hand an app two kinds of picture. One is a photo, which is what the shutter button in the Camera app makes, with all the processing that goes into a photo, and, in some countries, the sound. The other is the live video that fills the screen while you aim. That stream has no sound because it's video, and every frame of it is a picture.

So version 1.0.5 dropped the photo output entirely. When you pressed the shutter, the app waited for the next frame of the live video and kept that. To make the frames as good as they could be, it switched the camera to the largest 4:3 video format that could still run at 30 frames a second. The release note said slides could now be captured silently, without disturbing anyone. It worked the same in every country, because there was no shutter to be heard anywhere.

The same day's to-do list has one more line, not ticked: check the quality of silent shots on a real phone, meaning resolution and sharpness. I'm telling you about that line now because it matters later.

## What the big frames did to the screen

Choosing the largest video format had a side effect I didn't see for two months. Every frame the camera delivered was now a 12-megapixel picture, thirty times a second, and the app was turning each one upright before doing anything else with it.

On November 26 the commit title is "reduce stutter on the capture screen". The note inside explains it. The frames were turned whole, all thirty a second, and the preview stuttered and the phone got hot. The slide detector didn't even need them big. It works on a copy no more than 512 pixels on its long side.

![Pixels turned upright every second, before and after the fix]({img}/work.png "Thirty 12-megapixel frames against thirty small copies for the detector. The arithmetic is mine, the sizes are the app's.")

The fix was to stop turning the frames. They now arrive the way the sensor sees them. Only the small copy for the detector is turned, which costs almost nothing, and the frame you actually keep is turned once, on the graphics chip, at the moment you take it. The same commit found that on phones with wide-colour screens, the default buffer for redrawing a photo was 16 bits per channel, which is heavy for a 12-megapixel picture, so those went down to 8 bits. Slides don't need more.

None of that touched quality. The app was still silent everywhere, and still keeping a video frame.

## Two photos from a meeting room

On December 14 the to-do list gets a new heading: auto-capture never worked and the quality was low. The note beside it says it's my own complaint from using the app, with two photos of slides on a TV in a meeting room as evidence.

Much of that commit went into the first part, which was the app grabbing the wrong rectangle. I've written about that in another post. The second part was the quality, and the line from September that was never ticked.

A frame from live video is not a worse photo of the same thing. It's a different kind of picture. Video is made to look good moving, thirty times a second, and the camera treats it that way. The code now says it plainly in a comment above the quality check: silent shots are rougher than photos, so when you photograph a distant screen the letters come out a few pixels tall and fall apart.

There was also a door that hadn't existed when I built the September version. Since iOS 18, the photo output can be asked whether this phone, here, is allowed to take a photo without the sound. Where the answer is yes, an app can take a real photo silently. Where it's no, which the code's comment says is the case in Korea and Japan among others, the sound stays. The app doesn't keep a list of countries. It asks the phone, and the phone knows.

## Two paths

So from December 14 the shutter does one of two things.

![What happens when you press the shutter, since December 14]({img}/paths.png "Where the phone can mute the shutter, there's nothing to trade, so the app never asks.")

If the phone can mute the shutter, the app takes a real photo, silently, every time. It asks for the photo's best quality setting, and caps the size at 24 megapixels. Some iPhones can take 48, but the comment says a 48-megapixel slide is tens of megabytes, and that's more than a slide needs. Nobody on this path ever sees a question, because there's nothing to give up.

If the phone can't mute the shutter, or it's running iOS 17, where the question can't be asked, the app does what it did in September and keeps a silent video frame. But now it checks the result.

## What 22 pixels means

After a slide is captured and flattened, the app reads the text on it. That's for search, and it was already happening. The reading also gives the height of each line of text it found, so the app takes the middle value of those heights, measured in the pixels of the slide it saved. If that middle line is under 22 pixels tall, the slide counts as hard to read. If it couldn't read any text at all, it falls back on width, and a flattened slide narrower than 1,200 pixels counts as too small.

![One line of slide text drawn at four heights, each blown up to the same size]({img}/pixels.png "Text drawn by a script, not photographed. It shows only what the pixel count alone does.")

The reason for 22 written beside the number is short. Below about 20 pixels a line of body text loses its strokes, and in Korean, the small consonants tucked under each syllable go first. That's a judgment in a comment, not a measurement, and the to-do list says so too. One of the unticked lines from December 14 asks whether 22 pixels and 1,200 pixels are right in real lectures. I don't know yet.

## Asking at the right moment

When a silent shot comes out too small, a card slides up from the bottom of the camera screen.

![A drawing of the card that appears after a silent shot comes out too small]({img}/card.gif "A drawing, not a screen recording. The words are the app's.")

It says the text came out too small, that silent shots are lower quality, and that you can retake this one as a sharp photo, but the shutter will make a sound. Then three choices. Retake Sharply takes one real photo, with the sound, and puts it in place of the small one, in the same spot in the talk. Always Sharp does that and remembers it, so every shot after it is a real photo with the sound. Stay Silent closes the card, and it doesn't come back while the camera screen stays open. There's also a speaker button in the top bar, shown only on phones that can't mute, that switches between the two whenever you like.

What I like about this is what it doesn't do. It doesn't ask before every shot, and it doesn't ask in countries where the question doesn't exist. It asks only after it has evidence that the silent picture won't do, and only about the picture you just took. And if the phone is standing on a desk capturing a whole lecture by itself, it never asks, and it never makes a sound. Nobody is holding the phone to answer.

## Getting closer instead

Three days later, on December 17, came the other half of the answer. A slide that's tiny in the frame is going to be blurry whatever kind of picture you take, and a sharper picture is the wrong fix. Getting closer is the right one.

So now, if the slide the app is tracking covers less than a sixth of the screen, the outline doesn't turn green and the app doesn't capture it on its own. It shows "Slide is too small · Zoom in or move closer" instead. If you press the shutter yourself, it takes the picture anyway.

The same to-do list has a next step written under it: when the slide is small, crop the middle of the 48-megapixel sensor for a two-times zoom, which doesn't lose quality, or use the telephoto camera. That one isn't built.

## The line that wasn't ticked

The September version did what it said. It was silent in every country, and the release note was true. What it didn't do was the one check it wrote down for itself, a real phone and a real distance. That line is still in the file today, still unticked. The quality question came back in December anyway, through two photos from a meeting room.

The current to-do list still has two unticked lines of the same kind. One is a real phone in Korea, in front of a lecture-room TV, checking that the card swaps the picture in the right place and that the sound plays only then. The other is whether 22 pixels was the right number.

If you're somewhere the shutter can be muted, [CatchSlide]({app}) now takes real photos without a sound, and you'll never see the card. If you're somewhere it can't, you'll see the card only when it has something to show you.
