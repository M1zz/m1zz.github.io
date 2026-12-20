---
title: Every sentence needs a quote
description: My restaurant app started describing famous places. Then I held each sentence up against its sources, and in Macau eight of twelve had something nobody had said.
date: 2027-05-01
app: Insaeng Matjip
page: RestaurantMap
store: 6755934548
tag: insaengmatjip
image: https://m1zz.github.io/RestaurantMap/img/en/og.jpg
---
Kau Kee is a beef brisket shop in Central, Hong Kong. Its best-known bowl is brisket in a clear broth, with Chinese medicinal herbs in it. On the evening of December 4, the description my app was about to show for Kau Kee said the broth was deep and soy-dark, with warm spice notes, and that there were springy noodles underneath.

It read well. It sounded like someone who had been there. None of the pages it listed as sources said any of it.

I make [Insaeng Matjip]({app}), a map and diary for restaurants you've been to. You save a place, log each visit, and the app slowly learns your taste. This is about a feature I added in December that tells you about restaurants you haven't been to yet, and about what it took before I could trust a single sentence of it.

## A map of your taste

The app puts every visit on two scales. One is how rich the food was, the other is how much spice and salt it had. Your visits make a point on that map, and that point is "your taste".

On December 2, at twenty past six in the morning, I added fifty well-known restaurants in Seoul to the same map. Each one had a few sentences about what the food tastes like, a position on the two scales, and two to four links to the pages the sentences were based on. The idea was simple. If your point sits near theirs, you might like them.

By eight o'clock the same morning there were 138 places, in Seoul, Busan, Tokyo and 48 cities abroad, in all 24 of the app's languages.

That speed is a clue to how it was made. I didn't read hundreds of reviews myself. An AI model did the reading and the writing, following a guide I kept in the project. Read several public reviews, the guide said, and write only the taste in your own words. Don't copy sentences, don't include ratings or reviewers' names.

The guide asked for sources. It didn't ask what each sentence was resting on.

## Twenty-two minutes

At 9:16 that evening, nine places in Hong Kong and twelve in Macau went in. With them came a change in how the work was published. From then on, each city would go straight into the app's data without me reviewing it, so the guide said the rules had to be strict.

What happened over the next twenty-three minutes is in the project history, minute by minute.

![Timeline of the evening of December 4, one rule after another]({img}/evening.gif "Commit times from that evening, Korean time. Blue is a new rule, red is something taken back.")

Three minutes later the first new rule went in. A place had to have been open more than ten years, or rated by a serious guide year after year. Sponsored posts and paid lists stopped counting as sources. Two minutes after that came a rule about speed: check one place at a time, and if you can't read a source, leave the place for later.

At 9:28 an automated run published fifteen places in Taipei. Sixteen seconds later it took them back, because the guide had changed under its feet. The note on that revert lists what was wrong. Most of its sources were personal travel blogs and list articles. Many founding years weren't confirmed. One place opened in 2020, another was a branch of a chain.

Then two more rules. Look first for government certificates for old shops, which you can't buy. And every place has to be open now, confirmed by something dated within the last twelve months.

At 9:38 Macau went from twelve places to two.

## What was wrong in Macau

The Macau descriptions had been checked again, sentence by sentence, against the pages they cited. Some of what turned up was ordinary, like an address from before a move, or a shop that had changed hands. Most of it was something else.

![The twelve Macau places, coloured by what the check found]({img}/macau.png "From the check file in the project. Two stayed. Ten went, eight of them for writing things no source said.")

Eight of the twelve had taste descriptions with details that weren't in any source. They weren't wild. That was the problem. Restaurante Litoral's chicken came in "a thick sauce of coconut milk, garlic, butter and paprika". The Michelin page describes African chicken with coconut and caramelised onion. Butter, garlic and paprika are what that sauce plausibly might have. Nobody said it did.

Castiço was listed for its duck rice. Its Michelin page doesn't mention duck rice at all. The dishes it names are stewed pork with clams and salt cod fritters. Three places had their Chinese names wrong by one character.

It was the same pattern every time. When a source was thin, the gap got filled with what a dish like that usually is. Kau Kee is the clearest case. Its two sources were a list article and a Michelin list page that gives names and no descriptions. There was nothing on either page about the broth, so the broth got described anyway, as a beef noodle broth often is.

A minute later, eight of the nine Hong Kong places went too. One more went from Seoul, a bagel shop that opened in 2021. It was famous, but it had not been famous for long.

## A ledger

The fix that night went into a second file for every city, one the app never sees. I call it the ledger.

For each place, the ledger holds a link and a short quote for each claim: that it's been around a long time, that it's open now, its address, its signature dish. And for the description, one quote per sentence, in order, taken word for word from a page in that place's source list, forty words at most.

A checking script now refuses any city where a sentence has no quote. The guide puts the writing rule plainly. If the source only says the texture is soft, write "soft" and stop there. Don't add cooking methods, ingredients or temperatures from common sense. If there isn't enough for two sentences, the place doesn't go in.

![Kau Kee's description on December 4 and today, with today's quotes]({img}/kau-kee.png "Kau Kee came back later with a new description. Each sentence sits on the quote underneath it.")

The ledger also has a list of places that were looked at and left out, with a reason for each, so nobody researches them twice. Those lists turned out to be the most interesting part of the project.

Guangzhou finished the next morning with nothing in it. Fourteen places had been looked at. One, a clay-pot rice shop more than thirty years old, had the history and was confirmed open. A city needed at least three places that sure, and it was alone. Jeonju, which Koreans think of as the country's food city, has one place in the app and nineteen in its left-out list. One of those nineteen opened in 1952 and holds the government's certificate for long-running shops. Nobody could find a review, outside an advert, that said what its food tastes like.

![Places in the app and places written down as left out, for eight cities]({img}/cities.png "From the city files and the ledgers today.")

## A quote can be about someone else

Overnight, six research runs worked through cities in parallel. By ten the next morning there were 572 places. Every one of them had a ledger.

On December 7, eighteen of them were picked out and checked against their sources one by one. The ledger had made one kind of mistake impossible and left another wide open.

A pizzeria in Naples had a quote for every sentence. One of the quotes was a sentence about Neapolitan pizza in general, not about that pizzeria. Its signature dish was one the source mentioned for its price. And its two sources, which counted as two, belonged to the same media company.

The script can check that a quote exists, that it's short, and that its link is in the source list. It can't read the quote and decide whether it supports the sentence. That still has to be done by reading.

So the rules about sources got tighter. Some sites look independent but take applications or payment from restaurants, and those were blocked by name. User review pages stopped counting as a review. Two outlets from the same company became one. The new rules caught 174 places. For 141 of them, better sources were found. Six sentences were deleted because nothing could support them, and 29 places were removed. One place in Naples had already been dropped earlier that evening, so the list went from 571 to 542.

## From famous to verified

On December 8 I renamed the feature. It had been "famous restaurants". Famous was never what I could stand behind. I couldn't even check it. What I could check was narrower, and the app now says exactly that under every place's sources:

> We only pick places with a long track record, at least two independent non-advertising reviews, and doors open today. Taste notes are rewritten using only what those reviews say.

The same morning I made the rules stricter again. Abroad, a place whose taste rested on a single outlet was out, even if that outlet was a good one. A shop's own website stopped counting as evidence for how its food tastes. In Korea I allowed one exception. A shop with the government's long-running business certificate needs only one independent description, because the certificate already proves the years.

That removed 51 more. The list went from 599 to 548.

![Number of places in the list from December 2 to December 18]({img}/count.png "Counted from the data files at each change. It hasn't moved since December 8.")

The places from the very first morning went through the same checks, since they'd been written before there was any ledger. Of those 138, 52 are no longer in the app.

## What it says now

Today there are 548 places in 102 cities. Each has a short description in every language, the dish it's known for, where it sits on the two taste scales, and links to the pages behind it. The left-out lists hold 797 places across the same cities, which is more than the app shows.

The checking script still runs on every change. A place with low confidence and fewer than two separate sources for its taste fails. So does one whose "open now" evidence is more than a year older than the research date. None of that makes the descriptions true on its own. It makes every sentence point at the words it came from, so that when one is wrong, anyone can find out how.

Three of the Macau places I removed that night are back. Castiço's signature dish is now the stewed pork with clams. And if you go to Kau Kee, the app will tell you the broth is clear and has herbs in it.

[Insaeng Matjip is free]({app}) for your first 30 restaurants, and you can browse the verified places and their sources without paying. Every place has a button that says the information is wrong. If a sentence reads wrong to you, that's the one to press.
