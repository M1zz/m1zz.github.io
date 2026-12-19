---
title: The second ring lasted twelve hours
description: I gave my timer a second ring, then took it back the same day. Eleven days later I found out that choosing "Vibration" had meant silence for six months.
date: 2026-12-23
app: Rereminder
page: Rereminder
store: 6752551268
tag: rereminder
image: https://m1zz.github.io/Rereminder/img/en/og.jpg
---
For six months, if you picked Vibration in my timer app and put the phone in your pocket, the phone did nothing when time was up. It didn't make a sound, which is what you'd asked for. It didn't buzz either, and you'd asked for that too.

I found this out on September 2. Eleven days earlier I had spent a day on a different question, which was how many rings a timer should have.

The app is [Rereminder]({app}), a timer that warns you before the end as well as at the end. You set thirty minutes, put bells at ten, five and one minute to go, and it rings at each of them. It's made for talks and classes, where finding out at zero is already too late.

## Two questions on one circle

The bells cut a timer into sections. A ten-minute timer with bells at four minutes and one minute to go has three of them: six minutes, three minutes, one minute.

If you're giving a talk, you have two questions when you glance at the screen. When does this end? And how long have I got for this part? One ring answers the first one well. It's bad at the second, because the part you're in is a slice of a circle, sitting at some odd angle, and it's hard to read minutes off that.

So in the early hours of August 22 I added a second ring inside the first. The outer ring was the whole timer. The inner one was only the section you were in, and it filled up again each time you crossed a bell. The middle held two numbers, one for each ring.

![The same ten-minute timer drawn with two rings, and with one ring and a list]({img}/two-rings.gif "Ten minutes in about four seconds. Drawn from the app's own proportions. The left is August 22, the right is what replaced it.")

I also thought different people might want different answers, so I made the shape a setting. There were four to choose from, and the double ring was the default.

![The four timer shapes, all showing the same moment]({img}/four-shapes.png "The same sample timer the settings screen used: ten minutes, 4:20 gone. Redrawn from the code of that version.")

It went up as version 2.2.0. The release notes promised that you could look up once during a talk and get both answers.

## The rule at the top of the file

At 2:17 that afternoon I took the inner ring out.

With two circles on the screen, you have to remember which is which before either can tell you anything. It's a small step. But this is a screen you give about one second, in front of an audience, and the step comes back every time you look.

My first repair kept both answers and changed one of the shapes. The whole timer became a straight line across the top, and the ring showed only the current section. A line and a circle can't be mistaken for each other, so I expected the choosing to go away.

It lasted 59 minutes. At 3:16 I removed the line, the shape setting and everything else that had arrived with it. The commit deletes 1,600 lines and adds 348.

![August 22: the double ring arrives at 2:23, leaves at 14:17, and the line leaves at 15:16]({img}/one-day.png "Times are from the commit log. The three pictures are redrawn from the code at each point.")

The shapes had never been the trouble. The same minutes were being drawn in two places, and a second place always has to be told apart from the first.

I had already written this down. The file that defined the four shapes opens with two rules, and the first one is to show only one shape at a time. Put a circle and a bar side by side, it says, and you're drawing the same time twice, and your eyes have to pick one on every look. I wrote that rule to explain why you couldn't have the ring and the bar together. A few lines further down, the same file made two rings the default.

## What the list did better

The screen went back to what it had been one version earlier. There's one ring, cut into colours at the bells, with one number in the middle. Under it is a plain list of the sections, where the current one counts down and the others wait.

The list had been there before the second ring. It already answered "how long have I got for this part?" with a number, in a place that looks nothing like a clock.

I did learn what it was missing. That night I gave each row a bar, sized to its section, so a six-minute part is visibly twice a three-minute one. The bar shrinks as the time goes.

Version 2.2.1 opened its release notes with the retreat: the running screen is back to one circle. The reason comes right after it. I was taking something away one version after offering it, so what went and why had to come first.

## The report from a wrist

All of that was about what you see when you look at a timer. A timer's real work happens while you're looking at something else.

On September 2 I followed up a report that the watch didn't buzz when a timer ended, and that the repeating alert never came. The repeat was new. It keeps alerting until you say you've seen it, and it had been added only the day before.

I went looking for the bug and found four. Any one of them was enough to keep a wrist quiet.

![Four separate causes of a silent alert]({img}/four-silences.png "All four were fixed in one change on September 2.")

The third one is the strangest. The watch app treated leaving the timer screen as pressing Stop. That sounds tidy, until you learn that the watch also says "leaving the screen" when you just lower your wrist. So you start a timer, put your arm down like a normal person, and the app cancels its own alerts. Then it tells the phone you've already seen them.

The first one is the one I opened with. When an app sends an alert to the iPhone, it can attach a sound. For people who chose Vibration I attached none, and I took that to mean "buzz instead". To the system it means "deliver this quietly", and quiet includes the buzz.

![What the app sent and what the phone did, before and after]({img}/vibration.png "The fix is a sound file that contains no sound.")

The repair looks like a joke. The app now carries a small recording of nothing. The phone treats it as a real alert and buzzes, and nobody hears a thing.

That line of code dates from March 3. With the app open on the screen, a different piece of code did the buzzing, and that piece worked. The setting only failed when the phone was locked or in a pocket, which is where a vibrating timer usually is.

## A switch with nothing behind it

Another request had come in: make the sound louder, and repeat it at the end so that I have to turn it off before I can rest.

The repeating part had already been built, but whoever wrote couldn't have known that from looking at the app. The louder part can't be done with an ordinary alert. It never goes above the volume you've set for alerts, and it stays silent when the phone is in Silent Mode. The way through is Apple's alarm system, the kind that takes over the screen until you stop it.

So I opened the file in my project that deals with that system. It was a comment and nothing else. The comment said the alarm was currently turned off.

I had emptied that file on February 28. The switch for it was still in Settings. It was called "Use Enhanced Notifications (Recommended)", it was on by default, and it had three green ticks under it. It did nothing. While it was on, it also hid the ordinary notification switch, so for nearly everyone that one couldn't be found.

![The old switch and the new one]({img}/switch.png "The words are the app's own. The layout is redrawn.")

Early on September 3 I put a real alarm behind it. I also changed the default to off, because a timer that takes over your phone at full volume in a meeting you forgot to leave is an accident, and nobody should get one without asking.

The order of the steps matters more to me than the feature does. The app sets the normal alerts first, and drops them only once the alarm has been accepted. If the alarm can't be set, you still get what you had before. A switch that's on and doesn't ring is the worst state this app can be in.

## Where it stands

The iPhone still has one ring and the list. The watch tried the inner ring too and has since moved to a single line around the edge of its screen. My notes for the project now say not to bring the second ring back, in bold, for the next time it seems like a good idea.

![Setting a timer, running it, and running a talk]({img}/app.png "Rereminder today. Every bell takes the colour of the section it ends.")

I tried the rings by using them, and that was enough to see they were wrong within a day. Nothing on any screen could have shown me the missing buzz. The timer counted down correctly, the switch was on, and the ticks were green.

So if you try [Rereminder]({app}), which is free to download, do one thing before you trust it with a talk. Set a one-minute timer, lock the phone, and put it in your pocket. I should have done that in March.
