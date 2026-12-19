---
title: A colour tool a colour-blind person can use
description: My Mac app could show a designer how colour-blind people see. It took me until October to make it tell a colour-blind designer which swatch was red.
date: 2027-01-01
app: TetraTint
page: tetratint
store: 6789206198
tag: tetratint
image: https://m1zz.github.io/tetratint/img/en/01-generator.jpg
---
Two swatches sit side by side. One is a strong red, the other a strong green, and nobody would mix them up. Take away the part of the eye that responds to green, and both of them turn the same flat olive. By the measure my app uses, anything under 6 is effectively one colour. These two end up 1.9 apart.

Now imagine you're the one who sees olive, and you've opened a tool for choosing colours.

![A red and a green swatch fading into the same olive, then labelled with their names]({img}/fade.gif "Calculated with the app's own colour vision code. The names at the end come from the app too.")

I make [TetraTint]({app}), a Mac app for people who build apps. You give it one brand colour. It works out the versions you need for dark mode and for people who turn up the contrast, checks that text will be readable, and shows what your colours look like to people with different kinds of colour vision. The whole thing is about making other people's apps easier to see. Making the tool itself easy to see took a lot longer.

## Fifty minutes into the first night

The first commit is from three minutes past one in the morning on July 10. It already had the colour vision screen. You could put your palette in and see it as someone who can't see red, or green, or blue, or any colour at all, with a warning for each pair that ran together.

What it offered a colour-blind person was less impressive. A rectangle of colour with a code like `#11AA00` beside it. If you can read those codes in your head, you know that's a green. Otherwise you have a rectangle.

At seven minutes to two, a commit called "Make the app usable for color-blind users" went in. It did two things.

The first was names. Every swatch got one, worked out from its colour: red, orange, yellow, lime, green, teal and so on round a wheel of twelve, with words like "dark" or "pale" in front when they're needed. Greys are named by how light they are. I kept the names coarse on purpose. "Dark blue" isn't poetry, but it's hard to get wrong, and it's the part you can't work out from a swatch that looks olive.

![Five pairs of colours, how they look without green cones, and the names the app gives them]({img}/pairs.png "Five pairs that nearly vanish without green cones. I ran the app's rules on them in a small script. The words stay apart.")

The second was a preview for the whole window. Pick a kind of colour vision from the toolbar, and everything in the app is redrawn through it: the buttons, the sidebar, the colour wells. A banner says that these are simulated colours, not the real ones, because the last thing a colour tool should do is let you copy a colour that isn't there.

## Nothing in the sidebar worked

By half past eight that morning I was fixing something else. You could click Dynamic Type, System colors or Palette in the sidebar, and nothing happened. The app stayed on its first screen.

The main fault was an ordinary one. I'd wired the list up in a way that looked right and never matched what you clicked to a screen.

But the new preview was also under suspicion. To recolour a whole window you have to ask the system to draw it in a special way, and my code was asking for that all the time, even when no preview was on. That can get in the way of clicks reaching the sidebar. So the sidebar became a set of plain buttons, and the filter learned to leave the window completely alone until somebody wants it.

A feature for people who see differently shouldn't cost anyone the use of their mouse.

## The names were there, and you couldn't see them

There's no good excuse for this part.

When I added the names in July, I put them in the labels that VoiceOver reads. VoiceOver is the Mac's screen reader. It speaks what's on the screen for people who can't see it, and it's exactly right for a blind user.

But someone who can't tell red from green can usually see the screen perfectly well. They have no reason to have it read aloud. The commit said "usable for color-blind users", and the one thing it gave them about a swatch was a word they would only hear if they switched on a tool meant for somebody else.

It stayed like that for three and a half months. On October 29 the name finally went on the card, in ordinary text, under the code. The note I left beside that line says what it's for: so that people who can't tell the colour know from the writing what it is.

## The badge that failed its own test

The same day I looked at the contrast badges, and they were worse.

Each card has one. It compares your colour with the background and tells you if it's strong enough for text. The line to pass is a ratio of 4.5 to 1. Above it you got the words "AA text" in green. Below it the badge turned orange, or red.

![Two cards from the October version, with pale badges in the corner]({img}/before.png "The app on October 9. The badge on the right is telling you that this blue is readable.")

Green letters, on a wash of the same green, on a white card. Put those two colours through the calculation the badge exists to do, and you get 1.9 to 1.

![The three badges before and after, with their contrast ratios]({img}/badge.png "Both versions redrawn from the code, with the ratios worked out by the app's formula on a white card.")

The seal of approval didn't come close to earning itself. The sentence that congratulates you when all your colours can be told apart was in the same green on white, at 2.2. Even the small grey print on the light cards, which explains the ratio, was just under 4 and needed 4.5.

I'd leaned on colour in the place where it says the least. If you can't separate green from orange, the only clue left in that badge is the lettering, and the lettering was the faintest thing on the card.

Now the words are black on light cards and white on dark ones. Each grade has its own shape next to it, a tick, a triangle or a cross. The colour is still there. It just isn't carrying anything on its own.

## The most common eyes were missing

There was one more gap, and it was in the simulation itself.

The screen from that first night covered people who are missing a type of cone entirely. The notes in the app put that at around 1% of men for red, and the same for green. The people whose green cones are there but weak were nowhere in it, and they're about 5% of men.

![The same eight colours seen normally, with weak green and with no green]({img}/eyes.png "The app's eight preset colours, through its own calculation. The middle row was missing until November.")

On November 13 the weaker forms went in, for all three types. They're calculated as a step part of the way from normal vision to the missing-cone version, at 0.6 on a scale of 0 to 1.

With them came a small pretend app screen. It wears your colour on a button, a label and a switch, with your saved palette as a bar chart, and shows it as it is and again underneath as someone else sees it. It opens on weak green, because that's the most likely person to be looking at your app.

## What isn't for sale

TetraTint has paid plans, and the detailed colour vision grid is in one of them. When I divided things up in November, I wrote a short list of what must never be locked. The whole-window preview is on it, along with everything the app does for VoiceOver. You can't charge someone for being able to use the thing.

Since December, a new user starts by choosing a colour. The swatch is large, and the biggest word next to it is the colour's name. So if a red one looks olive to you, the first thing the app tells you is that it's red.

Making the four versions of a colour, checking its contrast and seeing it through other eyes are [free in TetraTint]({app}), and so is a palette of six colours. It runs on a Mac.
