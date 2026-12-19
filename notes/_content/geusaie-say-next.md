---
title: Say "next" with wet hands
description: My cooking timer could move to the next step when you said one word. App Review rejected it for listening without a clear sign, and my first written answer was that the app had no microphone.
date: 2027-03-05
app: Geusaie
page: geusaie
store: 6793473149
tag: geusaie
image: https://m1zz.github.io/geusaie/img/en/og.jpg
---
The first note I wrote after App Review rejected my cooking app says there was nothing to fix. The rejection was about recording people without a clear sign. My note says I had checked the code and the built app, and there was no microphone or recording feature in it. The next step on the list was to write back and explain.

Two minutes later the note was replaced. There was a microphone. I had put it there myself, six days before.

I make [Geusaie]({app}), a cooking timer for dishes where two pans need you at once. It tells you one thing to do at a time, and it knows which of those things can wait. This is about the one feature in it that listens to you, and the three different times it was wrong about who it was talking to.

## Hands you can't use

On September 24 I rebuilt the cooking screen. Halfway through a recipe your hands are wet, or there's oil on your fingers, and the big Next button is something you'd rather not touch. So the same commit added a voice cue. Say the word for "next" and the app moves on, as if you'd pressed the button.

Apple's speech recognition does the listening, on the phone itself where the phone can manage it. The app listens for one word and does nothing with anything else. The commit set two rules. It starts listening when you press Start on the cooking screen, because there's no reason to have a microphone on while you're choosing a recipe. And it stops when you leave that screen.

That was all. There was a small microphone button at the bottom left to turn it off, and the button changed colour when it was on.

## "The app doesn't record anything"

The rejection named guideline 2.5.14, which asks an app to get clear consent and show a clear sign whenever it records what a person is doing. Build 3 of the first version was the one being reviewed.

The investigation note, committed at 12:20 on September 30, said the code and the built app had no microphone or recording feature, no audio framework linked and no microphone permission text. It also flagged that the build number on my machine was 1 while the one in review was 3, as something to look into.

Both observations pointed the wrong way. The permission text had been added in the same commit as the voice cue. The app did listen. It did ask for the microphone. It just didn't make much of a show of it. And because Start switched the microphone on by itself, someone who had never touched the mic button could be cooking with the microphone on and only a tinted circle to say so.

At 12:22 the note was rewritten. The cause was the voice cue: it uses the microphone, and the only sign it was on was the colour of a small button.

## A sign you can read from the stove

![The cooking screen with the old sign and the new one]({img}/banner.gif "Drawn from the code. On the left, the only change is the colour of the round button.")

The fix went in that same minute. While the microphone is on, a red band now sits above the buttons on the cooking screen. It has a blinking red dot, the words "Mic on, listening", a line saying it listens only for the one word and never saves audio, and an Off button. The mic button itself turns red too, and tells VoiceOver whether it's on.

The rules for when it's on got stricter at the same time. It still starts with Start. Now it also stops when you pause, when the dish is done and when you switch to another app, and comes back when you resume or return. One exception matters more than the rest. If you turn it off yourself, it stays off. Pausing and resuming won't switch it back on, and neither will coming back to the app.

![When the microphone is on during one cooking session]({img}/mic-rules.png "Each column is something you do. The grey ones are off because you said so.")

The to-do list from that day has one more line, still unticked: check the band and the orange dot on a real iPad, then resubmit. The orange dot is iOS's own sign that a microphone is in use. The band is the app saying it in its own words, in a place you can read from across the counter.

The first version was sent in again as build 5 on October 2.

## Twenty-three languages, one Korean word

On October 22 the app gained twenty-three languages. The voice cue, though, was still set to listen in Korean, for the Korean word for next. So every translation had to tell people to say a Korean word. In English the band read: listens only for the Korean word for "next", with the word itself printed in Korean letters.

The translations did this faithfully. Seven strings in the main text and two more elsewhere, in twenty-three languages: 207 places where a German or Thai or Turkish screen asked you to pronounce Korean over a frying pan.

Two days later the voice cue started listening in whatever language the screen is in, for the word on that language's Next button. German listens for weiter. French for suivant. Japanese for 次へ and a few spoken variants. Every one of the 207 sentences was rewritten to match, and the version that went out that same day was the first one in other languages. None of the Korean-word instructions reached anyone.

![The German help text on October 22 and 24, and the word each language listens for]({img}/words.png "From the app's translation file before and after October 24.")

Arabic arrived on November 22 and listens for التالي.

## Hearing the end of a sentence

The rule for deciding that you said the word is short, and most of it is about not firing twice.

The app looks only at the last two words of what it has heard so far. Speech recognition keeps revising one growing sentence, and if the app looked at all of it, a "next" from earlier would keep matching. Capitals, accents and full-width characters are ignored, so "Next", "next" and "NEXT" are the same. After it fires, it waits a second and a half before it will fire again, and it throws away what it had heard so the same word can't be caught twice. If no sound comes in at all, it gives up after eight restarts rather than spinning forever.

In October those rules got tests, one for each language's word, so a change to the list can't quietly break Japanese while I'm looking at German.

## A microphone with nothing in it

On December 6 I went through the app looking for ways it could crash, and found one in the listening code. When the app asks the system for the microphone's audio, the format can come back empty, zero hertz and zero channels, or different from what the hardware is actually giving. That can happen when there's no usable microphone, or the audio route has just changed. Feeding that to the audio engine doesn't fail politely. It stops the app.

So the app now checks the format first. If it looks wrong, it doesn't listen, and the mic button fades out and stops responding. You can still press Next.

There's also a switch on my side, added in October, that turns the whole voice feature off for everyone without an update. The mic button and the voice cue disappear, and the buttons stay. It covers that one feature and nothing else.

## What I can't tell you

![The cooking screen as it ships, with the mic button at the bottom left]({img}/cook.png "From the store screenshots, with the microphone off.")

I don't know how often it hears "next" when you didn't say it. Nothing in the records says either way. The band at least makes it easy to see when it's listening, and one tap keeps it off for the rest of that dish.

[Geusaie]({app}) is on the App Store. If your hands are clean, the button works just as well.
