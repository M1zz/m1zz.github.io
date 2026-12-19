---
title: Teaching a pebble to talk
description: I gave a journaling app a character that speaks first. For a day and a half, most people would never have heard it.
date: 2026-12-24
app: Mochimo
page: Rebound-Journal
store: 6450388408
tag: mochimo
image: https://m1zz.github.io/Rebound-Journal/img/en/og.jpg
---
A phone on silent, lying on a table, with a small round stone on the screen. The stone is typing you a message, and each letter is supposed to come with a little murmur, as if it were mumbling the words. Letters appear. There's no murmur.

The log on my computer said the murmur was playing. Twenty-six sounds a second, no errors.

The app is [Mochimo]({app}), a journal you keep by talking with a small character. At the end of July it was an older app being rebuilt around one rule: you don't report your day to it, it speaks to you first. That meant the character needed a way of speaking, and I spent three days on that. This is what went wrong with the sound, the touch and finally the words.

![Three days of work on the pebble's voice and words]({img}/three-days.png "July 27 to 29, from the commit times. Only the ones in this story.")

## Why it speaks first

The old app asked you to log successes and failures, and it even sent a reminder telling you not to put off writing them down. The rebuild threw that out. You shouldn't have to open an app and announce that you failed. The app can look at what you've written, notice that something went quiet, and mention it.

So the first version on the morning of July 27 had a pebble with a face. In the afternoon its lines moved into speech bubbles. A reply that appears instantly reads like an answering machine, so the pebble waits a moment and then types, letter by letter.

It shouldn't read the lines aloud, though. A synthetic voice that's nearly human is unpleasant in a way that a nonsense voice isn't. The design notes pointed at the animals in Animal Crossing, who chatter in quick scraps of sound that match the text and mean nothing. You read the words, and the noise tells you somebody is saying them.

## Slower wasn't enough

By 16:50 every letter came with a tiny sound and a tiny vibration. Typing, sound and touch were tied together so they couldn't drift apart.

It ran at 26 letters a second. That's a printer.

I slowed it down to the speed of someone typing comfortably, and that alone didn't help. Evenly spaced letters sound like a machine at any speed. So the gap between letters now varies, from 0.7 to 1.35 times the basic one, and the pebble stops for breath after a comma and for longer after a full stop.

![The same line typed under three rules]({img}/talk.gif "The pebble's greeting under the three rules I tried within 21 minutes. Each blue mark is a letter that makes a sound. The app was only in Korean then, so this line is a translation.")

Eleven minutes later I sped it up again, to 12 or 13 letters a second, and shortened the pauses to match. If only the letters get faster, the sentence rushes and then hangs at every full stop. Those numbers are still in the app.

## Taps that stopped after one line

The vibration was harder to judge, because the iPhone simulator on a Mac can't vibrate at all. You have to hold a real phone.

The first taps were soft and weak enough to miss. I switched to a lower-level system that lets you set how sharp a tap is as well as how strong, and made them short and crisp, closer to a key on a keyboard.

Then they worked for exactly one line. The pebble's first sentence tapped in your hand, and from the second one on there was nothing.

The vibration system has an engine, and a pattern that has been loaded into it. The engine stops whenever the phone's sound changes hands, and in this app that happens constantly, since the pebble makes noise and you can answer by voice. My code noticed the engine had stopped and started it again. But the pattern had been thrown away along with it, and I hadn't loaded a new one.

![What was running and what was missing after the first line]({img}/silent-taps.png "The engine came back. The thing it was supposed to play didn't.")

From then on, each letter asked a pattern that didn't exist to play, and asking nothing to play isn't an error. The engine was running. The code ran to the end. I fixed it at 17:36 by loading the pattern again whenever the engine restarts.

While I was in there I noticed that your own bubbles appeared without any tap. Only one side of the conversation could be felt. They tap once now, a little harder.

## The voice nobody could hear

The sound had the same kind of problem, and it took me until 00:46 on July 29 to fix it.

There were two reasons the pebble seemed to have no voice. The first was simple. I had chosen the polite setting for sound, the one that obeys the silent switch. Plenty of people keep their phones on silent all the time. They'd never hear the pebble, and they wouldn't know there was anything to hear.

The second reason was that even with the sound on, it wasn't a voice. I'd been generating a tone with a few overtones mixed in, next to a comment claiming the overtones would make it sound like a voice. It sounded like a beep.

The design notes had said how to do it from the start: take real synthesized speech, cut it up, change the pitch and play it fast. I'd written a comment in the code saying I was following that method, above code that didn't.

So now, when the app opens, it has the system's Korean voice say seven short syllables, "da", "ri", "mu" and so on. It cuts a sliver from the start of each one, 55 thousandths of a second. Any longer and you can hear the syllable, and then the pebble is saying "da". Each letter on the screen picks one of the slivers, chosen by its opening consonant if it's Korean, and plays it higher and faster.

![The sound one letter makes, in three versions]({img}/grain.png "The first is the tone from the app's formula. The other two are the syllable 'da' from a Mac's Korean voice, cut with the app's rules.")

Even that went silent twice while I was building it. In one case the speech maker was cleaned out of memory the moment I asked it to speak, so the answer never came. In the other, a converter was told "that's the end" after the first piece and discarded the rest, which left 4 to 9 milliseconds of each syllable. Neither one reported a problem.

By 01:27 I'd made it rounder: a lower pitch, a little slower, the high frequencies taken off, and each sliver fading in and out instead of being chopped.

I also switched the sound to a setting that plays even when the phone is on silent. It doesn't interrupt your music, and there's a switch for it in the app's settings. But if you'd rather it kept quiet in a meeting, that switch is the one to use.

## What it actually says

A voice also makes you listen to the words, and some of those were wrong.

On the evening of the 28th I found the pebble repeating itself. It would say you'd reached your goal, and then start its question by telling you that you'd reached your goal. In two separate screens that's fine. In two bubbles, one after the other, it sounds like somebody who isn't paying attention.

Later that evening it was the opposite. "Yesterday you said 'it was just hard'. How did that go?" How did what go? It quoted you and forgot to say which goal you'd been talking about.

A character who opens with the same sentence every day turns into a sign on a wall, so the next morning I gave each line several versions. They don't change at random. The date and the goal decide which one you get, so if you close the app and come back, the pebble hasn't rephrased itself.

The last thing was manners. Korean has a polite way of speaking and a casual one for people you're close to. For an app that asks about a day that went badly, that distance matters. Some people are protected by politeness, and for others it's a wall.

It looks like something you could automate, since polite sentences often just end in one extra syllable.

![Three polite phrases, the rule applied to them, and what a friend would say]({img}/manner.png "The three examples I left in the code as a warning.")

The rule gets most sentences right and a few wrong, and you read these sentences when you're at your lowest. So I wrote both versions of every line by hand. The pebble starts out polite, because you've just met, and it never switches by itself. You can change it in settings, and your own replies change along with it. That choice only appears in Korean.

## It isn't a pebble any more

In November, someone using the app wrote that a talking stone was strange, and asked for a pet.

So it got ears. The body is the same soft shape, and you can pick a rabbit, a hamster, a capybara or one of six others. The face, the breathing and the voice carried over as they were. The app took a new name to match.

![Mochimo today: the friend asks, you answer, and you choose who asks]({img}/app.png "Mochimo now, with sample entries. The friends are free. The extra colours are part of Pro.")

What stayed from July is mostly the timing, the taps and the mumble, and a note at the top of the vibration file that says checking has to be done on a real device. I could have used the same note for the sound.

[Mochimo is free to download]({app}), with room for three goals before you need Pro. It'll say hello first, so you may want to check who's in the room.
