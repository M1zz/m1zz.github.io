---
title: Walk and nothing is saved, drive and a walk appears
description: My map is only supposed to record walking. For two months the checks that enforce that were wrong in both directions, and both mistakes were silent.
date: 2027-02-06
app: Buktu Buktu
page: FootprintDiary
store: 6789952970
tag: buktubuktu
image: https://m1zz.github.io/FootprintDiary/img/en/og.jpg
---
A car waiting at a red light and a person standing on the pavement next to it are moving at the same speed. Both are doing zero. If the only thing you know about a phone is how fast it's going, you can't tell which of them it belongs to.

I make [Buktu Buktu]({app}), an iPhone app with a map that starts as a blank sheet of paper and fills in where you walk. It has one rule that everything else depends on: only walking counts. A drive across town shouldn't leave a mark.

That rule is one sentence. Keeping it took a row of checks, and for two months the checks failed in both directions. People who walked got an empty map. Then a car that stopped at a light got a walk it never took.

![The same made-up trip under the rules before and after October 13]({img}/drive.gif "A trip I made up, fed second by second to the app's rules from before and after the fix. Orange dots are the car.")

## One rule, two checks

On August 13 the app stopped recording the places you stayed and started recording the path between them. My note from that night says how the rule would be kept. The phone's motion sensor says whether you're walking or running, and the app only listens for positions while it does. As a second line of defence, any position moving faster than 6 metres a second is thrown away. That's about 21 km/h, faster than most people can run for long.

So there were two checks, the motion sensor and the speed limit. If the first one missed a car, the second would catch it.

Both checks were written to keep cars out. Nothing in that note is about the other direction, where a check turns away someone who is walking.

## The checks that said nothing

A position has to pass several of these before it becomes a dot. I'll call them gates. By August 19 I had found four that could close without telling anyone.

![Six gates a position passes, and when each one was fixed]({img}/gates.png "The gates in the order a position meets them. The last one didn't exist until October.")

The motion sensor was the worst. If you've refused an app permission to read motion, iOS doesn't send an error when the app asks. It just never answers. My code was waiting for the word "walking" before it would record, the word never came, and so the walk never started. The person had done nothing wrong that they could see. They'd tapped "Don't Allow" on a question about motion and fitness at some point, and now their map was white.

I had even written a line for this on August 13. If motion wasn't available on the device, the app would record anyway and let the speed limit do the work. But a phone that has the sensor and a user who said no is a different case, and that one fell straight through.

Location had the same shape. The app only kept recording with the screen off if you'd chosen "Always" for location. iOS asks about that in a second prompt, some time after the first, and it's easy to miss. Everyone who missed it got a dot only while they walked with the app open in their hand.

Then there was the bench. iOS will pause location updates by itself when it thinks you've stopped moving. I hadn't written the piece of code that hears about the pause, so nothing ever started it again. Sit down halfway through a walk, and the rest of the walk was gone.

I fixed all of these on August 19, in two commits less than three hours apart. If motion is denied, the app doesn't wait. If motion hasn't said anything for 25 seconds, it stops waiting. Background recording works with the ordinary location permission. A pause gets restarted.

Four days later I found the 25 seconds had a hole in it. The sensor sometimes answers with low confidence, or with "unknown". I'd been counting those as answers, which switched off the 25-second safety net. In the battery-saving mode, which doesn't use steps, a real "walking" might then never arrive.

![Whether a walk is saved under three versions of the motion check]({img}/motion.png "The same four situations under three versions of the code. Orange means you walked and got nothing.")

## A screen that counts what it threw away

The trouble with every one of those was the same. From outside, a gate that's shut for a good reason and a gate that's stuck look identical. Both give you white paper.

So on August 19 I also added a screen that's really a developer's tool, and left it where anyone can open it. It's under Settings, called Tracking Status, and it counts how many positions were dropped at each gate since you opened the app, with the reason next to each number. Not detected as walking. Low accuracy. Faster than walking. Too close to the previous point. It shows the permissions too, and whether low power mode is on.

My note from that day says what it's for: to answer "I walked, so why is there no line?" without guessing.

The same day I changed what happens to a doubtful position. The app draws a dot only if the position is accurate to 25 metres, but it stores anything up to 60. The reasoning is in the code. The drawing can get better later. A point I didn't keep today can't be brought back by any method.

## What I let in

There was one more change on August 19, and it's the one that went wrong.

The motion sensor takes tens of seconds to decide you're walking. Until it decides, the app isn't listening, so the first 100 to 200 metres from your front door went missing on every walk. The phone's step counter is much quicker. Steps start arriving within a few seconds. So I let steps open the gate. If the step counter had counted anything, you were walking.

I wrote a comment above that code. Steps only switch recording on, it says. Telling cars apart stays with the motion sensor, and the speed limit already protects the rule.

I also taught the app about red lights that day, the pedestrian kind. If the sensor says you've stopped but you took a step in the last 90 seconds, recording carries on. Waiting to cross and looking in a shop window are part of a walk.

Put those two together and get in a car.

The step counter doesn't send new steps. It sends a running total. After your first walk of the day the total is above zero and it stays there, so "has it counted anything" is true all day long. In the car, the motion sensor says "driving" and recording stops. Then the car shakes, the step counter thinks that was a step or two, and it reports. The total is above zero. Recording starts again, and the 90 seconds of grace begin.

Now the speed limit is the only check left, and you're at a red light. Your speed is zero. Zero passes.

## Fifty-five days

That was in the code from August 19 until October 13. In the trip at the top, the old rules leave 33 dots that no foot ever made: three where the car pulled away, one at the light, and 29 along a stretch of slow traffic. At 14 km/h a traffic jam is a perfectly good jogging speed.

![Dots left by each stretch of the trip, before and after]({img}/stretches.png "The same trip, counted by stretch. The step updates in the car are my guess at what a shaking car produces, two or three steps at a time.")

The fix on October 13 starts with the small mistake. Steps are counted by how much the total went up, not by whether it's above zero.

That isn't enough by itself, because a shaking car really does add a step or two. So there's a sixth gate now. Once the app has seen evidence of a vehicle, it stops recording until there's evidence you've got out. The motion sensor saying "driving" counts as evidence of a vehicle. So do two fast positions in a row. Getting out means the motion sensor says "walking", or the step counter adds 16 steps within 20 seconds. A person walking takes thirty or forty steps in that time, and a car at a light manages a few at most.

Three smaller rules came with it. If the sensor says "driving" and "walking" at once, which it sometimes does, the app believes the driving. My note gives the reason: a wrong "walking" draws a line that doesn't exist, and a wrong "driving" only makes the app a few seconds late. A stop inside a vehicle no longer gets the 90 seconds. And when the app works out that you're in a car, it goes back and deletes the dots from the last three minutes, back to the last moment it was sure you were on foot. Those are the ones from pulling out of the parking space.

It costs something. In my made-up trip, the walk after parking starts twelve seconds late under the new rules, and it's one dot shorter.

Both new gates went onto the status screen the same day, with their own counts.

![The status screen after the made-up trip]({img}/status.png "A drawing, not a screenshot. The wording is the app's, and the counts are what the new rules produce on the trip above.")

## The same mistake twice

The empty maps of August and the phantom walk of October look like opposites. Reading the code again for this article, I think they were one mistake.

Each time, I'd written a check and only pictured it failing in one direction. The motion check was there to keep cars out, so I never asked what it did to a walker when it had nothing to say. The step check was there to let walkers in sooner, so I never asked what it let in behind them. And I'd trusted the speed limit to cover for both, when it can't see the difference between a parked person and a parked car.

The release notes for version 1.0.7 have a line for it: places where you stopped in a car no longer stay on the map as a walk. The status screen is still in Settings. If your map ever stays white after a walk, it's the first place I'd look, and it will usually name the gate.

The map and the diary in [Buktu Buktu are free]({app}). It still can't tell whose red light you're waiting at from your speed. It waits to hear sixteen steps.
