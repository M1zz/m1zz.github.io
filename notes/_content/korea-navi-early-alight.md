---
title: The dangerous direction for a subway app is early
description: My subway guide counts stops for you. I spent weeks making the count keep up with the train before I saw that the real risk was the count getting ahead.
date: 2027-03-24
app: Korea Navi
page: KORA
store: 6775176578
tag: korea-navi
image: https://m1zz.github.io/KORA/img/en/og.jpg
---
A subway app that counts your stops can be wrong in two directions. If it's one station behind, the doors open, you see your station's name on the wall, and you get off while the phone is still catching up. If it's one station ahead, the phone tells you this is it, you step out, and the train leaves you on a platform you've never heard of.

The first mistake costs you nothing, and the second costs you a train. For most of a month I worked on this app as if they were the same mistake.

[Korea Navi]({app}) guides visitors through the subway in Korea. You pick two stations, it tells you which train to board, and once you're on it follows along and warns you before your stop. This is about that following along: how the app counts, what happened when I noticed which way it leaned, and how many tries it took to say "I might be wrong" on a small screen.

## Counting by the clock

The first version of the count, on May 27, was arithmetic. You tap a button when you board. The timetable says how long the ride takes, so the app divides that by the number of stops and moves one station forward each time that many seconds go by. If there's no timetable for the ride, it uses two minutes a stop.

It works anywhere, which matters underground where there's no GPS. It's also blind. It has no idea whether the train is moving.

I knew that much, so the same version let you tap the current station to correct it. Nothing on the screen said you could.

## Counting by feel

The day after, the clock got company. GPS could name the station on the stretches above ground, and the phone's motion sensor counted stops below it. A train pulling out and braking is a rhythm you can feel with your eyes shut, and a phone can feel it too. On June 7 I rewrote that part. It sampled motion 25 times a second, up from 5, and kept track of two states, standing and moving. Each time moving turned into standing for long enough, it counted a stop.

On June 18 I wired in a fourth source, the city's live train feed, and blended all four. The list of safety rules from that day is worth reading again now. The count never goes backwards, and it never goes past your stop. The motion sensor can be at most two stops ahead of the clock, in case bumps get counted as stations. And when the live feed is connected, nothing can run more than one stop past the last station the feed confirmed.

Every one of those rules is about not getting ahead. I wrote four guards against one direction and still hadn't said out loud that it was the direction that mattered.

## The screen went around the guard

There was a hole, and it wasn't in the counting. It was in the last line before the number reached the screen.

The counter did all its careful blending and handed over a station. Then the screen compared that with the plain clock estimate and showed whichever was further along. That comparison dated from May 28, when the clock was the only thing sure to be running, and it was there so the count never slipped back. With the guards in place, it meant the clock could walk straight past them.

I took both versions of the rule and ran them on the same imaginary train. Six stops, two minutes each by the timetable. After the second stop the train is held for four minutes.

![The position of a delayed train over sixteen minutes, with the station shown by the June 18 rule and by the June 19 rule]({img}/rules.png "Both rules copied from the app's code and run on one made-up ride. The live feed is assumed to be connected and the motion count to be perfect. Grey is the real train.")

Under the rule from June 18, the screen says "Get off now!" at minute twelve. The train is at the fourth stop of six. It won't reach yours for another four minutes.

The guard and the way around it lived together for about twelve hours. At three in the morning on June 19 the screen stopped second-guessing the counter, and the note says why: a delayed train is no longer over-counted by the clock. The same change made the count react the instant a stop was sensed. Before that it only looked every 30 seconds.

## One ahead is still the wrong platform

Look at the blue line again. It's better, and it's still early. The guard allows one stop of slack, so on a train that's late enough, the fixed version announces your station while you're sitting at the one before it.

Nine and a half hours later I wrote the sentence I should have started with. It's the first line of that afternoon's note: over-counting, the app being ahead of the train, is the dangerous failure mode.

I couldn't make the count certain. What I could do was sort the sources by what they're able to know.

![The five sources of position, three that can confirm it and two that can only estimate]({img}/sources.png "The split the code makes when it decides whether a position is confirmed.")

The clock and the motion sensor work everywhere, and both of them are guessing. The other three can be checked against the world. So the loud part of the alert was tied to those. One stop before yours, the phone used to give a warning buzz and shake the card no matter what. Since June 19 it does that only if the position is confirmed. If the app is going on a guess, you get one light tap, and the card carries an extra line.

![The last-stop card when the position is confirmed and when it is estimated]({img}/cards.png)

"Check the station name before getting off" hands the job to something that's never wrong, the sign on the wall. Underground, until an announcement is heard or the feed answers, the orange line is the one the card shows. The app is guessing down there, and it says so.

## Four ways to say "fix me"

A count that never goes backwards has a cost. If it gets ahead, it stays ahead, and the only thing that can pull it back is you. So the correction that had been hidden under a tap since May suddenly mattered.

![Four versions of the current-station card, each showing the correction differently]({img}/tries.png "Redrawn from the code at each of the four saves. The wording is the app's own.")

Just after midnight on June 21 I gave it a line of its own on the card: not here, tap to change station. That made it findable. It also meant that on every ride, including the ones where the app was sure, the card carried a sentence suggesting it might be wrong.

Fifteen minutes later I took the line off again. The app already rated its own confidence, and it already had a prompt for when that was low. So the card now turns orange only when the app has nothing but the clock to go on. When it's confident, the card is clean.

That left a different problem. Confidence can come back in an instant, when the motion count agrees or a GPS fix arrives, and the orange would blink out with it. On June 22 that changed, and the note gives the reason: a rider should be able to see it clearing.

![The orange border around the station card shrinking away as the position firms up]({img}/drain.gif "The drain takes 1.6 seconds in the app. Drawn from the code.")

It empties like a countdown, so you can see it going. That same day a small pin button went onto the card, so the correction is there on a confident ride too.

## The count was right and the words were wrong

Then in December somebody wrote in about a ride where the count had been right.

One stop before yours, the card turns red and gives its warning. The words on it were "Get off at the next stop". The card changes the moment the train reaches the station before yours. So picture it: the train slows, the doors open, the phone buzzes, and a red card says get off. It read as an order to get off there and then.

![The same moment at the station before yours, with the old sentence and the new one]({img}/words.png "The stations are an example on Line 2. The sentences are the app's, before and after.")

I'd spent June making sure the app didn't put anyone off the train a station early by miscounting. This did it with a correct count and six ordinary words.

On December 4 the sentence became "One more stop to go", in all 24 languages and on the watch. It says what to do right now, which is stay on the train.

I've only changed the words. The buzz still comes at that same moment, with the doors open, and I haven't yet ridden with it to see whether it still feels like being told to leave. That's on my list.

## What it does on a ride now

The counting code is the one from June 19. It still takes the best of five sources, still refuses to go backwards, and still can't promise it isn't one ahead on a slow train. What changed is how sure the screen sounds. A confirmed position gets the full alert. A guess gets a tap and a request to read the sign.

Finding a route and seeing which train to board are free in [Korea Navi]({app}). The alerts for getting off are free for your first three trips and a one-time purchase after that. Whichever card you get at the end, the station name on it is in Korean, so you can hold it up against the one on the wall.
