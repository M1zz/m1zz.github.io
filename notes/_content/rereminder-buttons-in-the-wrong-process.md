---
title: I fixed the lock screen buttons for the wrong process
description: The pause and stop buttons on my timer's lock screen did nothing. I explained why, built a workaround and tested it. Six days later they still did nothing.
date: 2027-02-01
app: Rereminder
page: Rereminder
store: 6752551268
tag: rereminder
image: https://m1zz.github.io/Rereminder/img/en/og.jpg
---
Your phone is face up on the lectern, locked. The timer shows on the lock screen with two round buttons next to it. Someone asks a question that isn't part of your thirty minutes, so you reach over and press pause. The numbers keep going down.

Until August 22 that's what my timer did. The buttons were drawn, and none of them was connected to anything.

The app is [Rereminder]({app}), a timer that rings before the end as well as at the end. While it runs, iOS shows it on the lock screen and in the Dynamic Island at the top of the phone. Apple calls that a Live Activity. This is about its three buttons: pause, resume and stop. I repaired them once for a reason that turned out to be backwards, and then once more.

![Pressing pause before and after the fix]({img}/press.gif "The system looks for the button's code inside the app. Until August 22 there was none there to find.")

## Five things wrong in one place

On August 16 I worked through the Live Activity and found five faults stacked on top of each other.

You couldn't get rid of it. The app kept its handle on the activity in memory, so once the app had been closed, it had no way to end what it had started. Every time you quit and reopened the app, a second copy appeared, and then a third. The description of the activity existed in two files that had to match exactly, and nothing kept them matching.

And the buttons did nothing.

I fixed the first two by asking the system which activities exist and no longer trusting the app's memory. The buttons needed an explanation first.

## A tidy explanation

Here is the one I wrote down.

The lock screen isn't drawn by the app. It's drawn by a small separate program that ships inside the app, the same kind that draws home screen widgets. I'll call it the widget. The app and the widget are different processes, which means they can't see each other's memory or hear each other's internal messages.

My buttons, when pressed, sent an internal message that said "pause the timer". I reasoned that the button's code runs in the widget, since that's where the button is. A message sent inside the widget never reaches the app, so nothing happens. It fitted everything I could see.

So I built a way across. The app and the widget share a small storage area. When a button was pressed, its code would leave a note there, something like "stop, pressed at 14:02". The app would read the note the next time it came forward. I added an expiry of ten minutes, because a stop you pressed yesterday mustn't end the timer you start today. I made the lock screen change on the spot too, so the button wouldn't look dead while the note waited.

I wrote seven tests for the notes. They checked that a note is delivered once, that the newest one wins and that an old one is dropped. All of them passed. I put the explanation in a comment at the top of the file and in my project notes, with a warning sign next to it.

![What I believed on August 16 and what was true]({img}/belief.png)

## Six days later

On August 22 the buttons still did nothing.

Apple's documentation for that kind of button has a sentence about exactly this: "the system runs the app intent in the app's process. Make sure to add your custom app intent to your app target."

It was the opposite of what I'd written. The button is drawn by the widget, but when you press it, the system goes to the app and runs the button's code there. In my project that code sat in a folder that was only built into the widget. The app didn't contain it. So the system went to the app, asked for the code and found nothing to run.

That also meant my way across had never been used. The note-leaving was part of the button's code, and the button's code never ran anywhere. For six days there was a tested, documented fix in the app for a problem it didn't have, and it hadn't executed once.

The tests had passed because they tested the notes. They wrote one and read it back, and that part worked. No test had pressed the button.

![Three dates in August]({img}/days.png "Times are from the commit log.")

## Where to look

The repair was almost nothing. I moved the three buttons' code to a folder both programs share, and added one line to the project so that the widget builds that file too. The app gets it by default. When both have it, the system uses the app's copy.

What I value more is that I found a way to check. When Xcode builds an app, it writes a list of every action the app offers to the system. The widget gets its own list. Before the fix, the widget's list had Pause, Resume and Stop, and the app's list had none of them. No theory about processes was needed to read that. One list had three names in it and the other had none.

![The buttons listed in the widget and in the app, before the fix and in a recent build]({img}/list.png "For the bottom row I searched the two lists in a build made on December 18.")

I wrote that check into the project notes as something that takes thirty seconds. It's the first thing to do if the buttons ever go quiet again.

I should be exact about what I verified that day. The commit says the builds passed, the app's list contained the three names and the tests passed. Then it says that the real tap couldn't be confirmed, because the automation I use for the simulator can't press a lock screen button. I'd rather quote that than tidy it up.

## What was worth keeping

The notes turned out to be useful after all, though not for the job I built them for.

When you press a button on the lock screen and the app isn't on screen, the system wakes the app in the background to run the code. The app is alive at that moment, but it hasn't built its timer screen yet, and that's the part that knows how to pause. The internal message goes out and nobody is listening.

So the button's code still leaves a note first and sends the message second. If something was listening, it handles the press and deletes the note. The button's code then looks to see whether the note is gone. If it is, the app has dealt with it and the lock screen already shows the truth. If the note is still there, the code changes the lock screen itself and leaves the note for later.

![What a press on stop does, depending on the state of the app]({img}/note.png "The ten-minute rule is the one from August 16. The rows come from the current code.")

The second row of that picture took until November. If the app had been closed completely and you pressed stop, the card left the lock screen and looked finished. But the alerts the app had scheduled for the end of the timer were still scheduled, and they rang on time, for a timer you'd stopped. If you didn't open the app within ten minutes, the note expired too. On November 25 the stop button learned to cancel those alerts itself and to wait until that's done.

## Eight minutes

The day after, I changed two more things on the card.

The lock screen used its own green, orange and red, in square buttons, while the app used the colour theme you'd picked and round buttons. If you looked from one to the other, it seemed like two different apps. Now the card takes its colours from the app.

The other was the number. In large type on the lock screen, the time left read "8 minutes". iOS had swapped the countdown for a phrase, and the seconds had gone. The compact view in the Dynamic Island showed the same timer as "9:10" at the same moment. I changed how the card asks for the time, and it should now be minutes and seconds everywhere.

![The large number on the lock screen before and after]({img}/minutes.png)

I say "should" because that commit ends the same way as the one before. I checked the colours in a screenshot. The simulator became unreliable before I could look at the new countdown on screen.

## One more of the same

On December 2, while clearing out unused code, I deleted a fourth button action. It was meant to open the app from an alarm, and it had the same fault the other three once had. It was built into the widget only, so it had never worked.

The fix on August 22 also corrected three comments in the code. Each of them said the buttons run in the widget. I had written the newest of the three myself, six days earlier, to explain the workaround.

[Rereminder]({app}) is free to download. Start a timer, lock the phone and press pause. If the numbers keep going down, I'd like to hear about it.
