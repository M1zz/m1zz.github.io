---
title: Three days should look longer than one
description: I made a timeline where the space between two moments is the time that passed. Then I measured my own store screenshots.
date: 2027-05-02
app: Yeoul
page: Gyeol
store: 6808471728
tag: yeoul
image: https://m1zz.github.io/Gyeol/img/en/og.jpg
---
In a list, everything is the same distance from everything else. Coming home from the hospital with a baby sits right under the birth, and the first birthday sits right under the first solid food. One of those gaps was three days. The other was six months.

I make [Yeoul]({app}), a timeline that draws the gaps. You write down a moment, with a photo if you like, and the moments hang on a vertical line. The space between two of them depends on how much time went by. Three days and five days are drawn three to five.

That last sentence has been in the app's description since the first commit. I have a test that checks it. While writing this article I measured it on the real screens, and it's true less often than I'd thought.

![Three moments three and five days apart, squeezed as the timeline gets longer]({img}/shrink.gif "The app's own spacing rule. Nothing changes about the first three moments. Only a later one is added. A point is the iPhone's unit of length.")

## One scale for everything

The first version is from the morning of September 4. Its main rule is a single number for each timeline: how many points of screen a day is worth.

Using one number for the whole line is what makes it honest. A week has the same length at the top as at the bottom, so you can compare any two gaps just by looking. The app picks the number so that the entire timeline comes out around 2,400 points tall, about three screens of an iPhone, and a day never gets more than 40.

Then there are two limits. A gap can't be smaller than 26 points, because the cards would touch and there'd be no room for the label. And it can't be bigger than 560, because nobody wants to scroll through four years of nothing.

A gap that hits the upper limit is cut, and the app says so. The line turns into dots, and next to it you can read how long it really was, such as 2 yr 4 mo.

I tested the whole thing with three days and five days. On the simulator's screen they came out at 285 and 475 pixels, which is three to five exactly. I put both numbers in the note for that first commit.

## The wrong test

Look at what I'd tested. Three days and five days make a timeline of eight days.

In October I wrote proper tests, so that the app would be checked before every release. One of them has a comment saying that this is the app's promise. It builds a timeline that's eight days long and confirms three to five. It passes every time, and it would pass on any day of the year, because it never meets anybody's life.

Real timelines are long. If yours covers a year, a day gets about six and a half points, and three days would need twenty. The minimum is 26, so three days gets 26. So does one day. So does a single afternoon.

You can turn that into a rule. Any gap shorter than about one percent of the whole timeline is drawn at the minimum. Once your timeline is 277 days long, three days and one day are the same picture. Any gap longer than about 23 percent is cut. Between those two, the promise holds.

![For timelines from eight days to ten years, which gaps are to scale]({img}/limits.png "Calculated from the app's rule. Each bar shows every possible gap in a timeline of that length. The scale along the top grows by multiples, so the orange part is smaller than it looks in days.")

## It was in the screenshots

I have sample timelines for the App Store pictures. One of them is three years of trips, and it includes a short visit to Iceland: arrive, two days, a waterfall, three days, another waterfall.

Yeoul can also gather every moment with the same tag and draw a new timeline out of them. So there's a second screenshot that shows only the Iceland part, the same three cards.

![The same three moments in a three-year timeline and on their own]({img}/store.png "Two of my own App Store screenshots, with the gap between the cards in points. Left: two days and three days are equal. Right: two to three.")

I made both pictures to show off an app whose selling point is that the gaps differ. In the one on the left, they don't.

The right-hand one shows that the idea does work. When the timeline is only five days long, two days and three days come out at 80 and 120. I'd built the tag view to collect moments from different places. It turns out to be a magnifying glass as well, because when you take fewer moments, the days get their size back.

## It only admits one of the two

Here's the part that bothers me more than the limits. The two ends aren't treated alike.

![Six gaps of a three-year timeline, to scale and as drawn]({img}/six.png "The six gaps in the sample trips. Grey on top is what the scale asks for, and underneath is what the app draws.")

When a gap is cut short, you get dots. When a gap is stretched, you get nothing. The line is solid, just like the lines that are to scale. My October test even makes sure of it: it checks that a short gap held at the minimum is not marked.

Cutting takes something away, and it's easy to see why that needs a mark. Giving a short gap some extra room looks harmless. But a solid line says "this is to scale", and in this timeline it says so next to a gap that's been made four times as tall.

The long end has a smaller version of the same trouble. In the sample trips, 282 days and 656 days are both dotted and both exactly 560 points. One is more than twice the other. Only the writing beside the line tells them apart.

That writing carries a lot of weight, then. It's there at every gap, and it has a flaw of its own. The app remembers the time of day along with the date, even though it only shows you the date. Write down a moment at nine in the evening and another at eight the next morning, and only eleven hours have passed, so the label reads "Same day". It's a small one to fix. It's also in the one place I was relying on to be right when the drawing isn't.

## The cards have a height too

One more measurement. The gaps on the right of that picture are 80 and 120, as they should be. But is that what you see?

There's a dot beside each card, and a line running through the dots. The eye goes from dot to dot. That distance includes the card in between, and cards aren't all the same size. The one with the big photo is 193 points tall, the next one 157.

![The same screenshot, measured from dot to dot]({img}/dots.png "The tag timeline from before. Between the cards it's two to three. Between the dots it's nearly one to one.")

Two days is 274 and three days is 284. The space is in proportion and the picture isn't.

My website makes a tidier version of the same mistake. It has a little demo that uses the app's numbers, drawn smaller, with a fixed height for each entry. A note in its code says that the first two gaps appear as three to five. From dot to dot, they're three to four.

## A name with one letter

The app had a different name for its first morning. It was called Gyeol, a Korean word for grain, like the grain of wood. The first icon had that one character on a ground of faint ruled lines.

In Korean it's written with a single character, and the App Store wants a name of at least two. So a little over an hour after the icon was finished, it was replaced. Yeoul is a stretch of a stream where the water runs shallow and fast.

![The three icons]({img}/names.png "The first icon says Gyeol, the second Yeoul. The third draws what the word means: water bending around stones.")

The old name is still there if you look. My web page for the app has Gyeol in its address, because changing it would break the link in the store.

Another word took longer. Until November 10, the Korean version called each entry a sageon. It means an event, and it's also what you'd call a police case. Somebody using the app pointed out that it sounded like accidents and incidents, and now it's a moment.

## What I'd promise today

In November I added a setting that makes every gap the same height. The time between is still written next to it, but the drawing doesn't claim anything. Compared with what I've measured here, it's the most honest mode the app has, which is a slightly awkward thing to say about the switch that turns the main idea off.

The main idea still holds for a trip, a few weeks, the first months of something. For a timeline of years, it holds for the gaps in the middle, and the smallest ones need a mark of their own that says they've been given more room than they earned. I haven't made that yet.

![Yeoul today: a timeline, one moment opened, and the editor]({img}/app.png "Today's app with the sample trips. In the first picture, the gap of 5 months and 21 days is one of the true ones.")

You can draw two timelines for free in [Yeoul]({app}), with as many moments and photos as you want. Short ones show it best. If you have a long one, tag the week you care about and look at it by itself.
