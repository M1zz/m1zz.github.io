---
title: A metronome you can talk to
description: It started when I said so from the first version. Working out what it shouldn't hear, and keeping the microphone from crashing it, took the rest of the year.
date: 2026-12-29
app: Not My Tempo
page: HandsFreeMetronome
store: 6781537149
tag: notmytempo
image: https://m1zz.github.io/HandsFreeMetronome/img/en/og.jpg
---
You finish a hard passage, someone in the room says "that was good", and the metronome starts clicking.

It isn't haunted. It listens for a few short words, and one of them is "go". There's a "go" at the front of "good".

I make [Not My Tempo]({app}), a metronome you run with your voice, so your hands can stay on the instrument. Say "start" and it starts, say "faster" and it goes up by five. A microphone is a strange thing to build a metronome on, though. It hears everything, and it can disappear while you're using it. Most of what I've learned since June is about those two problems.

![What the app does when somebody says seven ordinary sentences]({img}/words.png "I rewrote the app's word rules as a small script and fed it one word at a time. The June rules and today's give the same answers here.")

## What counts as a command

The first version is from June 18. The app keeps a list of words for each command and looks for them anywhere in what it has heard so far. It doesn't wait for the end of the sentence, because a metronome that thinks for a second before it stops isn't much use.

Both of those choices make it quick, and both make it jumpy. It finds "up" in "supper" and "play" in "playing". If you say "stop playing so loud", it stops, and then starts again.

The first one I fixed was smaller than that. To close a help page you could say "done". The speech recognizer often heard "done" as "down", so I had let "down" close pages as well. But "down" is a short, dull sound, and room noise was enough to make it. The help page kept shutting by itself. I took that rule out the next day. "Close", "okay" and "exit" stayed, since they're harder to mishear.

There was a sillier mistake in the same list. I'd put in Korean words too, so you could say the Korean for "start". The recognizer behind the list was set to English. It could never have written down a Korean word, so those entries could never match anything. They came out on June 22, after four days of promising something impossible. Commands in your own language did arrive on November 6, this time with a recognizer for each language. English is still the default.

## It heard one command and went deaf

Listening all the time has its own problem, and it isn't about words.

Once the app has acted on "faster", it has to forget it, or it would find the same "faster" again a moment later. So after every command it throws the transcript away and starts a fresh one. Closing the old one counts as an error, though. My code treated an error as a reason to start over. Starting over closed the new one, which was also an error.

It went round like that for as long as the app was open, and the result was a metronome that obeyed your first word and never heard another. Each round of listening now carries a number, and a complaint from an old round is ignored.

That was already fixed in the first version I committed. The next one got further.

## The crash right after you say yes

On July 3 I fixed a crash that App Store review had run into. They had done the most ordinary thing you can do with a new app. They installed it, opened it, and allowed the microphone.

When my app opens, it gets the sound ready. On a first launch that happens before you've been asked about the microphone, so there's no permission yet and the setup can fail quietly. Then the question appears, you tap Allow, and the app goes to connect to the microphone it believes it has.

To connect, it first asks for a description of the sound it's about to receive: how many samples a second, how many channels. The answer was zero and zero. iOS doesn't accept a connection to a microphone like that, and it doesn't return an error you can deal with, either. It ends the app.

On a phone that had already said yes once, none of this happens. That's why it only showed on a fresh install.

Now the app sets the sound up again after you've allowed it, and looks at the description before connecting. If it says zero, the screen tells you speech isn't available, and the metronome carries on without it.

## Stopping was worse

Two days later I was fixing the other end. With 6/8 time, triplets and a slow tempo, saying "stop" killed the app every time.

This one had nothing to do with sound. While it plays, the app draws a ball that swings through a few marked spots, one for each click. When you stop, the picture fades out over a moment. For one frame the metronome had already stopped and gone back to the beginning, while the picture still remembered which beat it was on. It took the beginning and subtracted the beat.

![Which spot the drawing asked for, depending on the beat you stopped on]({img}/stop.png "Worked out from the July 3 code, for the first frame after stopping.")

Stop on the first beat and you get away with it. On any other beat, the drawing asks for spot number -3 or worse. The louder half of the app had done its job, and the decoration took it down.

That was a stability release. I went through every other place that could end the app and closed those too. I thought the microphone was done.

## Stopping with the instrument itself

Voice has a gap that no word list fixes. You can't say "stop" with a trumpet in your mouth.

On October 12 I added a second way in. You record a short phrase on your instrument, two to five notes, and from then on playing it starts or stops the click. The app already had the microphone and a tuner that could name a note, so the new part was deciding when a note is meant for the metronome.

![Short notes pass by, then two held notes stop the metronome]({img}/signal.gif "An illustration, run on the app's note rules with made-up notes. The same two pitches go by several times before they're held.")

A note has to ring for 0.3 seconds before it counts, the next one has to follow soon after, and the octave has to match. My note in the code says quick passing notes never qualify, and that's true. But not all music is quick.

While writing this I copied those rules into a script and gave them a plain little tune with E and C next to each other, the same two notes as the signal.

![How many times a simple tune set off the signal at eight tempos]({img}/tune.png "Computer-made notes, the app's own rules. A real instrument in a real room will differ.")

At 180 beats a minute the tune goes by untouched. At 120 it sets off the signal both times. So if you're practising slowly, the safe signal is one that isn't in the piece. The screen where you record it doesn't tell you that yet.

## The same crash, three more ways

In November I was back at the same place in the code. iOS was ending the app for the same reason, by different routes.

On November 7 I handled earphones. If you connect a headset while the app is listening, the microphone changes to the one on your ear, and it has a different description. My app carried on with the old one. On November 23 I fixed a case where the sound was still being set up when the app asked, so the description was right when it was read and wrong a moment later.

On December 6 I went through crash reports from people's phones and found the last gap. The November 7 fix only worked while the app was listening. If you connected your earphones, or got in the car, while it was quiet, the app ignored the news. The next time you pressed Listen, it connected using what it remembered.

![Four dates, what happened, and which microphone the app was describing]({img}/four.png "Four ways to hold an out-of-date description of a microphone.")

Four fixes, and each time the app was describing a microphone that wasn't there any more. The check from July asked whether the description was zero. It didn't ask whether it was still true.

So now it keeps nothing. Every time listening starts, the app builds the whole audio part from scratch and asks what's connected at that moment. It's a little wasteful. I don't have enough reports yet to say it was the last one.

## What it still mishears

"Good" still starts the metronome, as I write this. I found that while making the first picture here, because the tests I have only check that the right words work, and they do.

It matters less than it sounds. If the click is already running, "start" does nothing. After three minutes without a command the app stops listening on its own. And there's a button to close its ears before the conversation starts.

![Not My Tempo playing, and the commands it shows when you say help]({img}/app.png "Say “help” and each part of the screen shows the words it answers to.")

[The metronome, the voice commands and the instrument signal are all free]({app}). When it does something you didn't ask for, look at the line above the buttons. It shows the words it thinks it heard, and that's usually the whole explanation.
