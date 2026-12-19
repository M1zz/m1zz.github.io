---
title: My pause button could stop somebody else's timer
description: I built a phone remote so a presenter never has to touch the Mac. It took one tap in a room with two Macs to show what I'd left out.
date: 2026-12-30
app: StickyPresenter
page: StickyPresenter
store: 6778457299
tag: stickypresenter
image: https://m1zz.github.io/StickyPresenter/img/en/01-sticky-notes.jpg
---
Two people are giving talks in the same building, on the same Wi-Fi. Both have my timer running on their Macs. One of them looks at her phone to see how long she has left, and it says nine minutes. Then it says three and a half. Then nine again. She presses pause, and in the next room somebody else's timer stops.

That's what the first version of my remote would do. It worked perfectly as long as there was only one Mac around.

[StickyPresenter]({app}) is a Mac app for people who give talks. It keeps your notes and a countdown floating above your slides, even when Keynote fills the screen. The phone part came later, for a plain reason. A timer on the Mac is on the one machine you can't walk over to in the middle of a sentence.

This is about trying to keep the presenter's hands off that Mac, and about how often my fix for one thing sent them back to it.

## A remote that trusted everybody

I committed the remote on August 19, 2026. The phone looks for a Mac running the app on the same network, connects, and shows the timer. You can start it, pause it, and add or take away 30 seconds.

![The floating Mac timer and the iPhone remote]({img}/remote.png "Real screens from the two apps, taken separately, so the times don't match.")

Wi-Fi in a full room loses things, so I had to decide what happens when a message goes missing. The two directions got different answers. The Mac sends the whole state of every timer once a second and doesn't check whether it arrived. If one is lost, the next one covers for it a second later. A button press has nothing coming behind it to cover for it, so that one is sent in a way that insists on arriving.

I also had to decide who was allowed to connect. When a device asks to join, the usual thing is a window on the Mac with an Accept button. I left it out on purpose. A window that pops up just before your talk, over your slides, and needs a click on the Mac is the very thing the remote was meant to save you from. So the Mac said yes to everyone, and I wrote that down as a convenience.

## Off the slide, and off the screen

Six days later I dealt with the other reason to run back to the lectern. A timer that floats above your slides will, sooner or later, float above the number you came to show.

The phone now draws a small map of your Mac's screens with the timer on it as a little blue block. Drag the block and the real window moves. People who present often have two screens, a laptop and a projector, so the map shows both, and you can drag the timer across from one to the other.

The map had a trap in it. To let the timer cross over, I measure positions on one big rectangle that wraps around all the screens. If the screens are different sizes, that rectangle has an empty corner where there's no screen. Keep the timer inside the rectangle, and you can still drop it in that corner, where nobody can see it. Then you have to go to the Mac to look for it.

![A finger drags the timer into the empty corner, under two rules]({img}/corner.gif "Both rules, run on a laptop next to a larger display. The orange dot is the finger and the square is the timer.")

So the rule is to find the screen under your finger, or the nearest one if there isn't any, and keep the whole window inside that. I ran both rules for this article on the two screens in the drawing, trying 441 evenly spaced spots. With the rectangle rule the timer vanishes at 49 of them and gets cut off at another 23. With the screen rule you can see all of it, every time.

The phone does the same sum as the Mac, so the block under your finger stops exactly where the window will. It doesn't wait for the Mac to confirm before it moves, either. If the Mac still disagrees after about half a second, the Mac wins.

## Whose timer is it

That left the next room.

The phone asked every Mac it found to connect, and every Mac said yes. With two of them connected, both sent their state every second, and the phone drew whichever had come in last. Your timer, theirs, yours, theirs.

A tap goes to the timer that's on the screen at that moment. With the display flipping like that, whether you paused your own clock or a stranger's came down to which half of the second your thumb landed in. And if you started a new five-minute timer, it started on both Macs.

![Two Macs and one phone, before and after pairing]({img}/two-macs.gif "The August rule and the September rule on the same two Macs, with the same tap. A drawing, run from the code of each version.")

My notes from that week in August say plainly that only devices on the same network can reach this point, as though that settled it. In an office or at a conference, the same network is everyone.

I still didn't want the Accept window. On September 9 I moved the question to the phone. The Mac shows a four-digit code in its menu. The phone lists the Macs it can see, you pick yours, and you type the code. That's the whole ceremony, and you do it once. After that the Mac knows your phone, and opening the remote is enough.

It remembers by an ID that never changes. I couldn't use the computer's name, because names get edited, and a meeting room can easily hold three Macs called "MacBook Pro". Once you're paired, the phone ignores anything that comes from any other Mac.

It cost something. An old remote doesn't know how to send a code, so the new Mac app had to turn it away, and people had to update both apps together. I couldn't see a way to keep the old one working without leaving the door open.

## No reason given

A door that can say no needs to say why, and mine couldn't. When a Mac refuses a phone, the system I use for this has no way to attach a reason. You typed a code, nothing happened, and you were looking at the list again. Was the code wrong? Was the Mac asleep? You'd have to walk over and check.

There was one clue, which was how long it took. A refusal comes back in about a second. If the Mac never got the message, nothing comes back at all, and the phone gives up after 15 seconds. Since October 25 the remote reads that.

![How the remote tells one failure from another]({img}/answers.png "The limits are the ones in the code. Eight seconds separates a refusal from no answer.")

If the no comes quickly and you'd typed a code, the code is wrong. If it comes quickly and you hadn't typed one, the Mac has forgotten this phone. If it comes late, the Mac didn't hear you, and the message tells you to check whether it's asleep, whether you're both on the same Wi-Fi, and whether a VPN is on.

The worst case is when you've told the iPhone not to let the app see the local network. Nothing fails then. The phone simply looks for Macs forever and finds none, with no error. All I can do is count, so after ten seconds with nothing in sight it sends you to a checklist.

While I was in there I found that the right code could fail too. If the phone had gone to sleep and come back, its old dead connection was still sitting on the Mac and got in the way of the new one. Now each phone gets a fresh connection of its own, and the dead one is thrown away with everything attached to it.

## The phone goes to sleep as well

By then the remote was dependable, and it still had a weakness I couldn't fix on the phone. It's in your hand, or your pocket, and the screen goes dark. Soon after that iOS cuts its connection, so the remote lets go of the Mac by itself and finds it again when you open it. That's fine for pressing buttons. For knowing the time, it means waking the phone and looking at it, in front of people.

On November 5 the timer reached the wrist. Your Apple Watch shows the time left, and it taps you when there are five minutes to go, when there's one, and at the end.

I could have passed along the number of seconds left, the way the Mac does with the phone. But that number is out of date as soon as it's sent, and the watch would have gone blank or wrong the moment the phone fell asleep. So the phone sends the time of day when your talk ends. The watch works out the rest and sets its own three alarms.

![A 15-minute talk on the Mac, the phone and the watch]({img}/wrist.png "A made-up talk, run through the rules in the code. The watch on the right is a real screen.")

In the drawing, you add 30 seconds at minute four, and the phone falls asleep at minute six. It has heard from the Mac 360 times by then, and it has told the watch three things: when you started, when you added time, and that it's leaving. The taps still come at the right moments, half a minute later than first planned.

The watch can also press the buttons, with a turn of its crown for 30 seconds more or less, but only while the phone is connected to the Mac. When it isn't, the buttons go away. I could have kept the press and delivered it later. Then a pause you'd given up on would arrive three minutes on and stop the clock while you were talking, which is worse than a button that isn't there.

There's one thing it can't know. If someone changes the timer on the Mac itself while your phone is asleep, your wrist goes on believing the old ending until you open the remote again.

## What you do now

You type four digits once. On the day, you open the remote, start the timer, and talk. When you feel a tap, you have five minutes.

On the Mac, five notes, two timers and the teleprompter are free. You can use the remote's buttons for three talks before they need the Pro plan, and dragging the window and the watch are part of Pro too. [StickyPresenter is on the App Store]({app}), with the Mac app and the iPhone remote on the same page. If there's another speaker down the hall who uses it, the two of you won't notice each other.
