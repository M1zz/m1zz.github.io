---
title: Bright red is a dark colour
description: I made a timer that takes on the colour of your slides and paints its digits in the opposite colour. Then I tested 3,960 backgrounds and found it disappearing on almost half.
date: 2027-04-20
app: StickyPresenter
page: StickyPresenter
store: 6778457299
tag: stickypresenter
image: https://m1zz.github.io/StickyPresenter/img/en/01-sticky-notes.jpg
---
Put a pure red next to a dull teal, the colour of a pond in the shade. A colour picker will tell you the red is twice as bright. Measured the way the eye actually takes in light, they're almost exactly the same. Paint red numbers on that teal and they're gone.

I found that out because my timer did exactly this, on the afternoon I built the feature that was supposed to make it fit every slide.

[StickyPresenter]({app}) is a Mac app for people who give talks. It floats notes and a countdown above your slides, so you can see how long you have without leaving Keynote. The countdown sits in a small square window, usually in a corner of the projected screen, where the audience can see it too. This is about what colour that square should be.

## Borrowing the slide's colour

On August 19 I added a fourth theme, after system, light and dark. I called it chameleon.

The idea was simple. The timer reads the colour of whatever is behind it, takes that as its own background, and blends in. The numbers and the ring that shows time passing get the opposite colour, from the other side of the colour wheel, so they stand out. Navy slide, amber digits. Red slide, teal digits.

Getting the colour is the easy part. Every 0.9 seconds the app takes a tiny picture of the patch of screen under the timer, 24 by 24 pixels, and averages it into one colour. That's often enough to follow a talk, which changes slides every few seconds at most, and cheap enough not to matter to the battery. The timer has to leave itself out of that picture. If it didn't, it would read its own background, paint itself that, and read that again.

I knew the opposite colour alone wouldn't do. Two colours can be opposite in hue and equally light, and then you can't read one on the other. So the first version also pushed the brightness of the digits to the far end. On a dark slide the digits went up to full brightness. On a light slide they went down. On a grey or white slide, where there's no colour to be opposite to, it used black or white.

It went into the app just before four in the afternoon.

## Two hours later

Before shipping, I checked it against a spread of background colours rather than the few slides I had to hand. For each background I worked out the colour the timer would paint, and measured the contrast between the two.

Contrast is a ratio. One to one means the two colours are equally light and the text is invisible. Twenty-one to one is black on white. The usual rule for readable text is 4.5 to 1.

My note from that evening says I checked 3,960 combinations, and 45.8% of them fell short of 4.5 to 1. The worst was 1.00. On some slides, the digits were exactly as light as the background.

![The same six slides under three rules]({img}/slides.gif "The first column is the plain idea, which never shipped. The middle is the version from the afternoon. Contrast below 3:1 is in orange.")

For this article I copied the afternoon version out of the old code and ran it on a grid of the same size: 36 hues around the wheel, 11 levels of saturation and 10 of brightness. I got 42.6% below 4.5 to 1, and a quarter of all backgrounds below 3 to 1. The note doesn't say how its grid was spaced, so my numbers don't match to the decimal. The worst case comes out the same, 1.00.

![How often each rule falls short]({img}/rates.png "Rerun for this article on 3,960 background colours. The plain opposite is worse than useless on almost every slide.")

## Why the red disappeared

The worst cases had something in common. Take a dark teal slide. The first version looked at it, decided it was dark, and turned the digits up to full brightness. The colour opposite teal is red, so the timer painted bright red.

The trouble is that "brightness" in a colour picker isn't what the eye sees. That slider tells you how much of the colour is switched on. Pure red at full brightness is still mostly dark to us, because our eyes are far more sensitive to green than to red or blue. The teal slide had a lot of green in it. Measured properly, the bright red and the dull teal give off the same amount of light.

So "push the digits to the bright end" sounded like a rule about light, and it was really a rule about a slider. For many pairs of colours the two roughly agree. Where they don't, the timer vanished. I could have started adding exceptions. It seemed better to stop predicting.

## Trying every red

That evening, about two hours after the first version, I replaced the guess with a search.

The app still uses the opposite hue. But instead of working out one brightness and hoping, it tries 180 versions of that hue, 9 levels of saturation by 20 of brightness, and measures the real contrast of each against the slide. Then it picks in order. First choice: a clearly coloured version with contrast of at least 4.5. If there isn't one, a clearly coloured version with at least 3. If there still isn't one, any version with at least 3, which usually means a deep, dark shade of the colour. Only if nothing passes does it fall back to black or white.

![Every candidate for one dark teal slide]({img}/candidates.png "The search the evening version runs, drawn out. The afternoon version jumped to the far right and landed on a colour with no contrast at all.")

The bottom line is 3 to 1, not 4.5. That isn't a shortcut. The timer's digits are huge and bold, and the ring is a thick line, and for big text and shapes like that, 3 to 1 is the usual minimum. I wanted 4.5 where I could get it, but I wasn't willing to swap a coloured timer for a black one just to reach it.

On the same 3,960 backgrounds, the new rule never goes below 3. The worst case is 3.00.

![180 backgrounds at one saturation, before and after]({img}/map.png "One slice of the grid. Each square is a background with the digit each version would paint on it.")

The cost shows in the bottom row of that picture. On dark, dull slides the digits are no longer the bright, glowing opposite I'd imagined. They're darker or paler versions of it, because that's what the eye can actually read.

## Colours that mean something

The next morning I found three colours slipping past all of this.

The timer has a Pomodoro mode, where focus and break take turns. Focus is tomato red and break is mint green, so you can tell which one you're in at a glance. When time is up, the ring turns a different red. All three were fixed colours. The chameleon theme gave them a guaranteed background and never checked them against it, so on a red slide the focus ring simply sank in.

![Focus and break colours on six slides]({img}/pomodoro.png "Contrast under each dot. Top: the fixed colours. Bottom: the same colours after the August 20 change.")

I couldn't use the opposite colour here. A focus ring that turns green on a red slide no longer means focus. So these colours keep their own hue and only their saturation and brightness move, using the same 180-step search. Tomato stays some kind of red, and mint stays some kind of green. On 3,600 backgrounds, with each of the three colours, none dropped below 3 to 1.

The little dot that flashes when a quarter of the time has gone had the same problem in a different shape. I'd tried amber for it. On light slides, the search made amber darker to keep it readable, and dark amber is brown. A colour can lose its meaning by being moved too. The dot is grey now, the grey closest to the middle that still reaches 3 to 1, so it never turns into a black or white blob that looks like part of the ring.

Later that morning, when I added a warning that turns the digits red near the end, it went through the same adjustment from the first day.

## Asking to look at the screen

There was one more thing the colour depended on, and it wasn't maths.

To read the colour behind the timer, the app needs macOS's Screen Recording permission. The first version asked for it the moment you picked chameleon, with the system's own warning and no explanation. A timer app asking to record your screen is a strange request. If you said no, macOS wouldn't ask again, and the theme quietly fell back to the plain one, with no sign of why.

On October 2 I put a short explanation in front of the system's question. It says what the app reads, the colour right behind the timer, about once a second, and that the picture is only used to work out a colour and is never saved or sent anywhere. If you'd already said no, there's a button that opens the right page in System Settings.

## What it does now

Pick the chameleon theme and the timer takes on your slide's colour about a second after each change. The digits are drawn from the opposite side of the wheel, at whatever strength keeps them readable on that slide. Focus is still red and break is still green, a little darker or lighter than usual depending on what's behind them.

I still like the opposite colour. It's what makes the timer look as if it belongs on the slide. I just stopped trusting it to be readable on its own.

[StickyPresenter is on the App Store]({app}). Two timers and five notes are free, and the chameleon theme comes with the Plus plan. If you try it, start on your darkest, dullest slide. That's where it used to vanish.
