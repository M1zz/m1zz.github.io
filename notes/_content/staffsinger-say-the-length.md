---
title: Say it on the beat. No, just say the length.
description: I let people enter sheet music by singing note names in time with a metronome, so rhythm came for free. Two months later, the default became reading the length out loud.
date: 2027-02-22
app: StaffSinger
page: StaffSinger
store: 6779262832
tag: staffsinger
image: https://m1zz.github.io/StaffSinger/img/en/og.jpg
---
Here is one bar of music: do, re, mi and fa together on one beat, then sol. If you were reading it out loud to someone who had to write it down, you could say it two ways.

You could say the names in time, with the two short notes squeezed into one beat, and let the listener work out the lengths from your timing. Or you could say "do quarter, re quarter, mi eighth, fa eighth, sol quarter" at whatever pace you like.

[StaffSinger]({app}) started with the first way. Since November 15, it uses the second by default.

![The same bar read two ways]({img}/twoways.png "This bar is the worked example on the app's dictation screen. The example arrived on November 15. The on-the-beat way of reading is from September.")

## The friction was copying

StaffSinger is a small app for reading music you've never heard. You put in two bars, it plays them, and you sing along. The trouble is getting the two bars in. The printed page is right there, and you still have to copy it note by note.

On September 10 I wrote that down as the biggest friction in the app, and opened a way in by voice. Tap the microphone, hear one bar of count-in clicks, then say the note names over the next two bars. Recording stops by itself.

The idea I liked was that one utterance carried both halves of the problem. The syllable says which note. The moment you say it says when. Each recognised word comes back with a timestamp, the app turns that time into beats, and snaps it to the nearest point on a grid. A note's length is the gap until the next word. You don't enter rhythm as a separate step, because you've already said it.

The grid was eighth notes by default, with a quarter-note and a sixteenth-note choice, and a "no rhythm" escape hatch that set every note to the same length.

## Counting the right clock

Getting "when" right took more care than I expected.

The timestamps that speech recognition gives back are measured against the audio it was fed, not against the clock on the wall. If you compare them with the wall clock, the end of the count-in lands in the wrong place and every note is shifted. So the dictation code counts the audio frames that reach the microphone tap, and works out time from the number of frames.

Recognition also runs on the device only. The app's privacy policy says it works completely offline, and sending audio to a server would break that promise.

## Words that are almost notes

Speech recognition is trained on words, not on single syllables. A bare "re" often comes back as a different syllable that sounds the same, and "fa" as another. So the app keeps a hand-made list of what each note name is likely to be heard as.

![Which heard words the app turns into notes]({img}/words.png "Run through the same rules as the app's code. The Korean words are what the Korean recognizer returns.")

The list is matched exactly, never by "contains". The commit says why in one line: with a loose match, every Korean "geuraeseo", a common word for "so", turns into a re. Inventing notes out of ordinary speech is much worse than dropping one. A missed note is one tap to add. A note nobody sang has to be noticed first, and then removed.

For the same reason, some spellings are left off the list on purpose, because they're everyday Korean words. And a word made of one note name repeated, like the Korean for "yes, yes", is not two notes.

Solfège also has no octave. "Ti do" should go up a semitone, not down a seventh. The app puts each note in the octave closest to the note before it, within a fourth above or a tritone below. To leap further you say "high" or "low" first.

![How the app chooses an octave]({img}/octave.png "From the app's own octave rule.")

That September commit ends honestly. The rules passed 33 checks, the app built and ran in the simulator, and the voice path itself still needed checking on a real device, because the simulator couldn't do Korean recognition on the device.

## Two dozen languages

On October 24 the app went out in 24 languages, and the dictation had a problem I hadn't thought about. In the 23 languages that aren't Korean, it was still listening for Korean note names. From that release, outside Korean the app listens on the device in English, for do re mi through ti, plus "rest", "high", "low", "sharp" and "flat".

## A tiny delay, a different rhythm

Saying names on the beat works beautifully when the timing is clean. When it isn't, the grid does exactly what it was told.

![What happens when one word is 0.2 seconds late]({img}/late.gif "Simulated with the app's snapping rule at its default tempo of 90 beats per minute, on the eighth-note grid.")

At 90 beats per minute an eighth note is a third of a second. If "re" comes 0.2 seconds late, the app snaps it to the next half beat. The note before it gets longer, re gets shorter, and the bar now has a dotted quarter and an eighth that nobody wrote. The rule is doing its job. It just can't tell a late word from a short note.

## Reading the length

On the morning of November 15, at 09:10, I added a worked example to the first screen of dictation: one bar, with the word to say under each note and the beat it falls on. The code comment explains why. Telling someone to say the note names on the beat doesn't land until they see one measure read out.

Forty-five minutes later the default changed. Now you read the score out loud the way you'd read it to a person: "do quarter note, re eighth note". There's no metronome and no count-in. The microphone stays open until you stop, for up to a minute and a half. A rest is its length alone, like "quarter rest". A note said with no length takes the length of the one before it, so "do re mi" on its own is still a complete reading, and you can tap a note afterwards to change its length. The notes appear on screen while you're still talking.

Saying names on the beat didn't go away. It became one choice in the same menu, next to quarter, eighth and sixteenth.

![How dictation changed between September and December]({img}/timeline.png "From the commit history.")

The commit doesn't say what made me change the default. It only says what changed. The animation earlier shows what the timing rule does with one late word. It isn't a record of what happened to anyone. Two weeks later, I also took out the confirmation dialog that appeared after dictation, so the notes now go straight onto the staff.

## The same mistake twice

That night, at 23:31, I fixed a crash in a different microphone feature, the one where you hum to correct a note. When the audio session had just changed, the app attached its microphone listener with an audio format that was already out of date, and the audio engine threw an exception.

On December 6, going through crash reports, I found the same mistake still sitting in dictation. It asked for the format in the same out-of-date way, and passed it on the same way. Now it checks the microphone's own format, including that it has at least one channel, and lets the audio engine decide the listener's format.

Two days after that, the note names found one more way in. You can ask Siri to play some notes, say "do re mi sol", and the app writes them on the staff and plays them, using the same three Pro tries as dictation.

## Read it like you'd read it to a friend

[StaffSinger]({app}) lets you write and play two bars of music for free. Dictation is one of the Pro features, with three free tries. Open it, read the example bar out loud with its lengths, and the five notes appear as you say them.
