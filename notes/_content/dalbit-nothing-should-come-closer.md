---
title: Nothing should come towards you in the dark
description: It took a sleep app four years to shrink to a single moon. Then I made the moon fly at people who were trying to fall asleep.
date: 2026-12-26
app: Dalbit
page: Dalbit
store: 1626715109
tag: dalbit
image: https://m1zz.github.io/Dalbit/img/en/og.jpg
---
You're in bed with the lights off. Rain is playing from your phone. On the screen, far away and straight ahead, a small grey dot appears. It grows, slowly, right in the middle, until it's as wide as your palm. Then it slides off to one side, and behind it there's another dot.

I built that in August and thought of it as relaxing. I was picturing a drift through space.

[Dalbit]({app}) is an app for falling asleep to sound. You layer rain, water drops, birds or a piano into a mix, and a timer fades it out after you've gone. The name is Korean for moonlight, and nearly everything you do in it, you do by touching one moon. This is about how it got down to that moon, and about what I did wrong once the moon was all I had to play with.

## Before there was a moon

It didn't start with me alone. I made the first commit on May 22, 2022, and other people's commits followed the next day. Version 1.0 was marked complete a week later. The app was called Lullaby Recipe then, and the screen where you made a sound had three rows, for a base, a melody and something from nature. You picked one from each and pressed Blend.

In 2023 a team rebuilt it under the name RelaxOn. Most of that work was theirs and not mine. Their version had a dial with four rings, one inside another, for how often a sound repeats, how loud it is, how high, and which variation you hear.

Then it sat still for more than two years. When I picked it up again at the end of 2025, the idea from 2022 still looked right to me. There's plenty of white noise in the world, and what takes the time is finding the one that suits you. If you build your own and keep it, you only have to look once.

What didn't look right was how much there was to press. In June 2026 the first screen had a title, two round buttons, a row of suggestions, a glowing ball and a small player at the bottom.

![Four versions of the main screen, from three rows of choices to one moon]({img}/homes.png "Drawn from the layout code of each version. The second one is the screen for shaping a sound, the others are where you began.")

On June 18 I took out the title, the suggestions and the player, and left one very large play button. I had people who can't see the screen in mind as well. One big target is easy to find, and there's always something for it to play.

Three days later the button was a moon. Tap it and the sound starts or stops. Roll it sideways for another sound. Roll it up and you get the timer, roll it down and you get your saved mixes.

## The ball that came back

Rolling was harder than it sounds. I'd push the moon to the left and it would slide a little, then bounce back to where it was. It didn't look like a ball going round. It looked like a ball refusing to.

On the night of June 21 I decided the swipe wasn't being recognised. It took 50 points of movement to count, a point being the unit a phone measures its screen in, so I cut that to 24 and wrote it down as the cause.

Nine minutes later I committed the real one. To animate something, I was handing the system a first picture and a last picture and letting it fill in the middle. For a full turn, those two pictures are the same. The play symbol starts in the centre and ends in the centre, so the system worked out, correctly, that nothing had to move.

![A full turn drawn by blending pictures, and by blending the angle]({img}/roll.png "The same full turn in seven steps. In the top row the start and the end match, so there's nothing to fill in.")

The fix was to have the system blend the angle and redraw the surface at every step. The symbol goes round the edge, disappears behind, and comes back on the other side.

I fixed the cause and left the first fix in. The 24 points stayed. The whole screen listens for that swipe, so from then on a finger that only brushed it changed the sound. That went on for two months. On August 21 I raised the distance to 130 points, which is about a fifth of a turn, and added a small tap you feel when you've gone far enough.

## A shadow nobody could have seen

While a sound plays, a shadow creeps across the moon. It isn't a progress bar. I wanted a way to feel that time was passing without showing a number, because numbers wake you up.

In August I found that it had been standing still.

The code was running. The shadow took almost nineteen minutes to cross, and I'd used the standard gentle curve, the kind that starts slowly and ends slowly. Stretched over nineteen minutes, the slow start lasts longer than anybody looks at the screen. In the first 24 seconds after it got going, it covered less than a thousandth of its path, and its edge is blurred as well.

![The moon's shadow at six moments, before and after the fix]({img}/shadow.png "Both versions of the shadow's timing, worked out at the same moments. In the top row, minute one and minute two are nearly the same picture.")

So it moves at a steady pace now and takes eight minutes. I'd mixed up slow and calm with not changing. It was a useful thing to learn, and I went on to learn it too well.

## Who is moving?

On August 20 the moon became a real 3D ball, with craters and light coming from one side. It looked good, and I wanted it to float.

First I let it wander a little. That looked like a moon sliding around on a screen. What I was after was the other thing, the feeling that you're the one drifting. For that, everything has to shift together, with the near things shifting more than the far ones. So I tied the stars and the moon to one slow sway.

It still only swayed. To really travel, I decided, you have to pass something. That evening I gave the moon a path. It would come out of the distance, go by and fade, while a second one set off behind it, so there would always be one on the way.

Then I noticed that the stars were moving inwards, towards the centre, which is what you'd see if you were going backwards. I turned them round. The bodies now came from dead ahead, grew, and only slipped aside at the last moment. All of it finally said the same thing: you're moving forward.

Each of those steps made the one before it more convincing. I never stopped to ask what it was convincing you of.

One warning sign did turn up that night. The journey ran on the clock, so when you opened the app the moon might be anywhere, or mostly gone, and the moon is the thing you press. I patched that too. The trip would start over whenever you came back, and the moon would wait in front of you for a while before leaving. I'd noticed that my only button flew away, and my answer was to delay the flight.

## It reads as a collision

The version with the travelling moon went out in October. On November 21 I took the journey apart.

The note I left explains it in a line. Something that grows as it comes straight at you is read, by instinct, as something that's about to hit you. In a game that's the point. In an app for falling asleep it's close to the worst thing you could put on the screen, and I'd put it there on a loop, with a new one roughly every minute.

Earlier that same day I had tried to rescue it by making the trip twice as long. That gave you a slower collision.

![August's approaching moons next to the single moon of today]({img}/approach.gif "Two minutes squeezed into five seconds, using the app's own formulas for both paths. The drawing of the moon is mine.")

Now there's one moon and it stays in the middle. It drifts by a few points over a minute or two, in a loop that doesn't quite repeat. It still moves nearer and further, but the size changes by less than two percent either way, which you won't notice.

![How large each body looks over four minutes]({img}/size.png "Worked out from the two versions of the path. The pink and orange lines are the moons that came and went.")

The feeling of floating didn't go away with the journey. The stars and some faint clouds far behind them carry it now, along with that slow sway. A blinking spaceship and some flat planets used to cross the sky too. They left the same day, since a light that blinks is asking to be looked at.

The shadow got another repair as well. The 3D moon had lost it, and since that day it's made by the light itself. While a sound plays, the sun moves slowly round to the side. When you stop, the moon fills up again.

## One thing to press

![Dalbit today: the saved sounds, the moon and the timer]({img}/app.png "Dalbit now. The other two screens are above and below the moon, and you roll it to reach them.")

There's a comment at the top of the moon's file now, and it begins with "don't make it come towards you". Below it are the reasons. One is the collision. The other is simpler than anything about instinct: this is the thing people touch, so if it leaves the middle of the screen, they don't know what to press.

Four years of taking things away had ended with one object that does everything, and that's why it was the wrong object to send on a trip.

[Dalbit is free to download]({app}), and so is listening to its sounds. Start one and put the phone face down if you like. The moon will be where you left it.
