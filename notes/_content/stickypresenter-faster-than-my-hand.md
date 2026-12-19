---
title: The corner that grew faster than my hand
description: A small timer window kept growing faster than the pointer dragging it. I fixed the maths three times before I measured it and found the maths was fine.
date: 2027-03-16
app: StickyPresenter
page: StickyPresenter
store: 6778457299
tag: stickypresenter
image: https://m1zz.github.io/StickyPresenter/img/en/01-sticky-notes.jpg
---
Grab the bottom-right corner of a window on a Mac and pull. The corner stays under your pointer, the window gets bigger, and you never think about it. It's one of those things you only notice when it stops being true.

For nine days in August I chased the corner of my timer, which kept running away from the pointer. I wrote in three sets of release notes that it was fixed. Each time I had found a real mistake in the maths, and each time the maths wasn't the main problem.

[StickyPresenter]({app}) is a Mac app for people who give talks. It puts notes and a countdown on top of your slides, even when Keynote fills the screen. The countdown lives in a small square window, 200 points on a side, with a grip in the corner so you can make it bigger for the back of the room. This is about that grip.

## A square that wants to stay square

Normal windows can be any shape, so the corner can simply go wherever your pointer goes. My timer has to stay square. That turns out to be the whole difficulty. If you drag straight down, the pointer has moved down and not sideways, but a square that gets taller also has to get wider. The corner can't be in both places.

So the app has to pick a rule. Given how far you moved the mouse across and down, how big should the square be?

The first rule, the one I had before August 10, took whichever direction you'd moved further and used that. On August 10 I found two things wrong with it. If you pulled mostly sideways, the timer also shot downwards by the same amount. And shrinking felt sluggish, because a small move upwards could outvote a big move to the left.

I replaced it with a rule that meets in the middle. It finds the square closest to where your pointer is, which for a square works out as the average of the two directions.

The same day I found a second cause. The window had been given the system's own resize area as well as mine, and the two sat on top of each other in the same corner. Mine kept the top edge still. The system's kept the opposite corner still. Which one you got depended on exactly where your finger landed. There was also a 5 point strip between my grip and the edge of the window, and pressing there moved the whole window instead.

I fixed all three, shipped version 1.0.3, and wrote in the notes that the corner now followed the pointer exactly.

## The second promise

Two days later I found it happening in a different window. You can also open a timer as an ordinary window with a title bar, and dragging that one's corner made it grow more than the mouse had moved.

This time there were three causes, and the first was a nice clean bug. My handle worked out the shape it had to keep from the whole window, title bar included. The title bar is 32 points tall, so the window it was protecting was 200 by 232, not a square. Drag the corner 100 points diagonally and the timer inside grew by 92 across and 107 down. Then a system setting that keeps the content square stretched it again to fix that, and the extra spilled sideways. And the system's resize area had snuck back in here as well.

I fixed all three, shipped 1.0.4, and wrote in the notes that the corner now followed the pointer.

## Measuring it

On August 18 I was looking at the same problem again. The timer grew faster than the mouse.

I had run out of things to blame, so I added temporary logging and measured one drag. The mouse moved down 75.3 points. The window went from 200 to 276. That's 1.01 times the movement. The top-left corner, which is supposed to stay still, stayed at exactly the same spot the whole time. When I let go, nothing moved.

The maths was right. As far as the numbers could tell, the corner did exactly what it was supposed to.

So I decided that what was wrong was the feeling of it. The note I wrote that day says the timer is small, so 75 points is 38% bigger in one move, and on a Retina screen that's 152 more pixels. One to one is accurate, and too fast.

I changed the rule again. The size now follows only how far you move down, and the window stays perfectly square. Then I added a number to slow it down. First a half, then a quarter. At a quarter, dragging down 100 points makes the timer 25 points bigger.

Here's every value I tried in those two days.

![Every growth rate tried between August 18 and 19]({img}/gains.png "Only two of these were committed. The rest were tried by hand and thrown away.")

A quarter, then 0.4, then 0.45, then 0.6. At 0.6 it still felt like the window wasn't keeping up. On the afternoon of August 19 I set it back to 1.0, where it had started.

The note on that commit explains it with Retina screens again, which made it sound more technical than it was. The simple version is that the pointer is the only ruler your eye has. At any number other than one, the corner and the pointer drift apart, and the longer you drag, the further.

![The same diagonal drag at three growth rates]({img}/follow.gif "The same diagonal drag at 0.25, 0.6 and 1. Only at 1 does the corner stay under the pointer.")

None of the slower versions was ever in a release. The next one, 1.0.5, has 1.0.

## Every rule, side by side

While writing this I copied each rule out of the old code and ran them on the same four drags of a 200 point timer.

![Four rules on four drags]({img}/rules.png "Each rule copied from the code of its day. The timer's top-left corner stays still in all of them.")

Two things stand out. On a diagonal drag, every rule but the quarter puts the corner exactly on the pointer. And on these four drags, the rule I ended with is off by exactly as much as the rule I started with, every time. Only the direction is different. The first one grows when you pull sideways. The last one ignores sideways completely.

That's not an accident. A square's corner can only move along one diagonal line. If the pointer isn't on that line, no rule can put the corner under it. The best a rule can do is be predictable about which way it misses. The current one says plainly in the code that sideways movement is ignored on purpose. Height follows how far you pull down, width follows the height, and you can guess what will happen before you do it.

It also has one oddity, and the code admits to it. Drag straight down 100 points, and the corner travels 141.

![Dragging straight down moves the corner along the diagonal]({img}/diagonal.png "The pointer goes straight down. The corner has to go down and out.")

I tried pinning a different corner so this would go away, and put it back. A window that spreads leftwards when you pull its right-hand corner is stranger than a corner that runs a little ahead.

## What the fix actually was

So if the maths had been right since August 12, why did the timer feel like it was running away?

The August 18 commit has a second list, headed "defects fixed", and it's short.

A transparent area on a Mac window is, by default, a place where you can grab the window and move it. My grip was transparent. On a window you can drag by its background, the system could take a press on the grip and treat it as "move the window", either instead of resizing or at the same time. One line now tells the system that the grip is not a handle for moving.

The grip also got bigger. It's drawn as a 13 point mark, but the area that listens for a press was 33 points square. I made it 48.

![The area that resizes, before and after]({img}/grip.png "Everything outside the square moves the window, so missing it by a little moves the whole timer.")

Everything outside that square moves the window. If you aim at the rounded corner and land a couple of points outside, you aren't resizing a slightly wrong amount. You're dragging the entire timer, and its top-left corner, which should never move, comes along with your hand. From where you sit, that looks a lot like a window growing faster than the mouse.

I want to be careful here, because my notes are. The commit calls this the likely cause, not the proven one, and my to-do list from that week says the fix hadn't been checked by hand yet. What I can say is that the logging showed the resize was exact, and this was the one way left for the corner to end up somewhere the maths didn't put it.

The release notes for 1.0.5 say the window now grows in step with your hand. They also say the grip is easier to catch, and that the whole window gets pulled along less often when you just miss it. That second sentence is the one I'd keep.

## A month later

The corner came back to bite me once more. On September 18, with macOS 27, the timer couldn't be moved at all. Moving it had relied on the system deciding which parts of the window were draggable, and the new system decided differently.

So now the app moves the window itself. I tried handing the drag to the system in two other ways first. With one of them, if you let go of the mouse too early, the window kept following the pointer after you'd let go. With the other, it lagged behind by the distance it waits before deciding you mean to drag. A third attempt, covering the whole timer with an invisible layer that caught every press, swallowed the presses meant for the grip, and resizing stopped working.

The version that stayed listens for the drag on the timer itself and works out the position from the pointer's place on the screen, the same way the grip does. Both of them now use the same ruler, which is where all of this should have started.

## Today

Pull the corner down and to the right, and it stays under your pointer. Pull it straight down, and it runs a little ahead. Miss the corner, and the whole timer moves, because the rest of the window is there for moving.

You can also skip the grip entirely. Since 1.0.5 the timer has three fixed sizes, S, M and L, at 200, 300 and 420 points.

[StickyPresenter is on the App Store]({app}), and two timers are free. If the corner ever gets away from you, I'd like to know which way you were pulling.
