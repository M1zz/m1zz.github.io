---
title: Keycaps, a pixel village and a vault, switched off in three days
description: In one August afternoon I gave my keyboard app thick keys, four skins and a village that grew on its cards. The next morning I switched it all off, and found out what I'd really been carrying.
date: 2027-03-26
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
Between 3:17 and 6:02 on the afternoon of August 5, my keyboard app got thick keys that sink when you press them, a click, four skins to choose from, and a little pixel village that grew on your saved snippets. There was also snow that took footprints, a bird and a cat. The next morning at 8:01 it got a vault, a geode and a cartoon miner who would teach you how to use it.

At 10:48 that same morning, I switched all of it off.

I make [ClipKeyboard]({app}). You save the things you're tired of typing, like an address, a greeting or an account number, and each one becomes a key on a keyboard that works inside every other app. This is about three days in August when I tried to make that feel delightful, and what I learned about the app from taking it back.

![A pixel village growing on one card as it gets used]({img}/village.gif "Drawn with the app's own rule from August 5: a sprout for each use, a flower at 4, a tree at 10, a house at 25.")

## A stamp, and a budget

It started on August 4 with a sentence I wrote at the top of a commit. Inserting a snippet is like pressing a stamp. You press once, it leaves a mark, and you're done.

That idea came with a rule, and I still think the rule was the best thing I wrote that week. I called it a motion budget. The main thing people do in this app, pressing a saved snippet, happens 20 to 50 times a day. So anything that happens that often has to be short and quiet. Something that happens now and then can take a little longer. Only something that happens once or twice ever gets to use the whole screen.

![The three tiers of the motion budget]({img}/budget.png "From the code on August 4. These three numbers haven't changed since.")

If you don't keep to that, I wrote, an app that saves you time starts spending it.

The rest of that commit was in the same spirit. The haptic for inserting a snippet went from the buzz-buzz pattern iOS uses for notifications to a single firm tap, because a notification pattern forty times a day was too much. The count of how often you'd used a snippet became a mark that gets darker, not a number, because a number reads like a score and makes the low ones look like failures.

All of that was careful. The next afternoon was not.

## An afternoon of keys

At 3:17 the keys got a skirt, the side of a keycap that you see on a real keyboard. Press one and it sinks down over its own edge. It also got a click. I used the click iOS itself provides, not a sound file of my own, because iOS only plays that click if you've turned on keyboard clicks in your settings. If your phone is on silent in a meeting, my keyboard can't be the thing that makes noise. I was pleased with that.

Ten minutes later, at 3:27, there were four skins: Keycap, Mechanical, Flat and Soft. A skin chose how a key was built, not its colour. Colour already had two layers, a theme and your own key colour, and a third would have fought them.

That commit also has a rule I'd written to protect people. An update must not change the look of someone's keyboard without asking. So the default skin was the one that matched how the keyboard looked so far.

How the keyboard looked so far was the thick keys I'd added ten minutes before.

At 5:01 the commit says keycaps are a matter of taste, and that people who liked the old keys better need a way back. The way back was a fifth skin called Classic, with no edge, no shine and the old shadow. The commit says its values must never be changed, because "exactly the way it was" is the only reason it exists. At 5:52 Classic became the default. Keycaps were for people who chose them.

![The five key skins and their values]({img}/skins.png)

## Things that live on the cards

In between, at 4:44, I'd added something for the list inside the app. I called it the living layer.

You could choose a village, snow, a bird or a cat. I sorted them into things that stay and things that pass through. The village and the footprints were worked out from how much you'd used each snippet, so they didn't move, cost no battery and would still be there in a screenshot. The bird and the cat needed timers, so they stopped in Low Power Mode or when Reduce Motion was on.

I'd already talked myself out of a few things. The snow didn't fall, because falling snow only uses battery and leaves nothing behind. The cat didn't wander around all the time. In a tool you open dozens of times a day, something that's always moving turns from cute into noise by the third day, so the cat and the bird dropped by every minute or two and left. The village had no images at all. Each building was an 8 by 8 grid of letters in the code, and where it stood came from the use count, not from chance. If it moved every time you scrolled, it would look like decoration instead of something you'd built.

At 6:02 I fixed three reasons why choosing the village seemed to do nothing. Most cards had never been used, and a card with zero uses drew nothing at all, so switching on the skin looked like switching on nothing. That got an empty plot of soil. The snow and footprints were drawn on top of the titles and covered them. And changing the setting didn't redraw the list. I also added tests that render the layer to an image and count the coloured pixels. The rule that planned the village was right. The drawing had quietly failed, and no test had looked at the drawing.

## A vault, a geode and a miner

The next morning at 8:01 came the biggest commit of the three days. A vault skin that filled with pixel coins as the app counted time you'd saved. A geode that cracked a little more every time you used a snippet and gave up a gem every third time. And a new first-run guide, led by an animated miner, that had you do things instead of read about them.

The miner was a video with a see-through background, so he could stand on any screen. New installs got the vault as their default skin.

## 10:48

Less than three hours later I wrote a different kind of commit. It starts like this: the value of this app isn't the list. It's the moment you pull something out with the keyboard, in some other app.

When you opened the app, you saw a list of cards. Someone who had installed the keyboard and never used it could look at that list and still not know what they had. So the first screen became that moment instead. A chat bubble, a text field and the real keyboard, the same code that runs inside other apps, with your snippets on it.

I switched off every skin from the day before, on the keys and on the cards, with one value each. I made sure two things happened together. The skins disappeared from settings, and anyone who had chosen one went back to the default look. If you can't choose something but your screen still looks different from everyone else's, that's worse than either. New installs stopped getting the vault.

Then I took out the pictures. The commit says about 5.2 MB. When I added up the files it deleted, more than half of that had nothing to do with skins at all.

![What the 5.2 MB was made of]({img}/weight.png "Sizes of the files deleted in that commit, added up by group.")

Three megabytes were tutorial pictures that nothing in the code referred to any more. Another 400 kilobytes were old onboarding pictures, also unused. The miner and the geode were about 1.7 MB between them. I'd gone looking for the weight of one day's ideas and found the leftovers of earlier ones that had been riding along in the app.

## Kept, switched off

At 3:07 that afternoon, tidying up, I wrote down what I was keeping on purpose. The skin code wasn't dead, it was switched off. Bringing it back would mean changing one value to true.

That stopped being true later. On August 30, after more reports of strange drawing in the list, I turned every card into one flat surface. The thickness, the shadow and the living layer's drawing all came off the cards in that commit. On September 1 a clean-up deleted nine types nothing used any more, and some of them were parts of the vault.

![The commits of August 4 to 6]({img}/days.png)

The skin files are still in the project. The keyboard still has the code to draw a thick key, and every place it asks which skin to use goes through one function that, for now, always answers Classic. The geode file has a note at the top saying its pictures are gone and need putting back before anyone switches it on. So one value would bring back the key skins. It wouldn't bring back the village.

Two weeks later I gave the whole app a crocodile, and took that out again too. That's another story.

## What stayed

Look at what's left from those three days and it's the small things. The motion budget is still in the code with the same three numbers, 0.18, 0.42 and 0.90 seconds. The single firm tap is still the feeling of inserting a snippet.

And the click from 3:17 on August 5 is still there. Every key press plays it, but only if you've turned keyboard clicks on in iOS. Of everything I made that afternoon, the one that's left is the one that asks your phone's permission first.

The keys are flat and quiet in [ClipKeyboard]({app}) now. If you want the click, it's in the iPhone's own sound settings, under keyboard feedback, not in mine.
