---
title: Four looks became one switch
description: My sticker camera let you pick one of four looks before each shot. For three days in June, the look you picked and the look you got kept coming apart.
date: 2027-04-19
app: Punching
page: StampCamera
store: 6779659029
tag: stampcamera
image: https://m1zz.github.io/StampCamera/img/en/og.jpg
---
You tap the button that says moving sticker. You point the camera at the cat, press, and what lands in your book is a stamp with a toothed edge, and it doesn't move.

That happened in my app in June, in more than one way. On June 14 I wrote a test file to stop it, and the first lines of that file say what it's guarding: the look you choose is the look you get. A sticker must never come out as a stamp. A moving one must never come out frozen.

I make [Punching]({app}), a camera that cuts stickers out of what it sees. This is the story of how it once offered four kinds of sticker, why the four kept turning into each other, and how it ended up with one switch instead.

## Four looks

The app started as a stamp punch. Everything you shot came out as a small stamp with perforated edges. On June 12 I added the ability to cut the subject out of its background, and to keep a short moving clip along with the still picture. That gave four combinations, and I called them looks: a stamp, a moving stamp, a sticker, and a moving sticker.

A button in the top left of the camera let you pick which one you were about to shoot. The default was the moving stamp.

I was careful about one thing. Whatever look you chose, the app also kept the raw material: the uncropped photo and the full set of moving frames. So you could change your mind afterwards. A still stamp could become a moving sticker a week later, and nothing would be lost.

That was the plan. The next three days went to the places where it didn't hold.

## Three days of mix-ups

Here is every case in my notes where a look came out as a different look, and when I fixed it.

![The four looks in a two by two grid, with what went wrong in each]({img}/looks.png "Six mix-ups across four looks. Every date is the day of the fix.")

Some of them were quiet. Before the four looks existed, there was a scissors mode for cutting things out. Switching it on turned motion off without saying so, while the motion icon stayed lit in yellow. Then, with the four looks in, there was a separate switch in a settings menu called "live stamps". If that was off, a moving stamp came out still, whatever you had picked.

One was destructive. Stamps made before the saved frames existed kept their motion in one place only, the clip itself. If you switched one of those to still, the app did what switching to still does, which is delete the clip. Now there was nothing to make the motion from, and switching back did nothing.

![An old stamp switched to still and back, before and after the fix]({img}/rescue.gif "The fix was one step at the very start: copy the clip into saved frames before anything can delete it.")

The fix is the first line of the code that changes a look, and the comment above it says "rescue first". Before anything else happens, if a stamp has a clip and no saved frames, the clip is copied into saved frames. After that, deleting the clip is harmless. My notes from that day end with one more sentence, though. A stamp whose clip had already been deleted couldn't be helped, because the material was gone.

Then there were the plain mix-ups. A moving sticker came out frozen, because cutting out the subject frame by frame produced pieces of different sizes, and sometimes lost frames. A sticker came out as a stamp. And on June 14, a single shot started putting two stamps in the book. The moving clip was saved as a file next to the still one, and its name also ended in ".png". The code that loaded your stamps read it as a second, still stamp.

## Why it kept happening

Looking back at those three days, the bugs have one thing in common. The four looks were really two questions. Does it have a toothed edge, or is it cut out? Does it move, or not? And the app asked those questions in too many places.

The camera button asked them. The scissors mode asked one of them. The settings switch asked the other. The code that made the picture right after you pressed answered them one way, and the code that changed a look later answered them another way. Importing a photo from your library was a third way.

Each place was a chance for the two answers to disagree, so on June 14 I moved every one of them onto one path. There's one function that makes the still for a look and one that makes the moving frames, and everything goes through them. The tests sit right on top of those two functions.

## Fences

The tests were one fence. I put up two more that same day, and both of them asked you to do the work.

The first was an alert. Right after you shot, the app checked whether it had made what you asked for. If you'd asked for a sticker and it couldn't find anything to cut out, or you'd asked for motion and two seconds later there was no clip that actually played, it stopped you. It said what had gone wrong and offered two buttons: Retake, or Keep It.

The second was a menu item called Sticker Checkup. It went through your whole book and listed every sticker that was set to move but didn't. For each one you could restore the motion, or make it still. The screen promised in its own text that nothing would be deleted.

![A timeline of what I added to keep the looks honest]({img}/guards.png "Orange things asked you to fix something. Green things the app does by itself.")

Both did their job, and both put my bug on your screen. An alert after every failed cut-out means the person holding the phone has to decide what to do about my code. A checkup menu means they have to know it exists, and that their stickers might need checking.

## Taking it apart

The first change came on September 1, and it was about the camera, not the looks. The book chip at the top of the screen was running into the buttons next to it. To make room, I moved the look button off the camera and into settings. The commit admits the cost. It's harder to change the look right before a shot. But because the saved frames were always kept, a shot taken with the wrong look was never ruined, just one tap from fixed.

On October 21 I wrote down what the app is for, and the four looks were on the list of things to change. They were split back into the two questions they'd always been. On a sticker's page there were now two rows, one for shape and one for motion. The default became a cut-out sticker that moves.

![The sticker page on October 21, with a shape row and a motion row]({img}/two-rows.png "The two questions, asked separately. In this one the motion half is greyed out.")

The fences changed the same day. Sticker Checkup left the menu and started running by itself each time the app opens. If a sticker should move and the material exists, it's rebuilt. If the material doesn't exist, the sticker becomes a still one of the same shape. It never deletes anything, so there was nothing to ask. And when there was nothing to cut out, the app no longer stopped you with an alert. It made a stamp instead and said so in one line at the bottom of the screen.

## One switch

In November the shape question went away completely. On the evening of November 20 I took the punch frame off the camera, and the retake alert went with it. A few hours later, after midnight, every new sticker became a cut-out, and the setting for a default shape was deleted.

That left one question. On November 21 the two rows became a single switch.

![The motion switch, on and unavailable]({img}/switch.png "A drawing of today's switch. The words are the app's own.")

It says Moving sticker. You can flip it whenever you like, today or next month, because the frames are kept either way. If a sticker was shot without any motion, the switch is greyed out and the line under it tells you why, so it never pretends. Stickers you made as stamps before all this keep their toothed edge, and the switch only changes whether they move.

Since the same week, a new sticker starts out still, and you turn the motion on if you want it. I've written about that part before, so I'll leave it at that.

## What one switch costs

Something did go. The toothed stamp edge was where this app began, and you can no longer choose it for a new sticker. The note from October says it stays as one shape among others, and a month later that turned out not to be true.

What I got in return is a question with two answers, asked in one place. Every bug in that two by two grid lived in the gap between where you chose and where the app made something. With one switch, there isn't much gap left.

The tests from June 14 are still there. They still check that a sticker never comes out as a stamp and that a moving one never comes out frozen. It's just that now there's only one thing for you to choose.

If you'd like to try the switch, making and sending stickers is free in [Punching]({app}).
