---
title: The sticker starts before you press
description: My camera app began as a stamp punch with a lovely heavy click. The punch is gone now. What stayed is seven small frames from just before the shot.
date: 2026-12-28
app: Punching
page: StampCamera
store: 6779659029
tag: stampcamera
image: https://m1zz.github.io/StampCamera/img/en/og.jpg
---
A dog jumps. You see it, you think "oh", and your thumb comes down. By then the dog is standing on the grass again, looking at you, and that's the picture you've got.

You weren't slow. Everyone takes the photo a moment after the thing that made them want to take it. [Punching]({app}) is my camera app that cuts stickers out of what the camera sees, and some of those stickers move. For those, the moment after is no use at all. A moving sticker of a dog that has just finished jumping is a sticker of a dog standing still.

It took me a while to get to that problem, because at first I was busy with the sound of the button.

## A machine for punching stamps

The first version, on June 7, had a machine in the middle of the screen. It was a craft punch, the kind you squeeze, with a small window in the middle of it. You lined something up in the window and pressed the machine itself. It sank, clicked and sprang back, and a stamp with toothed edges dropped out and went into your collection.

For four days I worked on how that felt. Pressing down and letting go became two separate steps. The shutter went silent, and a punching sound about a second long took its place. The paper teeth got evenly spaced, six along the top and eight down the side. I added a vibration like a ratchet, as if the blade were biting through card, and the stamp popped out of its hole, wobbled and settled.

![The punching machine on the camera screen, and today's screen for choosing what to cut out]({img}/screens.png "On the left, the machine. On the right, the app today. Both use a sample photo.")

It was a toy, and the toy was the point. Then, in the early hours of June 12, I made the stamps move.

## The wrong second

The idea was simple. When you took a stamp, the app would keep grabbing small pictures from the camera for a little over a second. Twelve of them, ten a second, played in a loop inside the toothed edge.

It recorded the wrong second. Those twelve frames began when you took the shot, and by then whatever you'd reacted to was already over.

The iPhone has an answer to this. A Live Photo includes the time before you press as well as after, so I tried to use that. It's a short movie that the system makes for you. In my app it had to run side by side with another camera stream that I needed for the preview and the moving frames, and the two didn't get along. Sometimes the movie never came, with no error. Sometimes the frames stalled. A sticker that moves most of the time isn't something you can put on a button.

So by the evening of that same day, the Live Photo was out, and I'd built a small version of my own.

## Seven frames, always

How do you record something before you've been told to? You record all the time, and throw almost all of it away.

While the camera is open, Punching keeps the last seven small frames, about seven tenths of a second. A new one comes in, and the oldest one goes. Most of them are never seen by anyone. When you take a shot, the app stops throwing things away. Those seven stay, and twelve more are added behind them.

![Seven slots that keep rolling while the dog jumps, then freeze at the press while twelve more fill up]({img}/ring.gif "The app's rule with a made-up jump. The finger comes down 0.4 seconds after the dog takes off.")

I like how little there is to it. There's no guessing about when something interesting is about to happen. The app doesn't know that a dog jumped. It only remembers the last moment a bit longer than you'd expect, and you're the one who tells it that the moment mattered.

Here's the same jump under both rules, the one from that night and the one from the evening.

![The same jump under two rules: twelve frames with the dog on the ground, and nineteen frames with four in the air]({img}/two.png "Frames that each rule would keep. The ones with a green edge have the dog in the air.")

With the first rule, all twelve frames show a dog on the grass. With the second, the jump is in there from start to finish, and you pressed the button at exactly the same time.

## Cutting out something that won't hold still

A stamp has a fixed edge, so whatever moves inside it is fine. The app could also cut things out along their own outline, with no background. That was meant to be the fun one, and it was the one that broke.

At first each frame was cut separately. The pieces came out in different sizes, and now and then a frame was missing. So on June 13 I changed it to find the outline once, in the middle frame, and use that shape on all of them. Now everything was the same size, and nothing got lost.

You can probably see what happens when the dog moves.

![Top row: one mask used on three frames, showing background where the dog used to be. Bottom row: a mask for each frame]({img}/masks.png "A drawing of both ways of cutting. The stripes stand for background that should have been removed.")

The hole stays where the dog was. Half of the dog is missing, and the rest is a dog-shaped piece of the garden. By the next morning it was back to a new outline for every frame, but this time each piece was kept on a sheet the size of the full picture. The sizes match, nothing jitters, and the shape goes where the dog goes.

Then there was sending it. The stickers moved nicely in the drawer in Messages, and froze the moment you sent one. It turned out that Messages plays one kind of animated image in the drawer but needs an ordinary GIF in the conversation. So the app sends GIFs. If the file gets too heavy for Messages, it drops some frames before it makes the sticker smaller, because a tiny sticker isn't much of a gift.

## Taking the machine apart

For the rest of the summer it was still a stamp app that could also do moving stickers. In October I sat down and wrote out what it was for. The note says it's a camera for moving stickers. Everything in it has to belong to one of three jobs, which are tearing a sticker off, keeping it, and using it.

The machine didn't last long after that. On November 20 I took it off the screen. Its little window made you aim, and you had to decide what the sticker would be before you'd taken the picture. Now the camera fills the whole screen. You shoot wide, and afterwards the things it recognised light up. You tap the ones you want, or draw around something with your finger, and you can take several stickers from one shot.

A few hours later the rest went. New stickers no longer get the toothed edge. The second of punching noise and the ratchet are gone too. Of all the effects I'd put on that button, what's left is one light tap under your thumb.

What stayed is the part nobody sees. The camera still rolls through its seven frames from the moment you open it.

## You can decide later

That same week I gave the frames two more things to do.

A hand is never quite still, so a cut-out dog used to tremble along with the person holding the phone. Now the app lines up every frame with the middle one before it cuts. If the whole scene has slid a little, it slides it back, and what's left moving is the dog. If the scene has slid a lot, it takes that as you moving the camera on purpose and leaves it alone.

And the sticker starts out still. I'd made moving ones the default in October, and in November I turned that around. After a shot you see plain stickers, with a button that sets them moving if you want. The frames are saved either way. So you can send a still one today, open it next month, flip the switch, and the dog jumps.

![The sticker in a chat and the collection it came from]({img}/use.png "Where they end up. The chat is a drawn example, and the stickers are cut from sample photos.")

I find that a nicer thing to have made than the click. The photo is of the moment you pressed. Behind it, whether you asked or not, is the bit that made you press.

Making, keeping and sending stickers is [free in Punching]({app}). By the time you've found something worth shooting, it's already recording.
