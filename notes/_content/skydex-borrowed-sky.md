---
title: Moving a sunset onto a noon photo without painting the buildings
description: A filter that swaps one sky for another sounds like one line of maths. The obvious line turned the horizon into the most orange thing in the picture.
date: 2027-02-10
app: SkyDex
page: SkyDex
store: 6802295390
tag: skydex
image: https://m1zz.github.io/SkyDex/img/en/og.jpg
---
Take a photo of a blue noon sky and try to turn it into a sunset. The easy way is to lay orange over the whole thing, like holding a sheet of coloured plastic in front of the lens. The sky goes warm. So do the bricks, the trees, the road and the person standing in front of it, and the picture looks filtered rather than like an evening.

I make [SkyDex]({app}), an app where you collect the colours of the sky one photo at a time. On August 19 I added a way to borrow one of those collected skies for a different photo. Pick last Tuesday's sunset, and the sky in today's picture takes on that colour while everything under it stays as it was.

![The card for a saved sky, with a row of other collected skies under the photo]({img}/card.png "The row under the photo holds the other skies you've collected. Tap one and the sky in this photo moves onto it.")

All of it went in as one commit that afternoon. The commit message is mostly a list of things that looked right and weren't, and this is that list, in order.

## Which pixels are sky?

Before you can move the sky, you have to know where it is. There are models that cut a photo into sky and not-sky, and there's the cheap rule that the top of the picture is the sky. I used neither.

SkyDex already knows one thing about every photo: the colour of its sky. Working that out is what the app is for, and it's stored with each picture. So the question I ask each pixel is only how close its colour is to that one. Very close, and it moves all the way. Far away, and it stays put. In between, it moves part of the way. The app never needs to know where in the frame a pixel is, and the same photo always gives the same answer.

The price is written in the notes too. A blue coat under a blue sky will move with the sky. The app asks you to fill the square with sky when you shoot, which makes that a trade I could live with.

## Too generous downwards

The first mask treated "a bit lighter than the sky" and "a bit darker than the sky" the same way. I ran a sunset over a drawn test scene and the front of every building turned brown.

Buildings, roads and shadows are mostly grey, and a grey isn't far from a pale grey-blue sky. A mask that only asks about colour sweeps them up. What fixed it was giving lightness a direction. Something lighter than the sky is usually still sky: a cloud, the haze over the rooftops, the glare near the sun. Something darker is usually an object in front of it. So the mask is generous upwards and strict downwards, a tolerance of 3 one way and 0.8 the other.

Later the same day an overcast test sky showed me the same problem in a different place. A grey sky has almost no colour to hold on to, so the mask couldn't tell it from anything else of the same brightness. A face came out as 0.56 sky. The lit windows of a building came along too.

![A table of how much each thing counts as sky under three versions of the mask]({img}/mask.png "Pink rows are things that aren't sky. The first column is the first mask, the last is the one the app uses now.")

The answer was a second direction, this time for how colourful a pixel is. Less colourful than the sky is still sky, which covers clouds and haze. Much more colourful than the sky is something in front of it. An overcast sky has two or three units of colour on the scale I use, and a face has about twenty. Asked that way, the face drops to zero.

Those two directions are the only things the filter knows about the world. Everything else it knows is about colour.

## Adding the difference

Once the mask was right, I needed to move the colours inside it. The obvious way is to take the gap between the two skies, say from noon blue to sunset orange, and add that same gap to every sky pixel.

It's wrong, and it's wrong in a way you only see on a real-looking picture. Adding a gap keeps every pixel's distance from the sky, including the direction. The pale band near the horizon was less blue than the sky. After the move, it was less blue plus a lot more orange, which makes it more orange than the sunset itself. In the version I tried, the horizon came out as #FFC05F, the strongest orange in the frame. Moving onto an overcast sky turned the white clouds yellow.

![A drawn scene in three versions: the photo, the sky moved by adding the difference, and moved the way the app does it now]({img}/scene.png "The middle picture is the rule I threw away, rebuilt from the commit's description. The right one is the app's code, run on the same scene.")

So the move turns instead of slides. Picture colours on a wheel, with grey in the middle. The app turns the hue around the wheel by the same angle that takes one sky to the other, and it scales how far from grey each pixel sits by the ratio between the two skies. A pixel that was paler than the sky stays paler than the sky, whatever colour the sky is now. The horizon in the same test went from #FFC05F to #ECC6BA, a soft peach. Things with no colour at all, like a white cloud or a grey wall, have nothing to scale, so they stay grey.

Lightness travels too, but only two thirds of the way. With none of it, a noon sky dressed in midnight blue keeps the brightness of noon and the eye believes the brightness. With all of it, the clouds sink into black.

## Halfway is magenta

Then there are the pixels that are only partly sky, at the edge of a cloud or along a roofline. If a pixel counts as half sky, it should move half as far. The natural reading of that is to turn its hue half as far.

Going from blue towards a sunset, part of the way round that turn is magenta. In a clear sky the very top of the frame is the darkest blue, furthest from the average, so the mask there isn't quite 1. The result was a thin red stripe right across the top of the picture.

![Two ways to move a pixel that is partly sky, shown as the mask value goes from 0 to 1]({img}/halfway.gif "Same starting blue, same sunset, both rules run for real. Turning the hue passes through magenta. Mixing the answers passes through grey.")

What fixed it was mixing the answers, not the turn. The app works out where the pixel would land if it were all sky, then draws a straight line from where it started to that point and stops part of the way along. That line passes through grey, so a mask edge fades a little instead of changing colour.

## Orange that turned crimson

Some moved colours can't be shown on a phone screen at all. The deep blue at the top of a clear sky, turned into a sunset, can land outside what the screen can display. By default each colour channel just gets cut off at its limit. When red hits the ceiling while green and blue keep falling, the hue shifts and orange becomes crimson.

Instead the app takes saturation away, a little at a time, until the colour fits. Hue and brightness stay where they were. In my measurements, the share of colours that fell outside went from 5,208 of 35,937 to 11, and the worst error went from 20.6 to 2.0 on the colour-difference scale the app uses everywhere.

## A grey sky borrowing a blue one

There was one more trap at the other end. When a sky is close to grey, there's no hue to turn and the ratio between the two skies stops meaning anything.

I had a cut-off for that at 3 units of colour. One overcast test sky measured 3.3. It scraped past, took the turning route, and every ratio through it came out four times too big. The pale band over the rooftops borrowed a muted dusk and came back #2E63D0, a bright blue twice as strong as the colour it was borrowing.

The cut-off went up to 8. The ratio is capped at 2.5, and nothing in the mask may end up more than one and a half times as colourful as the borrowed sky. The same band came back #59698F. Below the cut-off a grey sky doesn't turn at all. It simply takes the borrowed colour, because there was nothing in it worth keeping.

## Flat stays flat

With the colour right, an overcast photo still looked disappointing. It was the colour of a sunset and exactly as dull as before. A sunset photo isn't only orange. It's bright cloud edges against a darker sky.

So inside the mask the app stretches lightness a little, around the sky's own lightness. The sky stays where it is, cloud above it gets lighter and the deep part overhead gets darker. One amount didn't work for both kinds of photo. A clear sky already has range, and at 1.45 its clouds turn into flat white blobs with an orange rim. At 1.18 a flat grey sky shows no change at all. The amount slides between those two numbers depending on how colourful the photo's sky is.

All of this, the mask and the move and the stretch, is worked out once for 33 × 33 × 33 sample colours and stored as a table. Building it takes about 10 milliseconds. Applying it costs the same whatever it's applied to, which is what made the next step possible.

## The shutter doesn't see it

The same table runs on the camera, live. Pick a sky in the viewfinder and the scene in front of you is shown under it before you shoot.

That took more work than I expected. On iPhone, the usual camera preview layer quietly ignores filters, so I replaced it with frames that go through the table and onto the screen. The frames come in at preview size, not at full photo size, because this app had already crashed once from holding too many pixels. The sky colour in front of the lens changes as you move, so it's measured twice a second, and the table is only rebuilt when the colour has drifted far enough to matter.

The one decision I'm surest about is that the shutter doesn't take the filter. What gets saved is what the sensor saw. That colour goes on the board, into the palette and onto the widget, and it has to be the sky that was really over you, or every screen in the app starts telling small lies. A filtered photo would also break the filter itself, because its sky would no longer be near the colour on file, and the mask would find nothing to move next time.

So after you shoot, the card opens with the borrowed sky already picked. You see the picture you were looking at, and you can share it from there. Close the card and the borrowed sky goes back.

## What I couldn't check that day

All of these numbers were tuned on drawn scenes and a handful of sample colours, and my notes from that day say so. The live viewfinder was tested by pushing drawn frames into it, because the simulator has no camera. That test did catch a real bug: one step flipped the frame upside down, and the buildings ended up at the top of the screen.

One thing in the notes is still open. Look at the clouds in the right-hand picture above and there's an orange rim around them. White cloud counts as only about a third sky, while its softer edge counts as more, so the edge takes on more colour than the middle. Under a real sunset clouds do pick up colour, so the note asks whether the mask should open further towards light colours rather than close.

Borrowing another day's sky is part of the Plus plan, and the board you collect on is free. [SkyDex is on the App Store]({app}). The skies you borrow never get written into your collection, so last Tuesday's sunset is still last Tuesday's.
