---
title: The line is the part you keep
description: A flipbook app where children trace a video and the video disappears. Then the app itself had to lose its undo button and its pages.
date: 2027-01-30
app: Palang Book
page: RotoscopeIPad
store: 6789852144
tag: palangbook
image: https://m1zz.github.io/RotoscopeIPad/img/en/og.jpg
---
Say you have a video that's 13,000 frames long. That's a bit over seven minutes. A child opens it, finds a good part, traces 20 pictures and loses interest.

There are two ways to play that back. One is seven minutes of video with a scribble flashing by in the middle. The other is a film of 20 drawings, on white paper, lasting under three seconds. I put that exact example in my notes on July 11, when I chose the second one.

[Palang Book]({app}) is a drawing app for children aged about four to seven. The grown-up word for what it does is rotoscoping, which means tracing a moving picture one frame at a time. You trace a page, go to the next, trace that, and press play. Then whatever you were tracing goes away, and your own lines get up and move.

![A bunny traced page by page, then playing with the guide gone]({img}/trace.gif "The app's own bunny guide. The shaky orange lines come from the script that makes my sample drawings, not from a real child.")

## What the first plan threw away

The notes that came with the very first version describe a different app.

They describe a tool for people who edit video. You draw around something, frame by frame, and the app cuts it out. There's a polygon tool. There's a button to copy the outline from the frame before, called the core accelerator. Out comes a professional video file with a transparent background, ready to lay over something else.

By the time I saved that first version, on July 8, the screen was already for children. The buttons had no words on them, and there were big dots of colour. But the instructions next to it hadn't caught up.

![The same traced outline used two ways]({img}/line.png "A drawing of the two ideas. The outline is the same in both.")

I like having the two side by side, because the work is identical. In both you follow the edge of something with your finger, over and over. In the first one the line is scaffolding. It tells the computer where to cut, and then it's gone, and you keep the video. In the second you throw away the video and keep the scaffolding.

Three days later the app got pictures to trace for anyone without a video. There are ten sets of 20 pages each, with a ball, a bunny, a fish, a rocket and so on. They're drawn in a soft grey blue, the way animators used blue pencil for lines that weren't meant to be seen in the end. And they aren't. When you press play, they're gone.

## Fewer pages than you'd think

A video has about 30 pictures a second. Nobody who's five is going to draw 30 pictures for a second of anything.

So the app deals them out, about eight to a second. From an ordinary video it uses every fourth frame and never mentions the other three. Animators do this too. They call it shooting on threes, or fours.

![3,250 pages from a long video, 20 of them drawn]({img}/pages.png "Worked out with the app's own rule for a video at 30 frames a second. Each grey square is a page that could have been drawn.")

That still leaves 3,250 pages in the long video, and 20 drawings. If you hide the video, the app collects the pages with something on them, wherever they are, and runs them together. You can start in the middle. You can skip. Nothing you left out counts against you.

To help you get from one page to the next, the last drawing shows through the paper, as it would if you held a real flipbook up to a window. At first it showed through in its own colours. Since December 4 it's a single soft brown, so it can't be mistaken for something you've drawn on this page.

A film that short has one awkward side. You can record your voice over it, and at first the recording stopped when the film did. With 20 drawings, that's time for about one sentence. Since July 20 the film goes round and round while you talk, until you press stop, and when you play it back your voice runs on to the end over as many rounds as it needs.

## Three things that confused them

On November 8, I wrote down three things children had been getting mixed up by. It took one change to deal with them, and the change was mostly deleting.

The first was undo. It was an arrow that curled backwards, in the toolbar, where every drawing app has one. I took it out.

The second was blank paper. It wasn't really paper. It was a book, and each time you pressed the next button it grew another page, up to 600 of them. Someone who just wanted to draw a house could press one arrow and find the house gone. Now blank paper is one sheet. It has no next and no play, and when you save it you get a picture.

The third was stamps. You'd choose the heart, and from then on everything you touched became a heart, until you worked out that you had to choose the brush again. Now you get one heart, and then the brush is back in your hand.

![What changed on November 8, row by row]({img}/removed.png "Two changes, made ten minutes apart.")

Taking away undo had a cost, and I ran into it ten minutes later. The trash can wiped the whole page with one tap, and undo had been the only way back. So the trash turned red, and now it asks first. It can't ask in words. It shows a big blue O and a big red X. Tapping anywhere else means no.

By just after midnight there was a proper answer as well. A page that's been wiped goes into a bin that a grown-up can open, and it can come back from there whole.

## A flipbook app without the flipbook

The last thing I took out that evening was the point of the app.

I put a switch in the settings called Make Moving Pictures. On a new device it was off. What the home screen offered was a white sheet. There was no video button and no bunny to trace. If you were already making flipbooks, nothing changed, because the app checked whether there were any drawings on the device and left the switch on.

![The home screen with moving pictures off and on]({img}/switch.png "A drawing of what's on the home screen in each case. A grown-up can also add pictures to draw over.")

It's an odd thing to do to your own idea. But a comment I left in the code put it plainly: out of the box a kid gets a sketchbook, and flipbooks are a grown-up's call. A white sheet doesn't need explaining. A page that comes before another page, with a ghost on it, does.

In December I decided to leave it on again. The feature the App Store shows first wasn't there when you first installed the app. The switch is still in the settings, behind a small multiplication problem to keep them for the adults, so a grown-up who wants only the white sheet can turn it off.

![Two pages being traced on an iPad]({img}/app.png "Palang Book on an iPad today, with moving pictures on.")

## What's left over

You can trace three of the ten sets for free, keep three pieces of work, bring in one video and record 15 seconds of your voice to go with them. One payment opens the rest. Every saved drawing stays on the home screen, and the film goes into Photos like any other video.

I went back to those first instructions while I was writing this. The part of the code that cuts a shape out of a video is still in there. No button leads to it. What people get from [Palang Book]({app}) is the part that the first plan would have thrown away: an uneven line, a little different every time, that was only supposed to show where to cut.
