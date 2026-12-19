---
title: Which side is the trailing edge now?
description: An app that teaches screen layout is full of sentences about left and right. Translating it into Arabic meant deciding which of them should flip, and which must never move.
date: 2027-04-01
app: App Design Lab
page: HigGym/app
store: 6808132576
tag: app-design-lab
image: https://m1zz.github.io/HigGym/app/img/en/og.jpg
---
In the first lesson of my app, one card says it plainly: "The most frequent task on this screen goes at the far right of the bottom." In Arabic, that sentence says the far left. Another lesson explains that the middle of the right edge is where your right thumb rests. In Arabic, that one still says right.

Both are correct, and they're correct for different reasons. Working out which was which is the part of the Arabic translation I want to write about.

[App Design Lab]({app}) is an iPhone app for learning interface design by using screens rather than reading about them. Each lesson hands you a small app with something wrong in it, lets you try it, and then shows you what was wrong and why. Almost everything it teaches is about where things go: top or bottom, near the thumb or out of reach, leading edge or trailing edge.

![The fixed version of lesson 1 in English and in Arabic]({img}/mirror.png "Real screenshots of the same lesson. In Arabic, the Edit button and the new-note button have moved to the other side.")

## A lesson about sides, in a language that reads from the other side

On November 22, at 13:31, Arabic went into the app. That one commit filled in 3,712 strings, with counts spelled out in the six plural forms Arabic has, and turned the whole interface around so it reads from right to left.

Turning the interface around is the easy part. iOS does most of it for you if the app is built in the usual way. It knows Arabic reads from the right, so it puts the back button on the right, the title on the right, and the buttons that sit at the end of a line on the left.

The hard part was that this app doesn't only have an interface. It has lessons, and the lessons are made of sentences like "a single action capsule at the top right (trailing)". On an Arabic iPhone, the trailing edge is on the left. A lesson that says "top right" while the screen next to it shows the button at the top left is teaching the wrong thing, in the most confusing way possible.

So the sentences about where something is on screen moved with the screen. "The top right (trailing)" became the top left. "The far right of the bottom" became the far left of the bottom. The sample note in the "What I wrote" card now complains about stretching a thumb to the top left of the screen.

![The explanation cards of lesson 1, in English and Arabic]({img}/reason.png "The \"Decisions this app made\" card says far right in English and far left in Arabic.")

And the phones drawn inside the lessons were mirrored too. Those little screens are built from a description that says things like "this button sits so many points from the right edge". In Arabic the app now reads "right" as "the trailing side" and pushes it the other way, so the drawing matches the sentence beside it.

## The thumb doesn't move

Then there are the sentences about hands.

"The middle of the right edge is where the right thumb reaches most comfortably." That's in a lesson about a video editor with a toolbar in the middle of its right edge, and the whole point of the lesson is what your thumb covers when it rests there.

An Arabic reader holding a phone in their right hand has their thumb on the right, same as anyone else. Mirroring the screen doesn't mirror the hand. So the commit made a rule, written in one line: sentences about position on screen move to the side that's actually visible, sentences about thumbs and hands stay as they are.

![A phone drawn left to right and right to left]({img}/flip.gif "A drawing of the rule, not the app. The buttons swap sides, the code panel doesn't, and neither does the thumb.")

That rule leaves something on the table, and the animation shows it. In Arabic, the new-note button in lesson 1 ends up at the bottom left, and a right thumb is still on the right. The lesson text says it's where the thumb is closer. Whether a right-handed Arabic reader feels that, I don't know, and nothing in my notes says I checked. One of the app's own reference entries has warned about exactly this since July: leading becomes the right side in right-to-left languages, and if a tool truly needs to be on the physical left, double-check your intent.

## What must never flip

Some things are wrong if they turn around at all.

Code is one. The lessons show short pieces of Swift in a dark panel, and code reads left to right in every language. So the panel is pinned to left to right, whatever the rest of the screen is doing.

That wasn't quite enough. When a line of code starts with a comment in Arabic, the phone looks at the first real letter, sees Arabic, and decides the whole line runs right to left. The two slashes that start the comment end up on the far right. So each line in the panel now begins with an invisible mark that says "this line runs left to right". It's only added for display. The code you copy is exactly what was written.

The font was another. Code panels use a fixed-width font, where every letter takes the same space. The fixed-width font the app uses has no Arabic letters in it, so Arabic text set in it falls apart. In Arabic, those places now use the normal system font.

The trickiest were the pieces of code inside ordinary sentences. A lesson says something like "move it to the bottom bar (.bottomBar)". In an Arabic sentence, the phone has to decide which way the dot and the brackets belong. Left to itself, it decides wrong.

![An Arabic sentence with a code name, and a line of code with an Arabic comment, with and without the fix]({img}/bidi.png "Drawn by the Mac's own text layout. The sentence is shortened from the lesson text and the comment line is made up for the example.")

The fix is to fence the code name off: an invisible mark before it and one after, which tell the phone to lay out what's inside on its own terms and not let it mix with the sentence around it. Well over a hundred Arabic lesson sentences carry those marks now.

Arrows in the interface went the opposite way. Back, next and "open this" arrows used to point at fixed sides. They were changed to the kind of arrow that follows the reading direction, so "next" points left in Arabic.

## Numbers and the calendar

Arabic-speaking regions don't all write numbers the same way. On a phone set to Saudi Arabia, the system can write numbers in Arabic-Indic digits, ١٢٣, while the lesson text uses 123. Both would end up on one screen. Dates in that region can come out in the Hijri calendar.

For Arabic, the app now uses the digits 0 to 9 and the Gregorian calendar everywhere. Other languages keep whatever the phone is set to.

![What changes in Arabic and what doesn't]({img}/rules.png "The decisions from the commit of November 22, in one place.")

## The Mac didn't hear about it

App Design Lab also runs on the Mac. At 14:02, half an hour after Arabic went in, a fix for the Mac followed. It had been drawing lessons and the library from the left.

On the Mac, the right-to-left setting I gave the main window didn't reach the sheets and full-screen views that open on top of it. Each one started fresh, left to right. The fix was not clever. Every screen that the app presents now gets the Arabic layout applied to it directly. Other languages are untouched.

The release note for that version is three lines long in every language: you can learn in Arabic now, screens start from the right in Arabic, and on the Mac the examples keep the shape of an iPhone.

## Still a lesson about sides

The rules came out of one afternoon of commits, and the commit message holds all of them. What it doesn't hold is anyone who reads Arabic telling me the lessons make sense. That's the part I'd most like to hear about.

[App Design Lab]({app}) has 25 languages now, and the first three lessons are free in all of them. If you read Arabic, start with lesson 1 and tell me whether the bottom left is where your thumb wants to go.
