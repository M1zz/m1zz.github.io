---
title: Reading a Wi-Fi sign twice
description: I treated reading a Wi-Fi sign as a problem about letters, and tuned my app to expect English. Real signs showed me the Korean in the name, the QR code beside it, and a thumb that couldn't drag.
date: 2027-03-20
app: MyFi
page: WifiSnap
store: 6793472383
tag: myfi
image: https://m1zz.github.io/WifiSnap/img/en/og.jpg
---
A Korean café sign gives the Wi-Fi name as `KT_GIGA_3` followed by one Korean character, the word for floor. It's the network on the third floor. Point a phone at it with English set as the language to expect, and the phone reads `KT_GIGA_3%`.

That looks like a small slip. It isn't, because a network name has to be exact. Three percent is a network nobody has, and the phone will look for it forever.

I make [MyFi]({app}). You photograph the Wi-Fi sign on the wall and it fills in the name and password for you, then joins. In July I decided the hard part was reading letters correctly, and I spent the rest of July making the app better at that. In August I tried it on real signs and found the trouble was mostly somewhere else.

## A problem about letters

The reasoning went like this. Wi-Fi names and passwords are nearly always written in Latin letters and digits. The labels around them, like "password", are often in Korean. So the app should read the sign expecting English first, and when it has to choose which bit of text is the password, it should strongly prefer the bit that's in Latin letters.

On July 30 I did both. The text reader was told to try English before Korean. Every candidate for the name or password got a bonus of 10 points if it had no Korean, Chinese or Japanese in it. That was bigger than the whole range of the other password scoring, so an English-looking value would always win.

The same day I fixed a filter that had been throwing away good names. It was meant to remove decoration, words like "WiFi" and "guest" that signs print around the real value. It removed any text that contained one of those words. So `MOMO_GUEST` and `KT_WiFi` were treated as decoration and deleted whole. Now the filter takes the decorative word out and looks at what's left.

I also added a way to fix things by hand. Every piece of text the app read became a little chip under the name and password boxes, and you could drag a chip into a box.

All of that was about letters. None of it had been tried on a sign in a real café.

## Real signs

On August 17 I had photos of real signs that had been sent to me, and I ran them through the app. Three things were wrong, and the letter rules weren't one of them.

The first was the language order I'd chosen. The reader on the iPhone handles a line of text with one language model at a time, and the order you give it decides which one it reaches for. Put English first and that third-floor name gets read as English, and the Korean character at the end comes out as a symbol. Korean first fixes that, but now and then makes a pure English line worse.

Neither order could be dropped without losing some signs. So the app reads every photo twice, once each way, pairs up the lines that sit in the same place, and for each pair keeps the one with the higher share of real letters and digits. Lines that are misread tend to turn into a pile of symbols, so that share is a decent sign of which reading is wrong. On the photos I had, English first got 8 of 13 lines right and the merged reading got 10.

Those photos stay private, so to show it here I made five signs of my own and ran them through the same reading calls on my Mac.

![Five signs made for this post]({img}/signs.png "Typeset and slightly tilted and blurred to look like a photo. They aren't real café signs.")

![Each line of those signs, read with Korean first, English first, and both]({img}/lines.png "Real output from the same reading calls the app makes, run on a Mac. Green is an exact match with what's printed.")

With English first, every Korean word on my signs fell apart, including the labels that tell the app which value is the password. It got 3 of 11 lines exactly right. Korean first and the merged version both got 9.

Look at the second row, though. On that sign even Korean first read the last character as a different Korean letter. Merging two readings makes the app better at choosing between them. It can't create a right answer that neither of them saw. That's why the rest of this story matters.

## The answer printed next to it

The second thing was almost funny. Some of those signs had a QR code printed on them, beside the text. A Wi-Fi QR code holds the exact name and password, spelled precisely, with nothing to guess.

My app looked straight past it and tried to read the letters.

Now it checks for a Wi-Fi QR code in the photo before it reads any text. If there is one, that's the answer, and the text reader never runs.

## Five ways to write a label

The third thing was the part of the app that decides which words are the name and which are the password. People write signs however they like, and the signs used forms I hadn't planned for. A Korean label could be split into two words. The label could sit in the middle of a line with nothing around it, as in `CAFE_MOMO PW 1234`. A Korean particle could be stuck to the end of it, so the sign says the equivalent of "password is". The label could come after the value, in brackets. Or the name could be inside a sentence, like "choose CAFE_MOMO in Settings".

![Five lines from signs, read by the parser before August 17 and now]({img}/parser.png "Both versions of the parser, compiled as they were and run on the same lines.")

The fix was mostly about where to look. The app now matches labels against a copy of the line with the spaces taken out, so a label split in two still counts. It still uses the original line to find where one word stops and the next begins. In October the parser got unit tests of its own for the common ways a label is laid out, so those can't quietly break again.

## A thumb isn't a mouse

That same day I found the hand-fixing tool was nearly useless.

The chips could only be dragged. They sat inside a card that scrolls. Picking up a small chip inside a scrolling card with the thumb of the hand that's holding the phone is something you can just about do on a desk. Most of the time the card scrolls instead, and the chip goes back.

![Dragging a chip and tapping one]({img}/tap.gif "An illustration of the two ways to place a chip, not a screen recording.")

Now a tap puts the chip into the first empty box. If both boxes are full, or you want to choose, you hold the chip and pick where it goes. VoiceOver users get the same choice as an action, without dragging at all.

## Since then

In November the app got a live mode that reads the sign while you point the camera, so you don't have to take a photo first. You can also pick words straight off the photo by running your finger over them, for the times the app picked the wrong ones. And when a password could contain letters that look alike, such as a zero and a capital O, the app offers the other versions to try.

What I take from August is narrower than it sounds. I had a theory about what made signs hard, and I wrote a lot of good code for that theory before I looked at a sign. The photos had three problems in them that my theory didn't include. One of them was a QR code, which needs no reading at all.

![MyFi today: reading a sign, and a QR code to share]({img}/app.png "Today's app, with sample networks.")

[MyFi is free to download]({app}). If the sign in front of you has a QR code on it, take a photo of the whole sign and the app will use the code.
