---
title: The reviewer couldn't find the button, and neither could anyone else
description: App Review rejected my sight-singing app because it couldn't find the in-app purchases. The first fix was real. The second cause had been sitting in plain grey since summer.
date: 2027-04-10
app: StaffSinger
page: StaffSinger
store: 6779262832
tag: staffsinger
image: https://m1zz.github.io/StaffSinger/img/en/og.jpg
---
On November 14 I wrote a short reply to App Review. It explained, in three numbered steps with three pictures, how to get from the first screen of my app to the screen where you can pay for it. Two days later I rewrote it from the top, and this time it began with "You were right".

Between those two replies I learned that the screen I'd been describing had rows nobody could tap. Not the reviewer, and not anyone else who'd opened it since the summer.

[StaffSinger]({app}) is a small iPhone and iPad app for reading music you've never heard. You put two bars of notes in, and it plays them back so you can sing along. On November 6 it got a paid tier for the first time, StaffSinger Pro. Writing notes and listening stayed free. Solfège dictation, pasting music as text and reading notes from a photo each gave you three tries, and then asked you to upgrade. The update went to review with all of that inside.

## Rejected for something I couldn't see

It came back rejected under guideline 2.1(b). In my case that meant the reviewer couldn't find the in-app purchases.

The first cause was easy to spot once I looked from the reviewer's side. The app opens on a clean sheet of music with a row of round buttons at the top. Settings was one of them, but only after you tapped the note-tools button. The thinking had been that settings only matters once you start editing. Pro lived inside settings, below tempo, time signature, clef, key, title and a few more sections. So the path from a fresh launch to the purchase screen took four steps, and the first step was a button that didn't look like it had anything to do with buying.

![The steps from the first screen to the Pro purchase screen, before and after]({img}/taps.png "Counted from the code before and after the November 14 fix.")

The fix on November 14 did three things. Settings became a button that's always on screen. The metronome's quick button, which had been always visible, moved inside the editing tools to keep the row the same length. And Pro, with Restore Purchases, moved to the very top of settings, so it's the first thing you see when the panel opens.

I wrote the reply that morning with three pictures: the main screen, the settings panel, and the purchase screen. The next day I moved the settings button again, to the far right of the top row, where it steps aside only while the piano keyboard is open. I rewrote the first step of the reply to match. The update that had been waiting in review was version 1.0.6, and I'd briefly started calling the next one 1.0.7. I took that back and set the number to 1.0.6 again, so this build could take the place of the one already waiting in review.

![The screenshots that went with the reply]({img}/reply.png "The real pictures from the repository. The first was replaced the next day, after the button moved.")

## The reply I had to rewrite

On November 16 the reviewer came back again. This time the missing purchases were the tips.

Besides Pro, the app has three one-time tips, a way to say thanks without buying anything. They sit behind a row in settings called Support the Developer. In the build under review, version 1.0.6 build 10, that row was grey. So were the rows for sending feedback and for backup. Tapping them did nothing.

The commit that fixed it that evening is short. The panel had no navigation frame around it, so every row that leads to another screen was dead.

![The support rows in the settings panel, before and after the fix]({img}/dead.gif "A drawing of the panel, not a screenshot.")

In SwiftUI, a row that opens another screen needs a navigation container around it to open that screen in. Without one, the row is drawn disabled. It doesn't crash, and nothing on screen says why. It just turns grey and stays there.

The rewritten reply says what happened in one sentence: the Support the Developer row was greyed out because of a bug in the Settings panel, so the tips could not be reached. The note I kept for myself says the same thing more bluntly. It wasn't a product setup problem.

## Three settings screens in one afternoon

The missing frame went back to a single afternoon in June.

From the app's first day, June 7, settings opened as a sheet. In June, StaffSinger ran only in landscape, and a sheet in landscape is short. Its title and its Done button were getting cut off at the top. At 15:16 on June 18 I made it full screen instead, which fixed the cutting off but covered the music completely. You'd change the tempo and not be able to see what you were changing it for.

Fifty-six minutes later, at 16:12, it became a side palette: a panel 360 points wide that slides in from one edge and leaves the staff in view. You can flip it to the left side if you're left-handed, and it remembers.

![The settings screen on June 18, three ways]({img}/june18.png "Drawn from the code at each commit.")

To share the same form between the old sheet and the new palette, I moved the settings rows into their own view. The sheet kept its navigation frame. The palette got a header I drew myself, with a title, the side switch and a close button. It didn't get a navigation frame, and at the time it didn't need one. Every setting in it was a slider, a picker or a switch. Nothing in it opened another screen.

## Dead for how long

That changed on July 22, when a support section went into settings. That's the section the tips and feedback rows belong to.

I can't tell from the history exactly when the first of those rows turned grey. On October 17, though, there's a clear sign that the problem had been seen in a narrower form. That day I added a row that opens a list of planned features, and the commit says: the settings panel is outside the navigation stack, so open it as a sheet from a button under Support. The new row worked. The rows around it stayed grey for another month.

![Where the settings went, June to December]({img}/timeline.png "From the commit history.")

So the reviewer found the purchases missing twice for two different reasons, and both had been there before Pro existed. A settings button hidden behind another button is easy to miss. A row that looks disabled is easy to read as "not available yet". Neither one shows up when you're the person who built the screen and already know where everything is.

## Three weeks later, the same evening

On December 7 the app got a new design, white paper and ink-dark notes, behind a switch you can turn on to try it early. In that design, at 17:11, settings went into a "more" menu at the end of the top row.

At 20:41 the same evening it came back out, as a gear button that's always on screen. The commit gives one reason: Pro and Restore Purchases are inside settings, so it has to be reachable in one tap.

## One tap to settings

Today, in both designs, settings is one tap from the screen the app opens on, and Pro is the first row inside it. The rows that lead somewhere lead somewhere.

[StaffSinger]({app}) is free to write and play two bars of music. If you open settings, scroll to the bottom and tap Support the Developer, it opens now.
