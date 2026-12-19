---
title: The map that wouldn't let go
description: People closed my restaurant map and it kept working behind their backs until iOS killed it. The pins it was counting were already on the map.
date: 2026-12-25
app: Insaeng Matjip
page: RestaurantMap
store: 6755934548
tag: insaengmatjip
image: https://m1zz.github.io/RestaurantMap/img/en/og.jpg
---
When you close an app, iOS gives it about five seconds to put its things away. Most apps need a tiny part of that. If one is still busy when the time runs out, the system stops it by force and files a crash report.

It's a strange kind of crash, because you may never see it. You've already left. In November I had a small stack of those reports, and every one of them showed my app doing the same thing in its last five seconds. It was comparing pins on a map.

The app is [Insaeng Matjip]({app}), which is Korean for "the best restaurant of your life". You keep a map of the places you've eaten at, stamp them each time you go back, and write down how they tasted. The map is the heart of it. It was also the part that couldn't stop working.

## A pin for every place in town

The pins in those reports weren't the ones people had saved. They belonged to a layer I'd added on the app's second day, November 24, 2025.

I wanted the map to show what was around you, so you could tap a restaurant and add it. Each time you moved the map and it came to rest, the app searched Apple Maps for the area on screen. It didn't search once, either. It used fifteen words: restaurant, cafe, bar, bakery, pizza, noodle, sushi and so on. Everything that came back got a round white pin that I'd drawn myself.

When you moved on, the next batch was added to the last one. Nothing was taken away.

For most of a year this hardly mattered. The app started out searching a Korean map service, and Apple's pins only showed up if you switched to them from a menu. Then, early on November 25 this year, I fixed a real problem. Someone looking at Berlin was getting places in Korea. From that day the app picked its source by where the map was: the Korean service inside Korea, Apple everywhere else.

It was the right fix. It also switched on my old layer of pins for everybody outside Korea.

## The first limit was for the wrong reason

That same morning I went through the whole app looking for places where it could crash. I couldn't read the crash reports yet, so I was working only from the code, and I wrote that down in the commit.

The growing pile of pins was easy to spot. I decided it would end up using too much memory, and set a limit: keep the newest 400.

![Moving around a made-up city, with and without the app's own pins]({img}/pile.gif "A made-up city with 1,700 random places, run through the app's old rule. The black frame is what's on screen.")

You can see what's odd about that number when it's drawn. A limit of 400 stops the pile from growing. It still lets the app carry hundreds of pins for streets you left some time ago, and the frame in the picture never needs more than a fraction of them.

Memory wasn't the problem, though. The reports told me that two days later.

## Five seconds of comparing

Once I could read them, they were clear about where the time went. A map in this kind of app doesn't just hold its pins. Whenever anything on the screen changes, it goes through the pins again and checks which ones are new, which are gone and which have moved. You slide the map, it checks. You open a panel, it checks. You type in the search box, it checks.

With ten pins you'd never notice. With hundreds, each one a little drawing with a shadow, a check takes long enough to feel. And all of it happens on the one line of work that also has to answer when iOS says it's time to close.

![iOS allows five seconds and the app used all of them]({img}/five-seconds.png "The reports put the app at 5.0 to 5.4 seconds of work, all of it on the pins.")

So the app wasn't stuck, and it wasn't out of memory. It was doing exactly what I'd asked, for restaurants nobody was looking at anymore, and it needed more time than it had left.

There were a couple of milder reports too, where the app had frozen for about a second and then recovered. One of them pointed at the very line that draws my round white pin.

## The same restaurant, drawn twice

The obvious move was a smaller limit. Two hundred, maybe, or one hundred.

A change from the day before had made that pointless. Two messages had come in asking for a quicker way to save places from the map. One asked, more or less, why you couldn't just tap the restaurant that was already there. Apple's map has its own small marks for restaurants and cafés, and in my app those did nothing when you touched them. Only my pins worked. So on November 26 I made Apple's marks tappable. Touch one, and you get the name, the address and the phone number, ready to save.

![What my pins did and what Apple's marks did]({img}/twice.png "The last row does everything the first one does, and the app has nothing to keep up.")

That left two layers on the map showing the same restaurants and opening the same panel. One was drawn by Apple, who are very good at it. The other was drawn by me, and it was crashing the app.

They'd been sitting on top of each other since the first day. I'd turned both on in the same change, in November 2025. For a year the only reason to keep mine was that Apple's couldn't be tapped, and as of the afternoon before, that reason was gone.

I took the layer out a little before one in the morning on November 27. The fifteen searches, the limit, the pin and its six colours all went with it. The map looked about the same afterwards, since Apple had been showing those places all along.

## Looking for its relatives

A day later I went through the rest of the reports. They all told the same story, and they all came from versions that still had the layer. So the cause was gone. The habit behind it wasn't.

In Korea, the button for nearby restaurants brought up to 30 places from the Korean service, and every press added 30 more to the ones already there. It was the same mistake with a slower fuse. Now a press replaces the old batch.

The restaurants you've saved were next. Three days before, I'd added a way to bring in your saved places from Google Maps in one go, and that can be several hundred. Each would get a pin. There the pins are the whole point, so I couldn't just drop them. The map now puts up 150 at most, starting with the ones nearest to where you're looking, and it picks again as you move.

![The nearest 150 of 600 saved places, in two parts of a map]({img}/nearest.png "600 random points run through the app's rule. The cross is the middle of the screen. Grey ones have no pin at that moment, but they're still in your list.")

If you have fewer than 150 places, nothing changes. If you have more, you're missing pins only for places far from where you're looking.

On December 5 I even brought back a layer of nearby places outside Korea, because the button there had been moving the map and showing nothing new. This time it waits until you press it, searches once within a kilometre, and stops at 40.

![How many pins each kind could reach before and after]({img}/limits.png "Every kind of pin has a ceiling now, and nothing piles up while you move the map.")

I checked again on December 7. The map crashes were all from the old versions. One newer report had turned up, and in that one the app had been sitting idle.

## What the map draws for itself

I had treated the map as an empty sheet that I had to fill. It was never empty. The places were printed on it before I got there, and what it lacked was a way to touch them.

So these days the app draws only what Apple can't know. That's a stamp with the number of times you've been, a gold star for the places you love most, a bookmark on the ones you haven't got to yet.

![The map with stamps, and the taste map]({img}/app.png "Sample restaurants on the map in early December. The small orange marks are Apple's. The stamps are the app's.")

[Insaeng Matjip is free]({app}) for your first 30 restaurants, and the map is part of that. Move it around as much as you like. When you close it now, it closes.
