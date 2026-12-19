---
title: I deleted the whole trip and kept the next station
description: My Seoul subway guide showed a trip as ten boxes. One evening I cut it to a single block, and then found out what that block had to get right.
date: 2027-01-19
app: Korea Navi
page: KORA
store: 6775176578
tag: korea-navi
image: https://m1zz.github.io/KORA/img/en/og.jpg
---
At 5:35 on the evening of May 26, my subway app could show you a trip from Seoul Station to Gangnam in ten boxes. At 9:59 the same trip was one box and a button.

Nothing about the route had changed in those four hours. Line 4 to Sadang, change, Line 2 to Gangnam. I had only stopped showing most of it.

![The guidance screen at four moments on one evening, going from a list of ten boxes to a single block]({img}/evening.gif "Redrawn from the code as it stood at each of four saves that evening. The labels were in Japanese then and are translated here.")

[Korea Navi]({app}) is an iPhone guide to the subway in Korea for people who are visiting. I started it the day before, on May 25, for Japanese tourists in Seoul. It finds the route, like any subway app. The part I cared about comes after that, when you're standing on a platform with a train on either side and station names in an alphabet you can't read.

## Ten boxes

The first guide was a list, because a trip is a list. Take this train. Here's where that train is at the moment. The next stop will be this. Change here. Take that train, and so on down to a grey button at the bottom for when you'd arrived.

It was all correct, and on a platform nearly all of it is about later. The change at Sadang is seven stops off. The second train is a problem for a different platform. The thing you need is in the first box or two, and it looks the same as the other eight.

My first idea was to let you clear the list as you went. You'd swipe a ride away once you were on it. That lasted one save. A list that scrolls up and down has its own opinion about what a finger moving across it means, and the scrolling won every time. The next save replaced the swipe with a small "boarded" button on each ride.

At 9:13 I added a bar along the bottom that said what to do at this moment: tap when you're on the train, then tap when you're off. The current ride stayed bright and the others went dim.

So now the screen had a bar telling you the one thing to do, sitting under a list of everything else.

## One train, one block

Twenty-five minutes later the list was gone. The note I left with that change says the screen now shows only what to do right now. Rides you'd finished disappeared, and rides still to come weren't drawn at all. About 480 lines of code that drew the list went with it.

That version counted steps. Two trains made four steps: wait for the first, ride it, wait for the second, ride that. There was a little row of four dashes at the top to show how far along you were.

It was gone 21 minutes after that. On a platform you don't think in steps. You think in trains. So a trip with one change became two blocks, one for each train, and changing lines stopped being a step of its own. It's just where the first block tells you to get off.

The whole trip did come back, ten days later, in a different place. On June 5 I added a screen between choosing your destination and starting: both stations, the lines, where you change, how many stops. You read it once, before you leave, when you've time to read. Then you press start and it's out of the way.

## A train that doesn't exist

With one block on the screen, everything in it gets believed. Mine opened with the train to look for, in the largest letters: Line 4, the train for Oido. That's what the sign on the platform says, so you match the two and get on.

Then you change at Sadang, and the second block says to look for the Line 2 train for Gangnam.

There isn't one. Line 2 is a circle. Its trains don't end anywhere, and the signs say inner loop or outer loop. My code worked out direction by asking where the train finishes, and on a circle it gave up and used the station where you get off.

![What the app told riders to look for on two Line 2 rides, before and after May 28]({img}/loop.png "I ran the route code from each of those days on the same two trips.")

In the ten-box list this was one odd label among many. As the headline of the only block on the screen, it sends somebody up and down a platform looking for a word that isn't on any sign. I fixed it on May 28, the fourth day, so the loop says which way round.

The second line of that block had been right the whole time. Next stop, Bangbae. Whatever a train calls itself, it can only go to one next station, and the display inside the car shows it once you're moving.

## The biggest word

I'd already begun to trust the next stop more than the name of the train. At about one in the morning on May 27, I made it the main thing in the block.

Until then it had been a small row: where you are, an arrow, the next station. The station was written large in Japanese, since the app was in Japanese, with the Korean in tiny grey letters underneath. That's exactly backwards. The display in the train is in Hangul. A visitor is matching shapes, and I'd printed the shapes they need at the size of a footnote.

![The next-stop card at three points, with the Korean name growing from 12 points to 44 and settling at 32]({img}/hangul.png "Type sizes are from the code. The cards are drawn to scale with each other, not copied from the screen.")

So the Korean went up to 44 points, the largest text on the screen, and the reading in your own language went below it as a help. Forty minutes later I'd shrunk the card again, because it now filled the screen and came with two sentences of advice nobody would read on a platform. The advice became a one-time tip. The order stayed: Hangul first and big, your language second and small. It's 32 points today.

## After the doors close

Once you tap that you're on, the block has a different job. The train to look for no longer matters. What matters is where you get off, and how soon.

That same night the block learned to change with the distance. Far out, the station where you get off sits there quietly in grey. With three stops left it turns orange and says to get ready. At one stop it's red, and when you arrive it's green and large.

![The get-off card at four distances from the station]({img}/countdown.png "The rule is from May 27. Colours, words and sizes are today's.")

There's a risk in a screen this sure of itself, and I found it in June. The app counts stops partly by the clock and by the phone's own sense of the train moving, and it can get ahead of the train. If it does, a big red "next stop" is how somebody ends up on the wrong platform one station early. Since June 19 the loud version only fires when the position has been confirmed by something outside the phone's own counting, such as the city's live train data, GPS or the announcement in the car. When it hasn't, the card says to check the station name before getting off.

## Keeping it at one

The file that draws this screen was 1,389 lines long on the night I deleted the list.

![The length of the guidance screen's code at five points, from 1,389 lines to 4,570]({img}/size.png "Line counts of one file. It holds the station search and the route screen as well, so read it as a trend.")

Everything added since has wanted a place in that block. A camera that reads the sign for you. A hint for people with luggage. The name of the train came off on June 19, when I decided the direction of your own stop was a safer thing to show, and went back on June 22 as one small line at the top, so you can hold it up against the sign on the platform.

So deleting turned out to be a chore that comes round again. On November 29 I went through the screens with one rule, that a screen says a thing once. A title that repeated the destination came off the progress drawing. Korean names that appeared twice in a row lost the second copy.

![The route screen, the block before boarding, and the block on the train]({img}/app.png "From the App Store pictures, taken in October. A few labels have moved since.")

Routes, the direction to take and the camera check are free in [Korea Navi]({app}). The alerts for getting off are free for your first three trips and a one-time purchase after that. The route screen still shows the whole trip, every change and every stop count. It's there before you press start, which is the last moment you'll have time to read it.
