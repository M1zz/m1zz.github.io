---
title: A day does not have forty-eight colours
description: I built a board to collect the colours of one day's sky. Then I measured the day and found it keeps repeating itself.
date: 2026-12-20
app: SkyDex
page: SkyDex
store: 6802295390
tag: skydex
image: https://m1zz.github.io/SkyDex/img/en/og.jpg
---
Photograph the sky at ten in the morning. Photograph it again at four in the afternoon. On a clear August day in Seoul, by the numbers my app works with, those are the same blue.

I didn't know that when I started. I had already drawn a board with forty-eight empty circles on it, one for each colour the sky passes through in a day, and I was asking people to fill it in.

I make [SkyDex]({app}), an app for collecting sky colours. You take a photo, the app works out what colour that sky was, and a bead on the board fills in. This is how the board went from a clock to a calendar of one day to something that isn't a day at all, and what I had to measure before I understood why.

![One photo fills eight beads on the old board and one on the new board]({img}/one-photo.gif "The same photo on the old board and the new one. Both boards are drawn by the app's own colour code.")

## The version that judged you

The first commit is from August 9. In that version, a photo a day grew into a swatch book, and the app decided whether each sky was new. It compared your photo with the colours you already had, and if it was too close to one of them, it didn't count.

I tried to soften that. A sky was never called wrong, only "already known". It was still a machine telling you that the thing you stopped to look at was a duplicate.

Two days later I deleted the judging. All of it, including the file that measured the distance between two colours. The new rule was that if you shoot, it goes in. If the app can't find a clear patch of sky in your picture, it works down a list of fallbacks and takes the best colour it can get, because an app like this should never say no.

That was August 11, and it was also the day the board arrived.

## Forty-eight circles

The board has eight rows of six. It starts at midnight in the top left corner, goes through dawn and the blues, then dusk, and ends at night again.

I took every word off it. There had been labels for the parts of the day, time ranges and a count of what you'd collected. But it already gets lighter as you go down and then darker again, and nobody needs the word "dawn" to read that. The words were competing with the only thing worth looking at.

The empty spots took longer. I first drew them as faint filled circles, and they were impossible to tell from real ones. A photo of an overcast noon and the faint version of noon's blue are nearly the same colour, so no amount of transparency separated them. I tried plain grey as well. On a dark background the grey circles stood out more than the night skies people had actually collected, and the things you don't have shouldn't be the stars of the board. In the end an empty spot became a ring with a hole in it. It's the shape that tells you now, and the colour only helps.

There was one more idea that day. When you filled all forty-eight, the board would split into ninety-six, and then into a hundred and ninety-two. Nothing would be lost, the same day would come back in finer steps.

It lasted one day.

## Collecting the wrong thing

On August 12 I wrote one line at the top of a commit: what you collect is the colour, not the time.

The board had been using the clock to decide where a photo went. Forty-eight circles were forty-eight slices of the day, and a picture taken at 2:40 landed in the 2:40 slice. The colour of the sky, in an app about the colour of the sky, decided nothing.

So I turned it around. The forty-eight circles became the colours today's sky would pass through, worked out from where the sun is at your location. A circle filled in if anything in your whole collection was close enough to it. The same collection would fill a different board tomorrow.

That needed the file I had deleted the day before. I brought it back exactly as it was. It had been the right tool all along, and I'd been using it to turn people away. Now it was there to find a place for what they had.

"Close enough" became a single number, 3.5, on a scale built to match how different two colours look to a person. I'd measured that neighbouring circles on the board sat about 3.2 apart, so one photo would usually cover its own circle and a few around it. I noticed that, and I wrote it down as a feature: if you own a blue, you really have covered a stretch of the afternoon.

I even left myself a note that this was not a bug to hide. It took me a week to find out that it was one.

## Naming a blue

In between, I got the names wrong too.

Every captured colour had a name from a traditional palette, with its source. The names were accurate, and useless. One of them was Light Steel Blue. Try to see a sky in that.

So I wrote a second list, and it has no real colour names in it. It has things: wet jeans, thin ice, swimming-pool tile, the red of tteokbokki sauce. The test for each one was whether somebody who hadn't seen the photo could picture the colour from the words, and whether somebody who had seen both would nod. If a comparison needed explaining, it was already out.

![Eight of the colours with their names]({img}/names.png "Eight of the ninety-five. All of them are kitchens, laundry, stationery, weather and food.")

Then I checked the list against skies. I ran sixty-six sample colours through it, clear, cloudy and rainy, and looked at how far each one was from its nearest name. With eighty names, twelve of the skies had nothing close. There was a whole region missing, the muddy browns of an overcast sunset. Nobody puts those on a poster. I added fifteen more, including wet cardboard, cold milk tea and ash-stained brick, and then nothing was left out.

I thought I was fixing the names. I was also building the thing that would fix the board.

## The same sentence, twice

On August 19 I looked at the board and saw the same colour, with the same note I'd written, sitting in two places.

It was working as designed. One photo was close enough to several circles, so it filled them all. On a board of forty-eight, with fifteen sample photos, thirty-six circles were full. It looked generous. Really it was the same few pictures printed over and over.

Evening made it worse. The sky goes through a set of colours on the way up and through many of the same ones on the way down, so one grey Tuesday could turn up at both ends of the day.

The first fix was easy to state. A sky fills one circle and then it's used up. I also changed who gets to choose. If every circle picks its favourite photo, they all pick the same one. If you look at every pairing of circle and photo at once and settle the closest match first, the circle that just lost its favourite can still take its second choice.

The fifteen photos now filled fifteen circles. The number on the board had dropped by more than half, and for the first time it was true.

But it left me with a board that was very hard to fill, and I wanted to know why.

## Measuring a day

If one photo fits several circles, the circles are too close together. So why not spread them out, and make all forty-eight different from the start?

I tried to work out how much room there was. I took the line a clear day draws through colour, from midnight to midnight, and added up how far it travels. It came to 226.7. For forty-eight circles to sit far enough apart that no photo could ever fit two of them, I needed 329.

![The distance one day covers compared with the distance needed]({img}/length.png "Same scale as before: 3.5 is about one photo's reach, so two circles need 7 between them.")

There isn't enough day. I could have moved the circles around for a month and it wouldn't have worked, because the colours I wanted aren't there.

And the line doesn't even go somewhere new the whole time. It doubles back.

![A day's colours in order, with 10:00 and 16:00 marked as the same blue]({img}/strips.png "Top: the sky's path through one day. Bottom: what the board is made of today.")

Ten in the morning and four in the afternoon are 0.15 apart. Nobody can see 0.15. If you check every circle against every other one, 164 of the 1,128 pairs are close enough to share a photo, and on a chart they make an X. One arm is neighbours, which you'd expect. The other arm is the morning meeting the afternoon.

![Chart of every pair of beads that could share a photo, before and after]({img}/pairs.png "Pink marks two beads that one photo could fill. Left is the old board, right is the new one.")

I'd been thinking of the day as a list of forty-eight colours. It's closer to a road you drive out on and come back along.

## Egg yolk at midnight

If one day doesn't hold forty-eight colours, the board can't be one day. It has to be made from all the skies there are.

I already had a list of those. The ninety-five names were colours real skies land on, checked against clear, cloudy and rainy days. So I started with the darkest one and kept adding whichever was farthest from everything chosen so far, until I had forty-eight. The closest two are 7.0 apart, exactly twice the reach of a photo. No picture can ever fit two circles again.

Then I had to decide where each colour goes, and I got that wrong first.

I still wanted the board to say something about today. So I laid the forty-eight colours along today's line, closest match first. On a clear day it was fine. On a cloudy day the whole line is grey, every colour still has to go somewhere, and whatever is left lands in whatever is left. On the cloudy board, midnight came out egg yolk. In the rain it was a freshly ironed white shirt.

A board with egg yolk at midnight is worse than a board that repeats itself.

So the order is fixed now. The colours are sorted once along the path a day takes, from blank screen and ink-stone black through wet jeans, thin ice and egg yolk to grape skin and a spent match, and they stay there. It's less smooth than the old board. That's what it looks like when the colours really are different.

It cost something, and I wrote that down at the time: the board stopped talking about today. Tap an empty circle and it tells you two things separately, the colour you're looking for and what a cloudless sky looks like at that hour. I'd been making one picture answer both questions, and one of the answers was always a little false.

![The board, a sky with its note, and an empty spot]({img}/app.png "SkyDex now. The line in the blue bubble is the only thing on that screen the app didn't work out by itself.")

## The forecast nobody saw

There's one more piece I was sure about.

From the second day, SkyDex asked Apple's weather service what tomorrow's sky would be like, so it could tell you when there'd be something worth looking up for. It only spoke up on good days. A grey week would be a silent week.

App review came back asking where the credit for the weather data was. I had put it in, but as one line of text at the bottom of a screen. I rebuilt it so the credit loads first, and if there's no credit, there's no forecast.

Then review came back again. They still couldn't see it. This time I found out why: the forecast had never arrived. For eleven days the request had been failing, and since the credit was tied to the forecast, there had never been a credit either. I'd spent days polishing something that had not appeared on anybody's phone.

I took it all out on August 23. Only two places on the screen changed, and no user had ever seen either of them.

## What it does now

You point it at the sky and shoot, and it goes in. A photo you take today goes into its own half hour, whatever colour it turned out to be, because you were there and the chart wasn't. After that it finds its place by colour. You can write one line about it, and the line comes back typed out over the photo when you press that circle.

You can borrow the colour of one sky for another photo, too. It's only for the picture you share. The original stays as the camera saw it, because if the collection held colours that were never overhead, every screen in the app would start lying a little.

The board is free, all forty-eight of it. It's still hard to fill. I know why now, and I've stopped trying to fix it.

[SkyDex is on the App Store]({app}). If you want a head start, skip four in the afternoon. You already have that one from this morning.
