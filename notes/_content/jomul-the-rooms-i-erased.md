---
title: The snowman lasted thirteen hours
description: On the first day of my toy app for small children I gave every play a room, a view and someone watching. The next morning I took all of it out and left only what a hand can touch.
date: 2027-02-19
app: Jomul Jomul
page: Jomul
store: 6843884335
tag: jomuljomul
image: https://m1zz.github.io/Jomul/img/en/og.jpg
---
At 9:34 in the evening on December 5, I gave a snowman to a play about roasting sweet potatoes. He stood in a snowy alley with footprints in front of him, next to a cat warming its paws at the fire, under a street lamp whose light fell in a circle on the snow.

At 10:55 the next morning I deleted him, along with the alley, the lamp, the footprints and the cat.

[Jomul Jomul]({app}) is a village of wooden toys for small children. You tap a house and go in, and inside there's something to do with your hands: roast sweet potatoes, make a pizza, take a toy rabbit's temperature. Everything in it is drawn by code, not painted in an image editor, which matters for this story. Adding a snowman means writing the lines that draw a snowman. Removing him means deleting them.

## A day of rooms

The first commit is from December 5, and through that day the plays were given places to happen in.

The commit messages are mostly lists of things. The eight plays in the toy room got a playroom behind them, wood grain and faces. The doctor play got a consulting room, expressions on the patients' faces, and a tray for the instruments. Blowing bubbles and flying a kite got a sky with depth: clouds, hot air balloons, a flock of birds, other children's kites far off. The bear holding the kite string was kept at the top of a hill, even when the kite went very high. On the iPad there's more room, so the empty walls got things on them. Wooden panelling and a toy cupboard in the block room. Stepping stones, a wash tub and a flower bed in the laundry yard. Bowls and plates around the table where you play with dough.

Then the sweet potatoes got the snowy alley, at 9:34 that night.

None of that was a mistake in the sense of a bug. It all worked. It was careful work, and on the iPad in particular it filled a big screen that would otherwise have looked bare.

## The next morning

On December 6 I wrote a section in the project's to-do file called "Feedback from trying it out". Two items in it quote what came back. The trumpet was too hard, so I removed that play. The background music was chaotic, so I rewrote it.

The third item doesn't quote anyone. It just says what I did. From 89 plays, and from the 12 older toys the app had before, I removed the decorated rooms, the scenery, and the friends who stand around watching, and kept only the things you touch with your hands. Behind every play is now a single plain colour, sometimes with a floor.

That was one commit.

![Lines removed per file in that one commit]({img}/lines.png "From the commit itself. The trumpet play was deleted outright. Every other bar is a play that kept working with less around it.")

Some of those numbers are a whole sky. The kite play lost the windy hill, the far mountains, the trees, the windmill house, the flower beds, the clouds near the horizon, the flock of birds and the hot air balloons. The pull-along duck lost a puddle, a little bridge and a flower bed with butterflies.

The sweet potato play is a good one to look at closely, because its code comments name what was there.

![What was removed from one play and what was kept]({img}/scene.gif "Names taken from the code comments and drawing code of the sweet potato play, before and after December 6. Not a picture of the screen.")

What's left is the drum, the box of potatoes, a fan to make the fire hotter, tongs to lift them out, a table to put them on, and two friends, a bear and a fox, who blow on the potatoes and eat them. There used to be a third friend, a cat. The cat was the one warming its paws, watching.

That's the line the commit draws, as far as I can read it. A friend who takes part in the play stays. A friend who only watches goes. In the pizza play today, a cat and a fox stand by the oven, each with a thought bubble showing the topping they want. They're part of the game. They stayed.

![The doctor and pizza plays as they look now]({img}/now.png "Real screens from the app, taken after December 6. A plain colour behind, and only the things you play with.")

## What else got quieter

The music was the one change where the feedback is written down, so I can show it.

Before December 6 each place in the app had a melody made up on the spot from a five-note scale, with a fixed speed and instrument per place. The home village played at 84 beats a minute, a note on most half-beats. After the rewrite, the same place plays at 66, the melody has one or two notes a bar, and every eight bars it rests for two. When you walk into a new place it greets you with four rising notes, and then it gets out of the way.

I put both versions of the code into a small script and played one minute of each in the home village, with nobody touching anything.

![Notes in one minute of the home village's music, before and after]({img}/music.png "Both melodies generated by the app's own rules for the home village. The gap in the lower row is the two bars of rest.")

That's 105 melody notes down to 26. And this is the version with nobody playing. In the new code, if a toy has made a sound in the last three seconds, the melody stops and only a low note carries on underneath.

Two smaller changes came with it. Every toy sound in the app was written in C major. Now each one is shifted into the key of the music where you are, so tapping a drum in a village whose music is in another key doesn't clash with it. And in the 20 plays where the point is to play an instrument, sing or listen to a voice, the background music stops completely.

All of these point the same way as the rooms. The sound the child makes should be the loudest thing on the screen, and what the child is holding should be the clearest thing on the screen.

## What I didn't write down

I don't know from the record what made me take the rooms out, beyond what the to-do file says. It doesn't say who tried the app or what they did with it. It doesn't say whether anyone said "too busy" about the pictures the way they did about the music. It says the backgrounds were removed, how, and what was kept.

I also know what wasn't checked. The note says I looked at 16 of the plays on a phone held upright after the change, and hadn't seen the rest, or any of them sideways, or on an iPad. The iPad was where most of the decorating had gone.

## The rule after

The clearest evidence that this wasn't a one-off is the next day. On December 7 I added five new plays to fill gaps in two of the villages: a colouring book and paper planes in the craft workshop, a wind-up car, a balloon pump and a yo-yo in the toy shop. The commit lists two rules for them. Each one uses a hand movement that isn't already used by another play. And each one is the toy only, with no decorated background.

So the snowman's thirteen hours weren't the end of decorating. They were the end of decorating first. The plays that came after December 6 started from a plain colour, and anything that goes on the screen now has to be something a small hand can do something with.

There's a quiet version of the sweet potato alley in [Jomul Jomul]({app}) today. It's a blue-grey background, a pale floor, a drum with a fire in it, and a bear and a fox who would like a potato.
