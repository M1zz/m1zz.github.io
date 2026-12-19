---
title: Green means the train goes past your stop
description: My subway guide reads the sign on a train with the camera and says board or don't. It took one day to find the right meaning of green, and three months to find a bug in four letters.
date: 2027-02-03
app: Korea Navi
page: KORA
store: 6775176578
tag: korea-navi
image: https://m1zz.github.io/KORA/img/en/og.jpg
---
On Line 4 in Seoul, a train with Sadang on its front is going south. If you're at Seoul Station and want the racecourse, south is the right way. The train is on the right platform and facing the right direction, and it will stop for good three stations before you get there.

Koreans read that sign without thinking. A visitor sees two trains on two sides of a platform, each with a word on it in an alphabet they can't read, and has about a minute.

[Korea Navi]({app}) is my subway guide for visitors to Korea, and this is the part of it that deals with that minute. You hold the phone up to the sign and the screen goes green or red.

![The camera pane showing no verdict, then green for a train to Oido, then red for a train to Sadang]({img}/camera.gif "Drawn from the app's wording and colours. The trip is Seoul Station to Seoul Racecourse Park.")

It took me one day to work out what green should mean. A bug in how it reads names took three months to notice.

## One name wasn't enough

Before the camera, the app did the usual thing. It printed the name of the last station on the line, in large letters, as the train to look for. On Line 4 going south, that's Oido.

The trouble is that not every southbound train says Oido. Some stop early, at Geumjeong or Ansan, and those are fine for most trips. So I kept a list by hand, for each line, of the places where trains turn back early. The app worked out which of those were past your stop and showed them as extra names under the main one. When that got crowded I cut it to two names and a count of the rest.

That list could only ever hold the turn-back points I knew about. And it answered the wrong question. It listed trains that were fine, and the rider's question is about the one train in front of them, which might not be on any list.

## Letting the phone read it

At three in the morning on June 19 I added the camera. The phone reads Korean text on the device, with no connection needed, and compares what it sees with the route.

The first rule was the obvious one. Any station your train will pass is a good sign. So is the end of the line in your direction. Any station behind you is a bad sign.

Ten and a half hours later I'd written down why that was wrong, with the Sadang train as the example.

![Line 4 with each station coloured by the first rule and by the second]({img}/line4.png "Both rules copied from the code of that day and run on the same trip.")

Sadang is a station your train passes on the way to the racecourse. So under the first rule, a sign reading Sadang was green. But a sign on the front of a train doesn't tell you what the train passes. It names the place where the train stops running.

The second rule is the one the app still uses. Green is your stop and everything beyond it. Red is everything before your stop, which covers the trains going the wrong way and the trains that give up early. The whole middle of the line changed colour that afternoon.

The same change took the big end-of-the-line name off the screen. The note says a single name misleads, because many are valid and some trains in the right direction stop short, and I can't list them all. A smaller version of the name came back three days later as something to compare against, but the camera does the judging now.

## Forty-one minutes on one small pane

The next evening I moved the camera out of a full-screen sheet and into a window on the main screen. Then I saved it five times in 41 minutes.

![Five versions of the verdict pane from the night of June 20]({img}/pane.png)

The first version showed a coloured border and a small note saying what it had read. That note was there, in the words of the commit, so green and red aren't a mystery. Two minutes later the name was larger. Six minutes after that it filled the pane, at 72 points, over a wash of colour, with the verdict as a small line under it. The name the phone read is the reason for the colour, and I'd decided the reason should be the biggest thing on the pane.

Then I undid part of it. At 12:24, just past midnight, I went through the app making sure a Japanese speaker never hit a stray Korean word, and I translated this name along with everything else. Five minutes later I put the Korean back on top. A rider who has just pointed a camera at a Korean word and sees "Sadang" in Latin letters has to take my word for it. If they see the same Korean shapes, they can check them against the sign they're looking at. The translation sits underneath, smaller.

In the middle of that run there's one more fix. The pane kept its colour after you lowered the phone. You'd scan a good train, turn to look at the other platform, and the screen was still green. Now three frames in a row with nothing recognisable clear the verdict.

## The sign on the wall

The second rule had been written for the display on a train. But a platform has other signs, and people point cameras at whatever has words on it.

The most common sign in any station is the one on the wall with the station's name in the middle and an arrow to the next stop. On September 19 I wrote up what the app did with it.

![What the app said about a platform wall sign before and after September 19]({img}/sign.png "The example from the commit. The verdict wording is the app's.")

You're at Express Bus Terminal, going to Ogeum. The wall says Gyodae with an arrow. Gyodae is the very next station, exactly where you want the train to go. It's also before your destination, and by my rule everything before your destination was red. The app was looking at proof that you were on the right platform and telling you not to board.

For three months the station you were standing in was on the red list as well.

So the rule got an exception. The station you're in no longer counts for anything. The next stop is a mild green. And when the sign shows both neighbours, one in each direction, the app gives no verdict, because that sign looks the same from both platforms.

## Yeoksam became Sam

The same day I found something worse, and it had been there since the first night.

Korean signs put a short word after the station name. Ogeum-haeng is a train bound for Ogeum. Yangjae-bangmyeon is the Yangjae direction. Seoul-yeok is Seoul Station. To compare names cleanly I'd written a small function that strips those endings off: haeng, bangmyeon, bang and yeok.

It removed them from anywhere in the name. They were supposed to come off the end only.

![Four station names and what was left of them after the old clean-up]({img}/names.png "I ran the old function and the new one over every station name in the app as of that day.")

Yeoksam is written with two syllables, yeok and sam. The function took the first one off and the app went looking for "sam", a single syllable that appears in fourteen other station names. Daebang lost its second half and became "dae", which appears in every station named for a university. If your trip put Daebang on the red list, a sign for any of a hundred stations could turn the screen red.

Twenty-one names were damaged like this, and fourteen were left as a single syllable. The fix was small. The text from the camera is left alone apart from spaces, since "Ogeum-haeng" already contains "Ogeum". A station name loses only a final yeok.

## Trains that pass your stop

In October the rule met a different kind of wrong train. Line 9 runs expresses that stop at 16 stations and pass the others. An express to the right terminal is green by every rule above, and it can still go straight through your stop.

So the app now reads the whole row. If the row with a good destination also has the Korean word for express, and the express doesn't stop where you get on or off, the verdict is a third one: this train skips your stop, take a local. I had to stop it matching the English word "Express" as well, because that word is printed all over Express Bus Terminal station.

In December two more things changed. The camera used to check only the train you were about to board. Now a sign is checked against every leg of the trip, so you can use it at a transfer without telling the app where you are. And it zooms, to 2 and 5 times where the phone can, for boards hung far down the platform.

There are limits I know about. The express list covers Line 9 and no other line yet. A simulator has no camera, so I test the judging by feeding it lines of text, and the December changes haven't been on a real platform with me yet.

The camera check is free in [Korea Navi]({app}), whichever leg of the trip you're on. If the screen turns red on a train that looks right, read the name in the middle of it. It'll be the Korean on the sign, and it's the reason.
