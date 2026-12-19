---
title: The Settings screen needed 744 KB of stack
description: One tab of my leave tracker crashed on every tap. My first fix was confident and wrong. The second came after I measured where the memory went.
date: 2027-02-02
app: Goldweek
page: Goldweek
store: 6755983135
tag: goldweek
image: https://m1zz.github.io/Goldweek/img/en/og.jpg
---
An iPhone gives the main part of an app one megabyte of scratch space, called the stack. It's where a piece of code keeps the things it's holding while it works. On November 4 I built a version of my app whose Settings screen asked for 744 kilobytes of that megabyte in one go, before it had drawn a single row.

Tapping the Settings tab closed the app. It did that every time.

I make [Goldweek]({app}), an iPhone app that keeps count of your days off and finds where one of them will stretch a public holiday the furthest. Settings is where you tell it your country, how many days you get and which days you work. You can't do much with the app if that tab won't open.

![Twenty-nine steps piling copies of the settings form onto a one megabyte stack, then the same steps with the form wrapped]({img}/pile.gif "An illustration of what the measurement showed. The numbers are real, the tidy blocks are mine.")

## It opened fine on my desk

Version 2.4.2 was built at eight in the morning on November 4. It added two things to Settings: leave that builds up a little with every payday, and a leave year that can start on any day of the month.

In the simulator, Settings opened. The simulator is a copy of an iPhone that runs on a Mac. It's a Mac program, and it wasn't holding the main thread to a phone's one megabyte. A screen that needs three quarters of a megabyte opens there without complaint.

The crash reports that came back from real phones all said the same thing. They came from eight different models, all of them from that one build, and the crash was on iOS 27.1. Every report stopped in the same spot, inside the code that builds the Settings screen.

## A confident first answer

The reports named the exact instruction where the app died. It was a piece of Swift's own machinery, the part that assembles the description of a type the first time it's needed.

That fitted a story I already half believed. The Settings screen was one form, and the form was 1,165 lines long. In SwiftUI, a screen's type is built out of everything inside it, so a form with a hundred rows has a type like a sentence with a hundred clauses. Mine had been getting longer all autumn. It seemed obvious that the runtime had choked while assembling it.

So at 7:39 that evening I committed the cure for that. I cut the form into nine groups of sections, each built separately, so that no single type would be enormous. I moved more than a thousand lines and changed none of them. I wrote a comment above the new code explaining that one big form makes the type too large. I wrote the line for the release notes.

On iOS 27.1 it still died, in the same place.

I had read where the app fell over and taken that as the reason it fell. Those are different things. If you run out of room, you run out at whatever you happened to be doing with the last of it.

## Making the simulator as cramped as a phone

What I still hadn't done was see the crash myself. The difference between my desk and a phone turned out to be the stack. I set the simulator's main thread to one megabyte, the same as a real phone, opened Settings, and the app died on my desk for the first time.

That's worth more than any theory. A crash you can cause on demand is one you can measure.

A debugger can pause a program and list every step it's in the middle of. Each of those steps is called a frame, and each frame has a size, which is how much stack it's using. I went down the list and looked at the sizes. One of them was 744 KB.

![One frame using 744 KB of a 1 MB stack before the fix, and Settings opening inside 512 KB after]({img}/stack.png "The second bar is a test, not a measurement of use: I cut the stack to half and it still opened.")

The frame belonged to the code that puts the Settings screen together. It left 280 KB for everything else the app was in the middle of at that moment, and that wasn't enough.

## Twenty kilobytes, a few dozen times

The form itself wasn't 744 KB. As a value, the thing the code passes around to describe that screen, it was about 20 KB. That's large for such a value, but it's nowhere near the limit.

The trouble was what came after it. In SwiftUI you attach behaviour to a screen by adding lines beneath it. One line says to show this sheet when a switch is on. Another says to show this alert, and another to save the profile when a field changes. Each of those lines takes the screen so far and hands back a new one with the extra behaviour on top.

Settings had 29 of them. Eleven were sheets, six were alerts and eight watched for changes. And at each step, the 20 KB description was set down on the stack again, a fresh copy for the next line to pick up.

I went back through the releases to count them for this article.

![The number of steps attached to the settings form in four releases: 23, 24, 25 and 29]({img}/chain.png "Each block is one sheet, alert or change handler attached to the form.")

Nothing dramatic happened in 2.4.2. The form grew by about a hundred lines and the pile got four steps taller, which is how every release had gone. I don't know how close the earlier ones were, because I only measured the last one. But there was no single bad change to find. I'd been walking towards the edge a step at a time, and each step was a feature somebody could use.

That also explains why cutting the form into nine pieces did nothing. I'd changed how the description was built, and it was still 20 KB when it was done. The 29 steps still copied it.

## One wrapper

The fix is a single word of code around the form.

Swift has a plain box you can put any screen into. From the outside, the box is always the same small size, because it doesn't hold the screen, only a note of where the screen is kept. Put the form in the box before the 29 lines, and each line copies that note. The form is still 20 KB. It just stays in one place.

With that in, Settings opened on iOS 27.1 with a one megabyte stack. I cut the stack to 512 KB to see how much room there was, and it opened again.

The same commit undid my first fix. It hadn't done any harm, but it had moved a thousand lines for a reason that turned out to be false, and I didn't want the next person reading that file to believe the comment. The next person is me. That was at 9:35 pm, less than two hours after the wrong answer.

## Shipping the fix by itself

A new build was made sixteen minutes later. Then I did something I'd normally call harmless.

![Seven entries from the commit log between November 4 and November 6]({img}/timeline.png "Times are from the commits.")

At eleven that night I went back to the feature I'd been in the middle of, a way to start your leave balance from a date and a figure on your company's records. I committed it half done, onto the same line of work the release is built from. It touched the Settings screen too.

Two hours later I took it out again. The note I left says what I wanted: this release carries the Settings fix and nothing more. The feature went to a branch of its own to wait. A second build of 2.4.3 followed nine minutes after that, at 1:09 in the morning.

Having just shipped a crash made out of small additions to one screen, adding to that screen in the release meant to fix it was the wrong night for it.

## A month of the same crash

On December 6 I went through every crash report the app had collected. The Settings crash was still coming in. Some reports were filed under 2.4.3 and some under 2.4.4, both versions that had the fix.

Had the wrapper not worked on some phones?

Every app build carries an identifier, a long code that belongs to that exact compiled program and no other. The reports include it. I checked, and every one of those reports, whatever version number sat at the top, had the identifier of 2.4.2. They were the same crash from the same build, delivered late, after the phone had already updated. A second pass the next day came out the same way.

It's a small thing, but I'm glad I looked at the code and not the label. The label would have sent me hunting for a second bug in a screen that was working.

## What Settings looks like now

The big form is gone. The first page of Settings is a short list that leads to inner pages, and the part of the code that draws it is 118 lines where there used to be 1,165. Each inner page goes into the same kind of box, with a note beside it that points back at 2.4.2.

![The first page of Goldweek's settings today, a short list leading to inner pages]({img}/app.png "From today's app.")

Moving things into inner pages turned up one more fault in that pile of sheets and alerts. A confirmation asked for from an inner page, such as the one before wiping your leave records, didn't appear at all, because it was attached to the first page and the first page wasn't on screen. On December 15 those moved to a place that's always there.

The test I'd have wanted in November is easy to describe. Open every screen once with a phone's stack, not a Mac's. I didn't have it then, and what I had instead was a tidy explanation.

[Goldweek is free to download]({app}), and keeping track of your leave costs nothing. The comment above the box is three lines long. It gives the size of the form, the size of the pile and the size of the stack, in that order, so that whoever adds the thirtieth line knows what they're standing on.
