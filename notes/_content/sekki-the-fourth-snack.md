---
title: I took the slots off the screen. They stayed in the app.
description: A photo food diary stopped showing breakfast, lunch and dinner boxes in July. Underneath, every photo still had to pick a box, and for five months that kept losing pictures.
date: 2027-03-13
app: Sekki
page: RoutineCamera
store: 6755164924
tag: sekki
image: https://m1zz.github.io/RoutineCamera/img/en/og.jpg
---
You have a biscuit at three, some fruit at half past, and a coffee with something sweet a bit later. You take a photo each time, because that's the whole point of a food diary made of photos. That evening, one of the pictures isn't there. There's no error. The diary just has one less snack than you ate, and it looks complete.

I make [Sekki]({app}). The name is Korean for the three meals of a day. You photograph what you eat, and the day builds itself out of the pictures. This is about a decision I made in July, the part of it I didn't follow through, and how long it took me to notice that one choice was behind five different bugs.

## Taking the boxes away

Until July, Sekki opened on a grid. Every day was a row of boxes: breakfast, lunch, dinner, and three for snacks. You tapped a box and took a photo for it.

On July 26 I replaced that with a feed. The design note I wrote that week says the grid itself was the problem. It drew the empty boxes in advance, so a box you hadn't filled read as a failure, however softly I coloured it. The new home screen showed only what you had actually logged, in time order. There was one button at the bottom. You pressed it, took a photo, and the app worked out which meal it was from the clock.

What I didn't change was how the diary was stored. Each day was still six named slots: breakfast, lunch, dinner, snack1, snack2, snack3. The feed was a new way of looking at the same six boxes. The button still had to put every photo into one of them, and the rule for picking one was a few lines long:

- 5 to 10 in the morning is breakfast
- 11 to 3 is lunch
- 4 to 9 in the evening is dinner
- anything else is snack1

And if that slot already had a photo, the new one replaced it.

I'd taken the boxes off the screen and kept them as the answer to "where does this go?" Most of what follows is that question coming back.

![Dates of each fix from July to December]({img}/timeline.png "Every one of these is the same question: which slot does a new photo go in?")

## The workout that was always breakfast

Sekki has a second album for workouts. It used the same six slots, and for a while it put every workout in breakfast, whatever the time.

So an evening run went into the breakfast box, and you could only log one workout a day. I fixed that on August 31 by using the clock rule for workouts too.

Two weeks later I hit the next layer. A second workout in the same part of the day landed in the same slot and replaced the first one. On September 16 the workout button learned to look for the next empty slot. The commit says "to avoid overwriting the earlier record".

That was the moment to ask whether the meals had the same problem. I didn't. The fix went into the workout button only.

## The snack that replaced lunch

It took another month. On October 17 I wrote down what was happening in the meal feed: if you photographed lunch and then had a snack in the afternoon, the snack's photo replaced lunch.

You can see why from the rule. Lunch ran until 3:59. A snack at 2:30 was lunch as far as the app knew, lunch already had a photo, and the new photo took its place. A snack at 5 was dinner. Anything after 10 at night was snack1, and so was every other late snack after it.

The fix did the reasonable thing. If the meal for this hour is already logged, go to a snack slot instead. Pick the one that matches the time of day, and if that's full, try the other two.

And if all three snack slots were full? The comment I left in the code is honest about it. The new photo replaces the snack slot for that time of day. Three snacks felt like a lot.

Two days later I went through every screen, notification, Siri phrase and VoiceOver label and changed "Snack 1", "Snack 2" and "Snack 3" to plain "Snack". Users shouldn't have to see numbered boxes they never chose. The storage keys stayed as they were. So I hid the slots a second time, and they still decided where every photo went.

## Three, then nine, then twenty

On November 26 a review came in: if you eat snacks several times a day, a new snack changes the old one. With three snack slots, the fourth snack of the day replaced whichever snack shared its time of day.

![Under the October rule, a fourth snack lands on the 14:00 snack]({img}/fourth.gif "The October rule for choosing a slot, replayed on six slots. The photos are the app's sample pictures.")

I raised the number of snack slots to nine.

On December 14 I raised it to twenty, because the tenth snack replaced one too. This time I also changed what happens when there's nowhere left. If the slot that would be overwritten already has its photos, the new picture is added to that record as one more photo, and nothing is replaced.

I wanted to see the whole history in one place, so for this post I copied each version of the slot rule into a small script and ran the same day through all four: breakfast at 8, lunch at 12:30, dinner at 7, and a different number of snacks.

![How many photos are still in the diary at the end of the day under each rule]({img}/kept.png "Each column is the slot rule from that date. Green means every photo survived.")

The left column is the July feed. It loses photos with three snacks, because the clock sends afternoon snacks into lunch. Every later fix moves the orange further down. Only the last column is green all the way, and only because it stopped replacing things at all.

## The snack that came first

The same rule had one more way to be wrong, and it wasn't about counting.

On November 30 someone wrote that their first meal of the day is at 4 PM, and that not everybody eats on a nine to six day. Under the fixed hours, 4 PM is dinner. So that person's first meal went into dinner every day, whatever they ate next had to find some other box, and the diary described a day they didn't have.

![The fixed hours compared with hours set by the user]({img}/hours.png "Grey is snack time. The second row is one example of hours someone might set.")

Now you can set your own meal times in Settings. Each meal starts two hours before the time you give it, or halfway from the previous meal if they're close. The last meal runs for four hours after its time. Everything outside those windows is snack time. The day wraps around, so a dinner after midnight still counts as the same day's dinner. If you've never changed the times, you keep the old fixed hours.

That's the version of the clock rule the app uses now. It decides which meal a photo belongs to, what time the app suggests you ate it, and which snack slot a snack goes to.

## Why the slots are still there

The obvious question is why I didn't delete the slots in July and store each photo as its own entry, with nothing to fill.

The code gives one concrete reason. The slot is the diary's address for a photo. Your diary syncs between your own devices through iCloud, and each synced record is named for the album, the day and the slot, ending in something like snack4. The slot is the part that stays put when you edit an entry, so it's what the two phones agree on. When I added snack4 to snack9, and later snack10 to snack20, I only added names at the end. Older names didn't change, so nothing already saved had to move, and a phone running an older version of the app simply skips slots it doesn't recognise.

That's a real cost of removing them, and it explains why each fix was "add more" rather than "start again". It doesn't explain why it took five months to see that all of these were the same bug. I think the redesign is the answer to that. Once the screen stopped showing slots, I stopped thinking about them, and each bug arrived looking like something else: a workout problem, a lunch problem, a snack problem, one person's unusual day.

## What's left

The rule today has three steps. If the meal for this time is free, the photo goes there. If not, it goes to a free snack slot, starting with the one that fits the time of day. If all twenty are taken, the photo is added to the existing record instead of replacing it.

![Sekki's home feed with a Log Snack button at the bottom]({img}/app.png "The feed today, with sample meals. The button already knows the next photo will be a snack.")

The button tells you where the next photo is going before you take it. With breakfast, lunch and dinner logged, it says Log Snack.

The code's own notes still list one gap. A snack record can hold its original photos plus four more. If you somehow fill twenty snack slots and then add five more photos to the same one, the last one replaces something. I left that alone. It needs more than twenty-five snacks in a day.

Most of these bugs have a test now, with the fix written into its name. The newest one logs three meals, then eats twenty snacks at one in the afternoon, a minute apart, and checks that all twenty photos are still different. It passes. It's also the busiest day anyone will have in [Sekki]({app}), and I'm not sure it's the last.
