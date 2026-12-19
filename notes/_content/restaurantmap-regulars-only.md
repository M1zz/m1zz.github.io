---
title: The restaurants that weren't there
description: For almost a year, my restaurant app's Picks tab recommended places that didn't exist, with scores drawn at random. This is what replaced it.
date: 2027-04-09
app: Insaeng Matjip
page: RestaurantMap
store: 6755934548
tag: insaengmatjip
image: https://m1zz.github.io/RestaurantMap/img/en/og.jpg
---
Say you've saved two sushi places and given them both five stars. Until November 20, my app had a tab called Picks that would suggest somewhere new for you. Sushi Omakase, in Mapo-gu, Seoul. Predicted rating 4.6. A 90% match. Recommended by 23 users with similar taste.

There was no Sushi Omakase in Mapo-gu. There were no 23 users. Tap refresh and the same name came back with a different district, a different match and a different crowd of people who agreed with you.

I make [Insaeng Matjip]({app}), a map and diary for the restaurants in your life. You save places, log your visits, and over time the app builds up a picture of where you actually eat. This is about the tab that pretended to know more than that, and what I put in its place.

## What the Picks tab was made of

The tab was in the app from the first release, in December 2025. It waited until you had rated five visits and given at least one place four stars or more. Then it took your three favourite kinds of food and produced up to ten suggestions.

I deleted that code, so I copied it into a short script and ran it three times on the same saved list.

![The old Picks tab's numbers on three refreshes of the same list]({img}/picks.gif "Re-created from the removed code. The layout is mine, the rules are the app's. Each refresh draws new numbers.")

Every number on that screen came from somewhere, and none of the places were real.

![Each item on the Picks screen and where its value came from]({img}/provenance.png "Read off the removed code.")

The names came from a fixed list of five per kind of food, so everyone who liked sushi got the same five. The address was one of five Seoul districts, picked at random. The predicted rating was your own average for that kind of food, nudged up or down by a random amount up to half a star. If your average was five, it could promise you 5.4 out of 5. The match percentage blended three random numbers. "Similar users" was a random number from 8 to 25, and the review count was another, from 15 to 150.

Before showing any of it, the tab waited for three tenths of a second. The comment above that line says the delay is there to feel like real analysis.

There was even a button to add a suggestion to your own list. Reading the code now, it would have opened a blank sheet, because the suggestion was cleared a moment before the form that needed it. That may have been the kindest thing the tab did.

## Found on the way to something else

I didn't go looking for this. On November 12 I removed Firebase, a set of Google services the app had been starting up on every launch and never using. Eighteen packages went, along with two more recommendation screens that weren't connected to anything. The Picks tab didn't use Firebase. It didn't use anything.

On November 20, just after midnight, I took the whole tab out. That commit deletes over a thousand lines from one file.

Taking it out was easy. The harder question was what the space should be for. The design note I wrote that same night starts with one idea. Count the places a person goes back to, not the places they say they like.

## Counting days instead of asking

Until then, people on the paid plan could pick their own top six restaurants and number them. Nothing stopped two places from both being number one. Ten minutes before the Picks tab went, that was gone too. The app now works it out from the days you've been.

- **Went Back**: two different days.
- **Regular**: four different days.
- **Lifetime Favorite**: a regular you've kept going to for more than six months, and visited in the last 90 days.
- **Former Regular**: a regular you haven't been to in over a year.

Each day counts once. If you log lunch and dinner at the same place, or log the same visit twice, that's still one day.

![Seven made-up visit histories and the level the app gives each]({img}/levels.png "Each dot is a logged visit. Grey dots are extra logs on a day that already counted.")

I wrote down where the numbers came from, because there's no industry standard for "regular". Two is where coming back becomes a choice, since fewer than half of first-time guests at a sit-down restaurant ever return. Four comes from a loyalty study that found return visits firm up after the fourth. My note also says the study was a company's own data and that I never saw the sample. Counting a day only once is borrowed from a check-in app that did the same.

The top six still exists. It's called My Michelin now, and the app fills it. Higher level first, then more days, then a better average, then the most recent visit. Two places can't share a seat.

![A restaurant page showing Lifetime Favorite and My Michelin No. 1]({img}/app.png "From the app's sample data. Nobody typed in that crown.")

## Reviews only regulars can write

In the tab's old spot I put Regulars' Reviews. You can only post about a place once you're a regular there, four different days. A review shows the place, how many times you've been, for how many months, your average stars, one line, and a nickname. It doesn't show your dates, photos or notes.

Because strangers would be reading each other, it came with the things a public board needs, most of them on the first night and the rest the next day. You can report a review or block whoever wrote it. Something reported by three different people disappears for everyone. There's also a switch I can flip from outside the app to turn the whole board off without sending an update.

On paper it was the opposite of the Picks tab. Every review would come from someone who had really been there, at least four times.

## An empty room

The next day I looked at the tab as someone using the app on their own.

If the board wasn't open yet, the whole screen said reviews were being prepared. If it was open and nobody had posted, the whole screen said there were no reviews yet, and that a place needed four visits first. Either way it was a tab with nothing in it. I'd swapped invented content for honest emptiness, and for someone eating alone, the second wasn't much more use than the first.

At 1:47 that afternoon the tab got a top half that belongs to you. Your regular spots sit there with a question under each one, "Why do you keep coming back?". Whatever you write stays with you unless you switch on posting. Below that come the places you're close to, two or three visits in, with how many more it takes. Other people's reviews moved into their own section further down, and whatever state they're in, missing or loading or failing, gets said inside that section instead of across the whole screen.

At 3:12 the same afternoon I went one step further. If the public board isn't open, the section for other people's reviews doesn't appear at all, and neither does the switch to post. A "coming soon" box doesn't help anyone who's eating dinner now.

![The Reviews tab on November 20, twice on November 21, and with Private Mode on]({img}/tab.png "Drawn from the code of each day, not screenshots.")

Later that day I rewrote the App Store description in all 24 languages. The old one still promised a hand-picked top six and a radar chart of your taste, which were gone. I also left the public reviews out of it, because they weren't open yet.

## A diary, not a review site

Then a question came in. Could the app be used as a private food diary, instead of a public app like Yelp?

On November 25 I added a setting called Private Mode. Turn it on and the Reviews tab is gone from the bar, and the switch to post disappears from everything you write. The one line you keep for each regular spot stays where it was. The setting's footnote says the rest plainly: your records are kept on the device anyway.

The store description now opens on the same point, in every language. It's a diary that stays on your phone, and reviews go public only when you choose.

## What's there now

Your levels, My Michelin and the reviews are all in the free version. I left them unlocked on purpose. My note says that's where the app's point is, and that a review board only has something to read if lots of people can post.

Whether you see other people's reviews depends on that outside switch, and it can go off without an update if something goes wrong on the board. The part above it doesn't depend on anyone. It's your own regulars, in the order you've earned them, each with a line in your own words.

Nobody will ever predict you a 5.4. [Insaeng Matjip is free]({app}) for your first 30 restaurants. Go back to one of them three more times and see what it says.
