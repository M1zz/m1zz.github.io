---
title: Noise makes clouds, not a moon
description: I drew the moon in my sleep app with code instead of a picture. It took one long evening to make it look like a moon, and three more months to notice it had clouds.
date: 2027-04-05
app: Dalbit
page: Dalbit
store: 1626715109
tag: dalbit
image: https://m1zz.github.io/Dalbit/img/en/og.jpg
---
Look at the moon on a clear night and you'll see dark patches on it. On a phone screen, painted on a ball, those same patches look like clouds drifting across it. I found that out from my own app's screenshots, about three months after I'd drawn the moon.

I make [Dalbit]({app}), an app for falling asleep to sound. You build a mix of rain, birds, water drops and so on, and you play it by touching a moon in the middle of the screen. On August 20 that moon turned from a flat drawing into a real 3D ball that catches light from one side. Its surface isn't a photo or an image file. The app paints it with code when it starts, so every crater on it comes out of a formula.

That evening was a series of moons that looked like something else. This is the list, in the order I found them.

![Four stages of the moon's surface from the evening of August 20]({img}/stages.png "Baked with a Python copy of the app's surface code at each stage and lit simply. The lighting isn't the app's, and crater positions may differ slightly.")

## Clouds

The first version, at 18:02, used noise. Noise is the standard tool for making natural-looking surfaces in code. You layer random bumps of different sizes on top of each other and get something that looks like terrain, or marble, or smoke.

What it didn't look like was the moon. I wrote the reason in the next commit, a couple of hours later: noise is a cloud stain, not a moon surface. The moon looks like the moon because of three things noise doesn't make. Round craters, which are bowls with a raised rim around them. Seas, which are wide, smooth, dark plains. And rays, the bright streaks thrown out from the biggest craters.

So I drew those three on purpose. There are 110 craters. Each is a dug-out bowl with a ridge around the edge. Most are small and a few are big, and the big ones are drawn first so the small ones land on top of them, the way real craters overlap. Spreading them evenly over a ball needs a small trick: if you pick the height on the ball evenly instead of the angle, they don't bunch up at the poles. The seas come from very slow noise, and fewer craters survive on top of them, because on the real moon lava covered the old ones.

## Too bright

The first render of that, at 20:25, was white. The lit side was so bright that the craters on it vanished. Everything I had just added was only visible on the edge where the light fell away.

I turned the light down from 6200 to 3900 and made the difference between the bright highlands and the dark seas a little smaller. That's panels two and three above. Same surface, and only the light changed.

## Too soft

At 23:20 the moon was the right shape and too blurry. The reason is arithmetic.

The texture was 768 pixels wide, wrapped all the way around the ball. You only ever see half of a ball, so 384 of those pixels faced you. On screen the moon was 220 points wide, which is 660 real pixels on a 3x phone. The phone was stretching 384 pixels over 660. That's blur, no matter how good the craters are.

![Texture pixels facing you at 768 and 1536 wide, against the 660 pixels on screen]({img}/texels.png "The numbers from the commit. At 1536, 768 pixels face you, a little more than the screen needs.")

Doubling to 1536 fixes the numbers, and it had a cost. The code checked every crater for every pixel of the texture. At 1536 by 768 that's more than 100 million checks, every time the app starts. So the craters were sorted into 96 bands by latitude, and each row of pixels only checks the craters that can reach it. To keep a grey ball from sitting there while all that runs, the app first puts on a small 384-wide version, then swaps in the sharp one when it's ready.

The edge needed its own fix. Near the rim of a ball you look at the surface at a steep angle, and the texture gets squeezed. Without a setting called anisotropic filtering, which samples more carefully along that squeeze, the craters on the edge smeared. The commit calls this the spot where the difference in sharpness was biggest.

## Scratches and stamps

Sharper showed two more problems.

The rays looked like scratches. Bright straight streaks on a clean grey ball read as damage. I cut their strength from 0.20 to 0.075 and the number of streaks from 11 to 6, until they were a faint smear.

The crater rims looked drawn on, like someone had used a stamp. Each crater's floor was a bit darker and its rim a bit brighter, and the code switched between the two in a single step. A hard step makes a hard line, and a perfect circle with a hard line around it reads as ink. That line became a smooth blend.

## Backwards

That same night I found the moon turned the wrong way. Drag your finger right and the face of the moon went left.

The flat version of the moon, before August 20, had been right. When I moved to 3D, I had put a minus sign in front of the turning angle. The 3D system didn't need it. A positive angle already moves the front of the ball to the right, the same as the old drawing. The minus came out.

## Clouds, again

That was the evening. The moon went out to people with dark, sharp-edged seas on it.

On November 21 I looked at it again and saw clouds. The seas were half as bright as the land around them, and they had crisp edges. On a ball that was also lit from one side, a dark shape with a crisp edge doesn't read as the ground. It reads as a shadow cast from above, by something floating over the surface.

![The same moon with August's seas and November's]({img}/seas.png "Baked with a copy of the app's surface code, before and after November 21, seen from the same side.")

Here is a screenshot from the app's own folder, saved on October 9. The store pictures are made from it. That big patch across the middle is a sea.

![The app on October 9 with a dark sea across the moon]({img}/app.png "From the app's own screenshot folder.")

So I did to the seas what I'd done to the rays. They went from about half the brightness of the land to nearly as bright, 0.38 to 0.68, and their edges got much wider so there's no line to catch the eye. The comment above that code now says why. The moon's shadow comes from the direction of the light, and a sea should only be a faint pattern in the ground.

The same day the 3D moon got that shadow from light. Until then it was always full. Now while you listen the light slowly swings round to the side, the way it does between a full and a half moon, and when you stop it swings back.

The seas had been made with noise all along. The first note I wrote that evening in August already said what noise looks like on a ball.

## A moon you push

There was one more thing that night, and this one you feel rather than see. Turning the moon caught.

The screen part of the app tells the 3D part where the moon should be facing. I had been asking for those changes with an animation, and the 3D view doesn't animate them. It jumps. So when you let go, or swiped to the next sound, the moon snapped to its new angle in one frame.

![Three ways the moon has turned a full circle for one swipe]({img}/spin.gif "Run from the app's spring settings, slowed to half speed.")

Now the screen part only names the angle it wants, and the 3D part chases it a little every frame, like a weight on a spring. It's tuned so it never overshoots. My first setting was the one that keeps the moon close behind your finger, and for a full turn to the next sound that was wrong. It shot off and was over almost at once, and it looked like a flick. The same evening it got a second, softer setting for long distances. Far from the target the moon starts slowly. Close, it stays right on your finger. A full turn settles in about 0.8 seconds.

## What I still don't know

All of this was checked on a simulator. On August 20 I wrote down that battery and heat on a real phone hadn't been measured, and that for a sleep app someone should leave it on for a few hours to see. I left a switch so the old flat moon could come back if it was a problem. That note is still unticked.

[Dalbit is free to download]({app}). Next time the sky is clear, compare its moon with the real one. The seas on mine are quieter than the ones up there, on purpose.
