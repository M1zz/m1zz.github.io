---
title: Eighteen crashes and a ring that wouldn't stop breathing
description: A language app kept getting killed by the iPhone's watchdog. The cause was a pale circle that grows and shrinks while someone talks, and it took six weeks to be sure.
date: 2027-04-08
app: Malmun
page: IndonesianSmallTalk
store: 6764088776
tag: malmun
image: https://m1zz.github.io/IndonesianSmallTalk/img/en/og.jpg
---
When an iPhone kills an app for not answering in time, it leaves a code in the crash report: 0x8BADF00D. Engineers read it as "ate bad food". It means the system asked the app to do something, the app didn't answer within a few seconds, and the system stopped waiting.

Eighteen of the crash reports for one version of my app had that code. The thing that ate the bad food was a soft circle, about the size of a coin, that breathes in and out while someone is speaking.

[Malmun]({app}) is an iPhone app for practising small talk in another language. One way to practise is out loud. The app plays the other person's line, then listens to you answer, and moves the conversation along depending on what you said. In the middle of that screen is a speaker icon, and behind it a pale ring that slowly grows and shrinks while the other person is talking and while you're being recorded. It's there so you know when the app is talking and when it's listening.

![The ring behind the speaker icon, before and after the fix, through one turn of a conversation]({img}/ring.gif "A drawing of the rule, not a screen recording. Left, the ring before November 15. Right, the ring now.")

## October 29: twenty reports, one answer

Version 1.0.4 went out on October 23. Six days later I sat down with the crash reports that had come in for it. My note from that day says 20 reports of 14 new kinds. Nineteen were the watchdog. One was something else.

The one was easy. If the phone couldn't open the microphone at that moment, the app asked for it anyway and fell over. I fixed it that day, and the fix shipped in the next version, 1.0.6.

The nineteen were not easy. A crash report is a list of what the app was doing at the moment it died, but it's written in memory addresses, not names. To turn the addresses back into function names you need a matching file that is made when the app is built. Without that, most of the list is numbers.

The commit from that day ends: "Watchdog cases: cause not confirmed. Left in the to-do list." The to-do list says a little more. The only clue that pointed into my own code was the voice practice screen, in the middle of redrawing itself. The next item was a plan: leave the voice practice screen open for a long time on a real phone, send the app to the background and bring it back, and see if it happens.

![What happened when, from October to December]({img}/timeline.png "Dates from the commits and the to-do note.")

## How a circle stops an app

"In the middle of redrawing" turned out to be the whole story. I found it on November 15.

SwiftUI, the framework the screen is built with, lets you say "animate this, and repeat forever". The ring was set up like that. When the phase of the conversation changed to someone talking, the app set the ring's size to 1.15, with a forever animation, and the ring started breathing between normal size and 1.15.

To stop it, the app set the size back to 1.0. That looks like it should work. It doesn't. An animation that has been told to repeat forever does just that. Putting the size back didn't cancel it, so the ring kept going, and every step of it asked the screen to draw itself again.

![The ring code before and after the fix]({img}/code.png "Shortened from the real change. Before, the size goes back to 1.0. After, the ring itself leaves the screen.")

On its own that costs a little battery. The trouble comes when the system needs the app's attention. Drawing the screen and answering the system both happen on the same line of work, the main thread. When iOS asks an app to wrap up and close, it waits about five seconds for an answer. My app was busy redrawing a ring nobody needed, over and over, and didn't answer in time. So iOS killed it, and wrote down 0x8BADF00D.

The fix was to stop trying to switch the animation off. Now the breathing ring only exists while someone is talking or being recorded. When the phase changes, it's taken off the screen, and the animation goes with it, because there's nothing left to animate. In the other phases a plain, still circle sits in the same place.

The version with that fix was uploaded on November 19, as 1.0.7.

## December 6: reading the reports properly

I believed the fix was right. On November 15 I didn't have proof that the ring was behind all of those reports.

On December 6 I went back with the file that turns addresses into names, the one made when 1.0.4 was built, and read every report again. There were 21 by then, in 14 groups, and every one of them came from 1.0.4.

Eighteen were the watchdog, and their lists now said something readable. The app's own part of each one pointed at the voice practice screen. The other three were all the microphone problem from October 29, already fixed in 1.0.6. Nothing in the pile was new.

![The same crash reports, counted on October 29 and on December 6]({img}/split.png)

The numbers don't quite line up with October, and I left them that way. On October 29 I counted 19 watchdog reports and 1 microphone report out of 20. On December 6 it was 18 and 3 out of 21. I can't tell from my notes how the first count was made, only that the second one was made with names instead of numbers.

## Two more while I was there

Reading the reports with names made me look at the code that runs first, when the app opens, with the same question: what here could hold the main thread?

One thing could. When the app started, it set up its link to iCloud straight away, on the main thread, before you had done anything that needed iCloud. The same spot had caused a watchdog crash at launch in another app of mine. Malmun had no reports of it, but now the link is only made the first time the app actually needs iCloud.

The second was smaller. Deleting a line from a conversation picked out part of a list by position. If the list had become shorter in the meantime, the position could point past the end. It now takes only what's really there.

## A stall that wasn't a crash

A watchdog crash is the worst case of an app being stuck. There's a milder case too: the app stops responding for a moment and then carries on. Nobody gets a crash report. You just feel the app catch.

On November 27 I found Malmun had been doing that for 24 seconds in an hour of use. Again the main thread, and again something that was done far too often.

To read a sentence out loud, the app picks the best voice on the phone for that language. To pick it, it asked the phone for every voice installed, a heavy question, and made a full list. It did that each time it read anything. In Commute Mode, the part of the app you use in the car, a sentence can be read three or four times. The home screen did it too, every time one card on it was drawn.

![How often the app asked for the full list of voices during one scene in Commute Mode]({img}/voices.png "Counted from the code: each spoken line, plus the scene title.")

Now the app picks once per language and remembers the choice. If you download or delete a voice, the phone says so, and only then does it pick again.

## What's left of the ring

The ring is still there. Open a conversation in voice practice and it breathes while the other person speaks and while you answer. If you've turned on Reduce Motion in the iPhone's settings, it doesn't move at all.

I still don't know how to make the crash happen on purpose. The reports told me where it was, not what someone was doing when it happened. The plan in the to-do list, leaving the screen open on a real phone and going in and out of the app, never got its tick. The December reading is what settled it instead.

[Malmun is on the App Store]({app}). Go through a conversation out loud, and when you finish your sentence, the ring goes still.
