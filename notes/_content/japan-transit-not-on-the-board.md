---
title: The departure board almost never names your stop
description: In Japan a board tells you where the train ends, not where it stops. I built an app that reads it for you, and its first version sent people the wrong way.
date: 2027-01-20
app: Japan Transit
page: JapanTransit
store: 6827173470
tag: japan-transit
image: https://m1zz.github.io/JapanTransit/img/en/og.jpg
---
You're at Shinjuku station, late in the evening, going to Hachioji. There are three trains on the board. One says Takao, one says Toyoda and one says Ome. None of them says Hachioji.

The train to Takao will get you there. The one to Toyoda goes the right way down the right line and ends one stop before yours. The one to Ome follows your line just as faithfully as far as Tachikawa, and then turns off onto another.

![Three trains on a board at Shinjuku and where each of them really goes]({img}/three-trains.gif "The trains are from one of my test boards. The route and the stops come from the app's own line data.")

I make [Japan Transit]({app}), an iPhone app for people riding trains in Japan who can't read the board, or who can read it and still don't know. It finds you a route, but plenty of apps do that well. What I wanted it to do is the part that happens on the platform: you point the camera at the board or at the front of the train, and it tells you whether to get on.

That sounds like a job for reading letters. It turned out to be mostly a job of knowing what the letters leave out.

## One ride in ten

A board gives you the type of train and the place where it ends. Your own stop is only up there if you happen to be riding to the end of the line.

For this article I counted how often that is. The app holds 85 lines. If you take every possible trip that stays on a single line, from any station to any other, there are 24,604 of them.

![Of 24,604 possible rides only 2,360 end at the last stop of a line]({img}/rides.png "It's a count of possible trips, not of how many people make them.")

So if you look for your own station on the board, nine times out of ten you're looking for something that isn't there.

The question has to be turned round. Forget your stop. Which of the names up there would carry you through it?

## The list of good names

The first working version came together on October 21, with 20 lines around Tokyo. When you pick a route, it builds two lists of station names. One holds your stop and everything beyond it, and a train going to any of those is fine. The other holds the places that are no use to you, behind you or too soon. The camera reads a row, the app looks for a name from either list, and you get green or red.

There's a second check, because the right direction isn't enough. A train to Wakoshi from Shibuya passes through Kita-sando, unless the board also says express, in which case it goes straight past. So the app carries lists of which types stop where, and 29 of the 85 lines have a type you need to look out for.

The lists have to reach a lot further than the app does. In Japan a train often runs off the end of its own line and carries on along another company's. A local from Shibuya can say Kotesashi, which is a long way out on a different railway. If the app has never heard of it, it can't tell you that this odd name is a perfectly good train for somewhere two stops away.

![The number of lines in the app and the number of far-off names it has to know]({img}/names.png "Counted from the data on those three dates. The orange bars are destinations printed on boards that the app has no route to.")

That first night it had 20 lines, and 75 names of places it couldn't take you to.

## The train that turns off

Then there was this. You're at Shimbashi, going to Nishi-Magome, the last stop on the Asakusa line. Along comes a local for Misakiguchi.

The October 21 version says: board.

I know, because I ran it again for this article. It's wrong. Trains for Misakiguchi leave the Asakusa line partway, at Sengakuji, and head south on another railway. Nishi-Magome is down the other branch.

My list for that line had a note that trains can leave at Sengakuji, with the names of where they go. I'd filed those names as good ones, since they're forward and not back. For somebody getting off before Sengakuji, they are good. For somebody going past it, they're the one kind of train that feels right the whole way and isn't. It even gets to the junction on your line, stopping at your stations.

![What three versions of the app said about the same trains]({img}/verdicts.png "I ran the code and data from each date on the same rows of text. The empty box is a train the app was right to refuse, for a reason that wasn't true.")

The fix came on October 26, along with 39 more lines. Now the app looks at where the junction falls. If it's before your stop, every name down that branch is on the bad list. If you're getting off first, they stay on the good one. The same train can be green for you and red for the person next to you, and that's correct.

Of the 85 lines in the app today, 18 have a junction like that.

## No, for the wrong reason

Look at the one empty box in that chart.

Until late November, the train to Toyoda got a red light, which is right, and the words "opposite direction", which is nonsense. It's going exactly your way. It just gives up one stop early.

The app had two lists, so it had two answers, and everything on the bad list was called opposite. If you read that on a platform, the sensible thing is to walk over to the other side. Then you really would be going the wrong way. A red light with a false reason can do as much harm as a false green one.

On November 21 those trains got their own answer: it doesn't go that far. Somebody who reads that stays on the same platform and waits for the next train, which is what they should do.

## Fifteen boards I drew

How do you test something like this without being on a platform?

On November 21 I wrote a script that draws departure boards, fifteen pictures in all, each with a known right answer. There's the fast train you can take, the fast train you can't, the one that ends early, the one that turns off, and the loop line where the only clue is a word for which way round it's going. The pictures go through the same letter-reading the camera uses, and the answer has to match.

![Three of the test boards with the app's answers]({img}/boards.png "Three of the fifteen. The first two show the same line: a local with a strange name on it, then an express with a familiar one.")

They're good for catching me when I break something. They're also clean, straight, evenly lit and drawn by the same person who wrote the code. My list of what to do next still begins with trying the camera in a real station.

## Getting it out in time

At first the camera was somewhere you went. You opened the route, found the button and pressed it. On a platform, with a bag, as a train pulls in, that's too many steps.

Through the end of November it moved closer. It became part of the step-by-step guide, already open on the screen while you wait. Then shaking the phone was enough to bring it up, for whichever train you're supposed to be catching. The answer also comes as a buzz, one kind for yes and another for no, so you can keep your eyes on the train.

![Finding a place, choosing a route, and the sign to look for]({img}/app.png "Japan Transit today. The dark panel shows the words as they're written on the platform sign.")

The route screen does a quieter version of the same job before you leave. It draws the line with your stop marked, and lists the names that are fine to board and the ones that aren't, in the writing you'll see on the board.

That list is the app, really. The camera is a fast way to look something up in it.

[Japan Transit is free]({app}), and it works without a connection, since all 85 lines are stored on the phone. Pick somewhere you'd like to go and look at the names it says are fine to board. Most of them won't be the place you're going.
