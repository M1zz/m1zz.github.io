---
title: A language lesson you can take with both hands on the wheel
description: I built a mode for practising a language while driving. The car screen was gone in 41 minutes. The microphone, the silence and the choice of sentences took much longer.
date: 2027-02-20
app: Malmun
page: IndonesianSmallTalk
store: 6764088776
tag: malmun
image: https://m1zz.github.io/IndonesianSmallTalk/img/en/og.jpg
---
A language app usually needs your eyes. You read the sentence, tap the answer, look at the score. In a car you can't do any of that, and a voice reading phrases at you for forty minutes isn't practice either. Practice means you have to say something back, and somebody has to know when to stop talking and let you.

[Malmun]({app}) is an iPhone app for practising small talk in six languages. Most of it is on screen: you pick a scene, someone speaks, you answer. On October 18 I added a part with no screen at all. It's called Commute Mode, and this is how it was built, mostly by taking things out.

![The order of one sentence in Commute Mode, and what the car screen shows at each step]({img}/turn.gif "One sentence from the app, \"Di mana toilet?\". The gaps are the real lengths the app gives you for this sentence.")

## The car screen lasted 41 minutes

The first commit went in at 22:19 that evening. It played a scene out loud, kept going with the screen locked, and answered to the buttons on the steering wheel: next sentence, one more time, pause. Siri could start and stop it, so a Shortcuts automation could start it when the phone connected to the car.

It also had a screen of its own for CarPlay, a list of scenes you could tap on the car's display. At 22:43 I wrote a note on what it needed. An app can only put its own screen in CarPlay after Apple grants it a special permission, and the note listed the steps for asking.

At 23:00 I deleted the screen, the settings that went with it, and the note. The commit says why in one line: playing from the phone, connected to the car by Bluetooth or CarPlay, is enough.

![Commits on the evening of October 18]({img}/evening.png "Times from the commit log. The car screen went in at 22:19 and came out at 23:00.")

What stayed was everything that works without asking anyone. A car already shows whatever your phone is playing, and its buttons already send next and back. So the sentence you're on becomes the "song title" on the car's display, and the steering wheel controls the lesson. I didn't need a screen in the car. The car already had one, and it already knew what to do with audio.

Something else happened in that 41 minutes. The new Commute Mode screen on the phone froze. Every time it redrew, it built fresh copies of your saved phrases and word lists from disk and counted all the scenes again. That got fixed at 22:42, before the car screen was gone.

## When to stay quiet

The hard part of a lesson without a screen is the silence. Look at the animation at the top. Each sentence you're meant to say goes like this. You hear what it means in your own language. Then a short two-note ding. Then nothing, while you try. Then the answer, slowly. Then another gap to repeat it. Then the answer once more at normal speed.

How long should the "nothing" be? Too short and you're cut off mid-word. Too long and the car goes quiet and you wonder if the app has crashed. The app works it out from the length of the sentence. It starts at 1.5 seconds and adds 0.09 seconds per character, or 0.35 for languages written without spaces, like Japanese and Chinese. It never goes below 2.5 seconds or above 8. "Di mana toilet?" gets 2.85. There's a setting if that's too fast for you.

The silence caused a problem of its own. An iPhone app that stops making sound in the background can be put to sleep. So the whole time the mode runs, the app is playing one second of silence on a loop under everything. You never hear it. It's there so the next sentence arrives.

The car screen also has to keep a secret. While it's your turn, it shows the meaning and the words "Say it". The answer only appears after you've had your try.

## The microphone in the car

At 23:29 the same evening, Commute Mode started listening. You say the sentence, and it tells you if you got it. You can also talk to it: next, again, slower, faster, next scene, stop.

The obvious microphone is the one in the car. The car has one for phone calls, and it's closer to your mouth. But when an app opens a Bluetooth car's microphone, the connection switches to phone-call mode, in both directions. The voice you're learning from comes out of the speakers sounding like a bad phone line, and the whole point was to hear it clearly.

![Two ways to connect a phone and a car for voice practice]({img}/route.png "Left, what happens with the car's microphone. Right, what the app does.")

So the app splits them. Sound goes to the car the way music does, at full quality. Listening uses the phone's own microphone, wherever the phone is sitting. It's further away, but it only needs to catch short sentences and single words.

It listens with two ears at once. One listens in the language you're learning, to check your sentence. The other listens in your own language, for commands. A command only counts if it's short, at most three words, so a practice sentence that happens to contain "next" doesn't skip anything. When the phone can do the recognition itself, it does, and nothing is sent anywhere.

Just after midnight there was one more fix. Telling the phone "now I want to play and record" takes a moment, and I was doing it on the main thread, the one that draws the screen. The system flagged the hitches. Now every one of those changes goes through a separate queue, and the app skips the change if things are already set up the right way.

## What broke later

Most of what broke later was around the microphone.

On October 29 I went through the crash reports for version 1.0.4. One was in the regular voice practice screen, not Commute Mode. If the phone couldn't open the microphone at that moment, the input reported a format of zero hertz and zero channels. Asking to listen to that throws an error that brings the whole app down. Commute Mode already checked for this. It had refused to listen to a zero-hertz microphone from its first day, so the fix was to copy that check across.

The same day turned up a Commute Mode bug of its own. If it ever found itself with nothing to play, its loop went round and round without ever waiting, and held the main thread while it did.

Then on November 15 I fixed a third one. Right after the audio settings change, the microphone's format can still be catching up. If you ask for it in that moment and listen in that format, the two can disagree, and the app crashes. The same mistake had crashed another of my apps, a sight-singing one. Commute Mode had it too. Now it checks the hardware's real format and lets the system pick the format it listens in.

## Not new sentences, the ones you got wrong

For the first six weeks the default was called "mix everything". It took one conversation, then one situation, then one set of your own phrases, then one set of words, and round again. That sounds fair, and it meant a lot of the car ride was spent on things you'd never seen.

Think about what that's like with no screen. You hear the meaning of a sentence you've never met, you get two and a half seconds, and you can't look at it.

On November 30 I changed the default to review. There's a comment above that code: the commute is not a place to learn new things. It's where the things you've learned set.

![The first eight scenes for the same learner, under the old rule and the new one]({img}/order.png "Both lists are the output of the app's two rules, run on the same made-up learner.")

Review starts with the sentences you tried in the car and didn't get right. The app now remembers those, up to 60 per language. When you say one correctly, it drops off the list. After that come conversations you've already practised, the oldest first, then your saved phrases and your word lists. If there's nothing to review yet, because you've just installed the app, it starts with the basic conversations.

## What it looks like now

![The Commute Mode screen on the phone]({img}/screen.png "The phone screen while it's your turn. In the car you don't need to look at it.")

You can say "Start commute practice in Malmun" to Siri, or set the phone to start it when it connects to your car. After that the wheel and your voice do everything. Commute Mode is free for three scenes a day, and Malmun Pro makes it unlimited.

There's still no Malmun icon on the car's display. Nothing in the car has needed one.

[Malmun is on the App Store]({app}). Choose the language you want to learn, try a couple of scenes on the sofa first, and the car has something to go over on the way home.
