---
title: Ten things to buy, and no button to buy them
description: I sent App Review a build with ten in-app purchases attached. The build had no purchase screen in it. What the next fifteen days changed about the plan itself.
date: 2027-03-01
app: Bookmark Shot
page: BookmarkShot
store: 6792787106
tag: bookmarkshot
image: https://m1zz.github.io/BookmarkShot/img/en/og.jpg
---
On November 10, App Review sent my app back because they couldn't find any of the ten things it was selling. They had looked properly. There was nothing to find. The build in front of them didn't contain a single screen where you could pay for anything.

The app is [Bookmark Shot]({app}). You photograph a page of a book, run your finger along the sentence you liked, and it keeps that sentence with the book's name and the page number. Until November it was free with no ads, and that is what the store page said in every language.

This is about the evening I gave it a price, the build that went out a few hours too early, and the two weeks the mistake bought me. Some of what I changed in those two weeks would have been wrong to ship.

## The plan

The plan was written down in one commit on the night of November 6. Up to 10 books and 100 sentences would stay free. Plus would remove those limits. Pro would add iCloud sync and the home screen widget. Each of Plus and Pro came weekly, monthly, yearly or for life, and there were two more products for people moving up: one to go from Plus for life to Pro for life, and one to swap a subscription for a lifetime purchase. Ten products in all.

The commit also decided who would never see any of this. Anyone who had first downloaded the app before the purchase screen existed would keep everything as if they had Pro. The app checks this by reading which build number you first got from the App Store.

## Seventeen hours and fifty minutes

Here is the order things happened in that day.

![A timeline of November 6, with build 5 early in the morning and the purchase screen late at night]({img}/nov6.gif "Times from the two commits. The build that went to review is the orange one.")

At 4:47 in the morning, build 5 of version 1.0.4 went up. It had the release notes for 1.0.4 and none of the plan. At 10:37 that night, the purchase screen went into the code. No build was made from it that day.

The ten products went into the submission together with build 5. So App Review got a list of ten things to look for and an app that couldn't show them any of them.

The strangest part is that I had written the answer down myself. The same evening commit has a line saying which build was the last one before the purchase screen. It says 5. Seventeen hours earlier, build 5 had gone to review carrying everything the purchase screen was supposed to sell. The code knew the build was empty. The submission didn't ask it.

## A safety net for the other problem

The next morning, before any of that came back, I added a rule for a risk I could see.

New in-app products need their own approval. If a build goes out and its products aren't live yet, the purchase screen has nothing to show. A person who reached their 11th book would be told to upgrade and given no way to do it. So I made the app hold back. If a phone has never once managed to load the paid products, it doesn't enforce any limit at all: no book limit, no sentence limit, no locked sync, no locked widget. Once a phone has loaded them even once, it remembers. After that, a moment offline doesn't lift the limits.

I've copied those rules out of the app into a small script and run four kinds of phone through them.

![A table of four phones and whether each can add an 11th book, use iCloud sync, and show the widget]({img}/rules.png "The app's own rules, copied into a script. Red means the phone is asked to pay first.")

The second row is the one I added that morning. It's still in the app. It was built for products that arrive late, and what actually happened was the reverse: the products were there and the button wasn't. No rule inside a build can notice that it's the wrong build.

The same morning I fixed the store page. Twenty-four languages had been saying the app was free with no ads. They now said what was free and what wasn't, ready for whenever the price went live.

## Eleven days as 1.0.5

The rejection came on the 10th. I didn't go back to 1.0.4 straight away. Three days later the next batch of work, the iPad version, went in under a new number, 1.0.5, with its own release notes in 24 languages. More features followed in the same place.

That meant two versions were waiting. One had been turned down and the other hadn't been sent. Anyone downloading the app was still getting 1.0.3, with no price, no iPad layout and none of the new features.

![The fifteen days from November 6 to November 21, event by event]({img}/timeline.png "From the commits and the App Review notes file. The pink dot is the rejection.")

On November 21, at a quarter past one in the morning, I wrote down what had gone wrong. I put it in a file I keep for App Review: the build was from before the purchase screen, the products were attached anyway, and here is how not to do it again. Seven hours later I took everything built as 1.0.5 and renumbered it as 1.0.4, build 6, and merged two sets of release notes into one. The build that actually went to review that afternoon was build 7.

## The widget that never shipped locked

Between those two builds, at 8:31 that morning, I took the lock off the widget.

![Three cards: the widget free on November 6, locked behind Pro in the code until November 21, then free again]({img}/widget.png "The quote in the first and last card is a stand-in, not a real widget. The middle message is the one the locked widget used to show.")

For fifteen days the code said the widget was a Pro feature. If you weren't on Pro, the place where your sentence would appear said "Unlock with Pro", and tapping it opened the purchase screen. None of the builds I sent to App Review had it. Build 5 was older than the lock, and build 7 was made after I'd taken it out.

The reason is written as a comment at the top of the file that decides who gets what: the widget is how people run into their sentences again, so it stays open for everyone. That's the whole point of the app. You don't underline a sentence to look at it once. If the only way back to your sentences is to remember to open the app, most of them never come back. The widget is the part that brings them to you.

Pro kept iCloud sync. The widget went back to everyone, along with the rest of the 1.0.5 work: picking several pages at once from your photos, three sentences a day to read again, tags, and a card for the sentences of the year.

If the first build had been the right build, the lock would have gone out with the first price. The early downloaders would have been fine, because they were treated as Pro. Anyone who arrived the following week would have met "Unlock with Pro" on the very thing that brings them back.

## Directions for someone who can't ask

The note to App Review now comes with directions. It tells them where all ten products are, in order.

![Six numbered steps from the gear button to each of the ten products]({img}/steps.png "Taken from the note sent with build 7. Steps 5 and 6 only appear after buying something, so the note says so.")

Writing it showed me how hidden two of the products were. The upgrade from Plus to Pro only appears after you've bought Plus for life. The swap from a subscription to a lifetime purchase only appears while a subscription is running. A reviewer starting from a fresh phone would never see either one by tapping around. They have to be told.

The file also has a short checklist for the next time products go into a submission. The build must be newer than build 5. Every product must be ready and attached. The paid apps agreement must be active. Then paste the note. It's four lines, and it would have caught November 6 at the first one.

## Where it is now

Today the plan is a little smaller than the one I wrote on November 6. You can keep 10 books and 100 sentences without paying. Plus removes the limits. Pro adds iCloud sync. The widget is free for everyone. Anyone who first downloaded before build 6 still has everything they had.

The rule for phones that can't load the products is still there too. It stays because the next time something goes up in the wrong order, it will most likely be the products and not the buttons, and nobody should be asked to pay for something they can't buy.

[Bookmark Shot is on the App Store]({app}). Add it to your home screen once you've saved a few sentences, and they'll start finding you.
