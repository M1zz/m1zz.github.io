---
title: The knob jumped to the other side of the dial
description: Drag the bell on my timer a little too far and it leapt to the opposite end of the ring. Three different causes made the dial jump, and the worst was a number I trimmed and then trusted.
date: 2027-02-24
app: Rereminder
page: Rereminder
store: 6752551268
tag: rereminder
image: https://m1zz.github.io/Rereminder/img/en/og.jpg
---
You've set a thirty-minute timer for a talk, and you want a bell soon after you begin. You put your finger on the bell and drag it round the ring. You go a bit too far, past the handle that marks the full thirty minutes, because fingers do that. The bell stops at the last spot it's allowed. You keep going for a moment, and suddenly it's on the other side of the dial, set to ring with nothing left.

That's what my timer did until July 29.

I make [Rereminder]({app}), a timer for people who talk to a room. You set the total time on a ring, and then you add bells: small knobs on the same ring that buzz you at, say, five minutes and one minute before the end. You place them by dragging. So dragging has to feel like moving a real thing.

![The same finger path on the old and new dial]({img}/flip.gif "Both dials run the app's drag arithmetic, before and after July 29, on the same finger positions.")

## Three jumps that felt like one

From the outside the dial had one problem: it jumped. The commit that fixed it on July 29 found three separate causes, each making a different kind of jump.

The first happened the moment you touched a knob. It leapt to the exact spot under your fingertip.

The second happened when you dragged past the allowed range. The knob flipped to the far end of the ring.

The third was quieter. The knob slid after your finger, always a little behind, like it was on a rubber band.

## Where the flip came from

The second jump is the one worth slowing down for, because the mistake behind it is easy to make and hard to see.

A finger on a ring gives you an angle between 0 and 360 degrees. Going past 12 o'clock, 359 becomes 0 again. To know which way the finger moved, the old code compared the new angle with the knob's current angle and took the shorter way round. From 350 to 10 is twenty degrees forward, not 340 back.

That works as long as the knob is under your finger. But the bell has a limit. On a thirty-minute timer it can't go past 29 minutes 50 seconds, because it counts back from the end, and a bell can't ring before the timer has started. So every step, the old code worked out the new angle and then trimmed it to the limit. And the next step started from that trimmed value.

So once you went past the limit, the code was measuring from where the knob had been held back, while your finger carried on round the ring. When your finger got more than half a circle away from the knob, the shorter way round was suddenly the other way. The bell went backwards, all the way round to zero.

It's like asking for directions from where you've been told to wait, not from where you're standing. For a while the answers are close enough. Then you walk far enough and they point you back the way you came.

To be sure that's what happened, I copied both versions of the arithmetic into a small script and fed them the same finger path: start on a bell at twenty minutes, drag clockwise well past the limit and over 12 o'clock, then come back.

![The bell's position for the same finger path, old and new]({img}/path.png "The old version drops to zero when the finger passes 12 o'clock, and jumps back up only when the finger returns.")

The new code keeps two things apart. It follows the finger with an angle that never wraps: go past 12 o'clock and 359 becomes 361, not 1. And it trims only at the very end, when it's about to draw the knob. The trimmed number is never fed back in. In the chart, the green line waits at the limit for as long as your finger is beyond it, and moves again as soon as you come back.

The same thing happened to the white handle that sets the total time, in the other direction. Drag it below zero and it jumped to thirty minutes. One rule fixed both.

## The other two jumps

The first jump, the one when you touched a knob, had a simpler cause. Nobody touches the exact centre of a knob. The area that counts as touching it is a circle 2.8 times as wide as the ring is thick, and that's on purpose, because a small target is hard to hit. But it means your finger can land well off-centre.

![How far a fingertip can land from the centre of a knob]({img}/grab.png "Drawn to explain. The 2.8 and the 13 degrees are from the comment above the code.")

On the usual one-hour dial that gap can reach 13 degrees, about 130 seconds. The old code moved the knob to the finger, so your bell moved two minutes the moment you touched it. Now the app remembers the gap when you first touch, and keeps it for the whole drag. The knob moves with your finger, not to it.

The rubber band was kindness gone wrong. Every update during the drag was wrapped in a short animation, a third of a second, to make movement smooth. But the finger had already moved on before each animation finished. Taking the animation off made the knob stick to the finger.

## The number in the middle

That could have been the end. It wasn't, because the middle of the dial kept getting in the way.

The same afternoon, nine minutes after the drag fix, there was another commit. When you dragged a bell, a small label appeared next to it with the time. Put the bell at 3 or 9 o'clock and that label sat at the same height as the big time in the middle, and the big time was drawn last, on top. So it hid the label.

On August 15 timers longer than an hour got a second ring inside the first. The outer ring is the first hour, and the inner one is the time beyond it. Just after midnight the white handle got a bigger touch area, the same size as the bells', because its old one was only as wide as the line and fingers kept missing it.

Then at 1:11 the commit found what it calls the real reason the controls weren't working. With two rings, the time in the middle, something like 110:00, was too wide for the space inside the inner ring. It spilled over the ring. And the time is a button: tap it and you can type a time by hand. Because it was drawn on top, it took every touch in the part of the ring it covered. You'd reach for a bell, and the number would get your finger.

![The time in the middle covering the inner ring, and after the fix]({img}/cover.png "Drawn to explain. Where the number covers the ring, touches went to the number.")

Now the size of the number is worked out from how much room there really is inside the innermost ring, minus the ring's thickness and a margin. Ten minutes later one more small jump went: when a bell crossed the one-hour line from one ring to the other, its distance from the centre changed in a single step. Now the angle still follows your finger exactly, and only the move between rings glides, over 0.22 seconds.

## Four copies of the same rules

The app has a second dial. Rereminder comes with an App Clip, a small version you can open without installing anything, and it has its own handle and bells. So the drag arithmetic existed in four places: the main dial, the main bells, the Clip's dial and the Clip's bells.

On September 6 I put it in one file that all four use. The commit says why, and I think it's the most useful sentence in this whole story. Each of those rules is the repair of a bug that really happened. With the copies scattered, the next time I fix one, I'd believe I'd fixed them all.

The file lists three rules at the top. Remember the gap where you grabbed. Join the angle up as it goes round. Trim once, at the end. The third has a warning sign next to it. Eight tests now check those rules. The limit for how far a bell may go, ten seconds short of the full time, moved into the same file so both apps use the same one.

## Later

The dial has changed since. In November, short timers got help for a case where the bell and the handle sit almost on top of each other. If you're dragging the bell into its limit and the handle is right there, the app decides you meant the handle. In December, timers of ten minutes or less got a ring that's one lap per ten minutes, so short times aren't squeezed into a sliver.

Both of those were added to the one file, and neither had to change the three rules. The first one even depends on the third. To know that your finger has gone past the bell's limit, the app needs the angle before it's trimmed, and that's exactly the number the file now keeps.

If you'd like to try the dial, [Rereminder]({app}) is free to download. Drag a bell past the white handle and keep going. It should wait for you.
