---
title: Turn the phone and the toys roll back home
description: In my toy village for small children, nothing jumps when the screen turns. Things fall, roll and settle. The rolling was the easy part.
date: 2027-01-09
app: Jomul Jomul
page: Jomul
store: 6843884335
tag: jomuljomul
image: https://m1zz.github.io/Jomul/img/en/og.jpg
---
Put a toy castle on a tray and tip the tray onto its side. The castle doesn't appear, upright, in a better place. It falls over and slides.

Screens do the other thing. You turn the phone, the picture spins round, and everything is already standing where it belongs.

[Jomul Jomul]({app}) is a village of wooden toys for small children. You tap a house and go in, hit a drum, feed a rabbit. When you turn the phone there, the houses stay where they were in your hand for a moment, lying on their sides. Then they drop, roll across the screen and stand up in their new places.

![A phone is turned on its side and the toys roll to new places]({img}/roll.gif "A drawing, with simple shapes standing in for the real toys. The places, the waiting and the rolling use the app's own numbers.")

It takes a little over a second. I started on the evening of December 8 and had it working everywhere by the next afternoon, and most of those hours went on things that aren't in that picture.

## Two maps of the same village

The first commit is from December 5. From the start the home village had two maps, one for a phone held upright and one for a phone on its side. Upright, the castle sits on a hill with everything else below it. Sideways there's no room for that, so the castle goes in the middle and the houses spread out along the bottom.

So every house has two addresses. Turning the phone means going from one to the other, and the only question is what you see in between.

Until December 8 you saw nothing in between. Afterwards, I wanted the answer to be what a real thing on a real tray would do.

## Where was it just now?

A toy that rolls needs somewhere to roll from, and that turned out to be a real question. The red jelly lives near the bottom left of the upright screen. When you turn the phone, it should still be under the same bit of glass, by the same finger.

The screen doesn't see it that way. Its idea of "across" and "down" has just changed. The same spot on the glass has a completely different address.

![The jelly before the turn, just after it, and at home]({img}/hand.png "Numbers for the largest iPhone, turned to the left.")

So before a toy moves at all, the app works backwards. It takes the old address, undoes the turn, and finds out what the new screen calls that spot. It puts the toy there, lying on its side, because that's how it looks when the world has tipped and the toy hasn't caught up.

To you, nothing has moved. As far as the app is concerned, the toy has been carried right across the room.

## How many times to turn over

From there it has to get home. Sideways and downwards are done separately. Sideways is a smooth roll. Downwards is a spring, so it lands and bounces.

The rolling has to fit the distance or it looks like skating. A ball that travels as far as its own edge is long has turned over exactly once. The jelly has 497 points to go, and the distance round it is 495, so it gets one turn and lands face up.

Most things aren't so lucky. The bandstand would need about six tenths of a turn, and a bandstand that stops after six tenths of a turn is upside down. Everything has to finish standing, so the app rounds to whole turns.

![How far each toy would turn and how many whole turns it gets]({img}/turns.png "Worked out with the app's formula for the same turn as above. Zero turns still means tipping upright from its side.")

I should admit that not everything falls. When you turn the phone to the left, the pond, the bandstand and the castle end up higher than they started, so they bounce their way up. It's over quickly, and each toy sets off at a slightly different moment, so there isn't one to stare at.

All of this was about sixty lines, and it was in by 18:15.

## Everything around the rolling

Then came the problems, one behind the other.

![The commits from the evening of December 8 to the next afternoon]({img}/hours.png "Orange is what was still wrong after that commit.")

The first was a village that shouldn't have been there. You move between villages by swiping, so the next one was always standing just off the edge of the screen, ready. When a phone turns, the system takes a picture of the app and spins the picture. The neighbours were in it. So now the next village only stands there while you're swiping, and nothing outside the screen is allowed to roll.

Next, while the picture was spinning, it didn't cover the whole screen, and the gaps were white. I put each village's ground colour behind everything.

The third was my own mistake. The screen doesn't settle into its new shape in one go. It passes through a few sizes on the way, and each time, every toy gets a new address. I had to keep pinning the toys to the old spot until it was time to fall. But to pin a toy I was measuring where it was, and where it was already included the push I'd given it a moment before. I was correcting for my own correction. The fix was to take my push off the measurement first.

That was ten to one in the morning. The toys now started from the right place and rolled properly, and you still couldn't really see it.

## Who turns the screen

While the toys were rolling, the system was busy turning its picture of the screen, on top of them. The thing I'd made was happening behind a photograph.

There was no polishing my way out of that. So the next morning I stopped asking the system to turn the screen. On iPhone, the app now tells the system it's always upright. It listens for the phone being turned, and it stands its own picture up the new way. The background is there at once, and the toys are the only thing moving.

You find out what the system was doing for you when you stop letting it. Swiping sideways to the next village was now, as far as the phone knew, swiping up or down. The wooden tray where you tilt marbles around had to be told which way gravity pointed. The space around the camera had to be handed out again by hand. One thing came free: if you've locked rotation in Control Center, the phone doesn't report the turn, so the app stays put as it should.

It was also too sudden. The new background simply replaced the old one. Twenty minutes later I added a picture of my own: the app photographs the old screen, lays it on top, and fades it away. At first that took half a second. When more toys started to roll, I cut it to 0.22, so the old picture is mostly gone by the time the first toys let go.

![What happens in the first second or so after the turn]({img}/second.png "Times from the current iPhone code.")

I'd got rid of the system's photograph and put in one of mine. The difference is that mine gets out of the way.

## A xylophone doesn't tip over

That was the village. Behind its doors are the toys themselves, and those are drawn in a different way, so the rolling had to be written a second time for them. Drums, bells and the xylophone went first.

The xylophone was the odd one. Upright, its bars lie across the screen, one above the other. Sideways, they stand next to each other. So in your hand the bars point the same way before and after.

![The village, the xylophone, and the xylophone's sideways layout]({img}/app.png "The first two are the app. The third is a drawing of where the bars go.")

If they had tipped over like the houses, they'd have had to tip back. They don't lean at all. They'd look as if they were sliding, though, so there's a rule that each bar turns over at least once on the way.

Early in the afternoon I connected 45 more files and wrote down what I'd left out: toys that already move by themselves, screens with one big thing on them, and boards with many squares.

That list lasted 52 minutes. A single big thing just rolls as one piece. A toy that was already moving starts from wherever it had got to. A board that gets laid out afresh rolls as a whole board. By 15:39 every toy, game and house in the app did it.

## Where it stops

If you've asked your phone to reduce motion, none of this happens, and things are simply in their new places.

On iPad the system still turns the screen, because an app there can be sharing it with another one. The toys wait a little longer, 0.45 seconds or more, and roll when the system has had its turn. So the problem I walked around on the iPhone is still partly there.

And when the app went through a round of testing on December 16, the report noted what it hadn't got to. Sideways screens and the iPad were on that list. The version I've described is the one I've measured in code, and it needs more hands on it.

[Jomul Jomul is free to start]({app}), and the whole home village is included. Open it, turn off the rotation lock, and tip the castle over.
