---
title: The best way to use my app is to never open it
description: My app is a keyboard. People can use it every day without opening the app once, and nearly everything I'd built was waiting for them to open it.
date: 2026-12-21
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
A friend asks for your account number. You switch keyboards, press the key that says "Bank account", and the number is in the message. Then you put the phone away.

You've just used [ClipKeyboard]({app}), and you didn't open it. The app is where you save the things you're tired of typing: an address, a greeting, a tax number. After that, they sit on a keyboard that comes up inside every other app. If it works as it should, you have no reason to go back.

It took me far too long to take that seriously. I kept building things that began with the words "when the app opens".

![ClipKeyboard's keyboard, a template and the list in the app]({img}/app.png "The first two screens are the keyboard, shown in the app's own preview. Only the third is something you'd need the app for.")

## A keyboard that can't phone home

I wanted to know how many days people actually used it. No names and no text, just whether a given copy of the app was used that day.

For an ordinary app you note it down when the app opens. A keyboard is different. On an iPhone it's a separate small program, with very little memory, and people are right to be suspicious of one that goes online. Mine doesn't. It can only leave a note in a storage space that it shares with the app, and the app has to pass that note on.

So on April 30 I had the keyboard add one to a number each time it appeared. When the app was opened, it sent the number and set it back to zero.

That leaves out exactly the people I was asking about. If you never open the app, the number grows and nobody ever hears about it. So three hours later, the same evening, I added a second part. An iPhone app can ask iOS to wake it in the background now and then. iOS picks the moment. My app would wake up, send the number, and go back to sleep.

The comment I wrote above it says that this makes it possible to follow people who only use the keyboard.

## Two ways of not counting

It didn't, for two different reasons.

The first is that a number has no dates in it. Say you use the keyboard Monday to Friday and the app is woken on Saturday. What arrives is "five times", on Saturday. Five days of use have turned into one, and it's a day when you didn't touch the thing.

The second one came in July, when I threw out the analytics service I'd been using and began sending the counts to my own storage on Apple's servers. The background part kept its old shape. It started sending, and on the next line it told iOS that it was finished. iOS takes an app at its word. It put the app back to sleep with the message half out of the door.

My note from August 9 puts it plainly: the path built for counting people who don't open the app wasn't able to send anything.

![The same two weeks, counted by three versions]({img}/days.gif "An invented two weeks, run through the three versions of the rule. iOS wakes the app on days 7 and 14. In August, days fill in late but in the right place.")

The fix was a little diary. The keyboard now writes down the date, with a count next to it. When the app gets a chance, it sends each day under its own date, waits until that day has really arrived, and only then crosses it out. Today is always held back, because today isn't over.

If you open the app after two weeks, those two weeks appear where they belong. The count is late. It isn't wrong.

## Somebody must have opened it

Being woken up had another side effect, and this one took longer to see.

When iOS wakes an app, the app starts. The same code runs as when you tap the icon. Any line in there that says "the app was opened" is now saying it with nobody in front of the screen. In July, that line was in there. A person who only used the keyboard was being written down as a person who opens the app, which is the one thing they don't do. Since August, the app waits until it's really on the screen before it says so.

In the same month I added a guard against crashes at launch. If a launch never finishes, the next one starts in a careful mode, with syncing and backups resting for a while. You can see where this goes. An app that's woken in the background and put back to sleep never finishes launching either. For those people, the guard saw an app that kept freezing. I found out in November, when I looked into a worrying number of failed starts and most of them had never failed.

![How three parts of the app read a start with nobody there]({img}/wake.png "The same event, read three ways.")

Going through the code for this article, I found a third one. The app asks for a rating only after it has been launched five times, among other conditions. That counter goes up every time the app starts, whoever started it. So iOS can start my app a few times in the background and bring somebody closer to being asked how they like it. It's still like that today.

## The door at the end

There's one moment when people do have to open the app, and that's the first. They need to save something, and then they need to go into the iPhone's settings and switch the keyboard on. Without that second part, the app is a list of notes.

I knew it was the most important step, and I put it last. My reasoning was that a trip to the settings breaks the flow, so it's better to teach everything else first. In the version from August 6, everything else was a lot. You made a snippet and tried it. You made a template and tried it, then turned a snippet into a template, then made a key that holds several values. After all that, you came to the keyboard.

Two weeks later I wrote down what was wrong with it. I was handing new people an empty box four times, and I'd never shown them what the app was for.

![What each first run asked for, in order]({img}/firstrun.png "The order of steps in four versions of the first run, taken from the notes for each change.")

On August 20 the boxes went away. Some ready-made keys were already there and you only had to press them. The keyboard still came last.

And the last step had a hole in it. If you closed the page about switching on the keyboard, the app took that as done and never brought it up again. The person who most needed help was the one it stopped helping.

## Is it on?

Even asking whether the keyboard was switched on went wrong, in both directions.

At first the app looked for a mark that the keyboard leaves the first time it appears. So if you'd switched it on and hadn't used it yet, you were told it wasn't on. On August 6 I had it check the iPhone's list of keyboards as well, and accept either one.

But nothing ever removes that mark. The keyboard can't tidy up after itself when you take it out of the settings, because by then it isn't running. So anybody who had used it once was "on" for good. A report came in from a phone where the keyboard wasn't set up and no help was appearing.

![Four situations and what each version concluded]({img}/switch.png "Orange is where the app had it wrong. The mark is now used only when the list can't be read.")

Since August 25 the list decides. The help doesn't block the screen any more either. It's a strip at the top, and it has no close button. It goes away when the keyboard is on.

## One good moment

The first run was rebuilt again on October 25. A new person sees a white page and a short picture of the idea. They copy something, paste it, send it, and then do the same thing with one press of a key. Then they save one thing of their own.

The page about the keyboard comes right after that save. There's a note in the code about why. The app can't know when you've gone to another app and wished you had the keyboard there. So it asks at the moment you're most likely to want it, when you've just put something in.

You can say "later". A line stays on top of the list until it's done.

## What I still can't see

Some people are still missing. If somebody sets up the keyboard, never opens the app again, and iOS never wakes it, their diary stays on their phone. After 120 days it starts dropping the oldest pages. And if they haven't given the keyboard what Apple calls Full Access, it may not be able to write in the diary at all.

I could close that gap by letting the keyboard go online. I'd rather have the gap. What the app does send is listed on its privacy page, and so is the fact that there's no switch to turn it off. The things you save and the words you type aren't part of it.

Every feature of [ClipKeyboard]({app}) is free until you've used it to insert something a hundred times. Open it once, save your address, switch on the keyboard. I don't mind if I never see you again.
