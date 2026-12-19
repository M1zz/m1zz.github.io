---
title: The one who asks is not the one who pays
description: Adding a price to a toy app for small children meant designing for two people at once, a child who taps and a grown-up who decides. Here is how the locked toy, the ask and the shop changed over four days.
date: 2027-04-07
app: Jomul Jomul
page: Jomul
store: 6843884335
tag: jomuljomul
image: https://m1zz.github.io/Jomul/img/en/og.jpg
---
Most paywalls are written for the person holding the phone. In [Jomul Jomul]({app}) the person holding the phone is often too young to read, and certainly too young to buy anything. The person who can buy is somewhere else in the room.

So when I added a way to pay, on December 8, the first line of the commit message described two people: children play for free, and when a child asks, a parent buys once and opens everything. Everything after that line is about keeping those two roles apart, and about what the child sees in between.

This post follows that design over four days, from a plan in a to-do file to the version in the app now.

## The plan on December 6

Before there was any paying in the app, the to-do file had a section called "Selling (after launch)". It had one line with most of the ideas already in it. Free would be our own village plus the toy that comes to visit each day. There would be a season pass as a subscription and a one-time purchase to keep everything. A locked place would look like a sleeping house, not a padlock. The purchase screen would only appear after a parent check. Restore purchases and family sharing were on the list too.

Two of those ideas survived exactly. The parent check is still the only door into paying. The visiting toy is still free. The others moved, and the way they moved is the interesting part.

![How the rules moved from Dec 6 to Dec 9]({img}/rules.png "From the to-do file of December 6 and the commits of December 8 and 9. The orange boxes are what changed on the 9th.")

## A gift, and a picture with no words

On December 8 the plan became code. There was one product, a lifetime pass, and no subscription. A locked toy didn't become a sleeping house in the end. It became a present: the toy is still drawn, so the child can see what it is, with a ribbon around it.

What happens when a child taps one of those presents was the main piece of design. The app can't explain pricing to a two-year-old, and it shouldn't try. So the first thing the child sees is a card with no text on it. There's the present with the toy inside, and one big wooden button with a picture of a grown-up holding a child's hand. A voice says "Shall we open it with a grown-up?" Tapping anywhere else closes the card.

The button leads to a parent check. It's a multiplication, two numbers from six to nine, with six answers to pick from. A wrong answer doesn't give a second try. It just closes. The point is not security. The point is that a child pressing buttons at random doesn't land on a payment screen.

![What happens after a child taps a locked toy]({img}/flow.gif "Redrawn from the app's code for the ask card, the parent check and the shop. Simplified, not a screenshot.")

Only after that does the shop open. The shop shows the toy the child just asked for, and below it up to five other locked toys the child has asked for before. The device keeps a count of each present the child taps. The parent sees what they would be buying in terms of what their child already reached for, not as a list of features.

There was one more rule on December 8. If a parent closed the shop without buying, the child wasn't asked again that day. For the rest of the day the presents only rattled when tapped.

## Why the rattle went away

That rule lasted one day. On December 9 the commit replaced it, and the comment above the new code gives the reason: if it only makes a sound and nothing happens, a child thinks it's broken.

So now, every time a child taps a locked toy, the card with the grown-up button comes back. It doesn't push any harder than it did the first time. It's the same picture and the same voice. But the child gets an answer every time, and the answer is the same: this one opens with a grown-up.

The same commit put a small gold padlock on every locked toy and every locked house, next to the ribbon, on a white circle so it shows up against any picture. The plan from December 6 had said no padlocks. Three days later there was one on every locked toy, and the toy itself still shows through.

## Ways to pay

Also on December 9 the one product became three. There's the lifetime pass, a yearly subscription and a monthly one. The shop shows the lifetime pass as the big button, marked as the best value, with smaller buttons for a year and a month underneath. The code comment explains the prices: ten months of the monthly plan add up to the lifetime pass, and the yearly plan passes it in the second year. If the subscription prices haven't arrived from the store yet, those two buttons are simply hidden.

A subscription is never written down on the device for good. The app stores the date it runs until, so it keeps working without the internet, and when that date passes the toys lock again. A lifetime purchase, once confirmed, stays. It's only taken away if the store reports a refund.

The same day I added a way to leave a tip for the developer. It only exists inside the parents' screen, behind the same multiplication. The commit is explicit about what was left switched off: nothing that pops up on its own, no review requests, no notices, no celebrations. In an app for small children, a payment or a link out of the app should never appear on a child's screen.

## What stays free

Deciding what was free mattered as much as deciding what was paid, because the child has to be able to play properly before there's anything to ask for.

![What a family gets without paying]({img}/free.png "From the store code: the free list, the daily visitor and the founding families.")

Our own village is free, all of it. Each of the eleven neighbouring villages keeps one toy that is always open. Each day one toy the child hasn't met yet arrives on a cart. And anyone who was playing before paying existed keeps everything. The app looks for two things: signs of earlier play on the device the first time the paid version opens, and, through the store, which version of the app was first downloaded. The second one still holds after the app is deleted and installed again.

## A place that isn't for asking

The most recent change is from December 18. The three toys a child has played with longest now come out into the home yard, so they're within reach as soon as the app opens. The child doesn't choose them, because the comment notes that two- and three-year-olds can't really "collect" things. They're picked from time played, at least a minute, and once a toy has a spot it keeps it until a toy played even longer comes along.

![Three toys in the home yard]({img}/mine.png "Play times are an example. The rule is from the code: open toys only, a minute or more, three spots.")

One line in that code is the reason this post exists. A locked toy is never put in the yard, and the comment says why: it's not a place for making children ask. The child already has a way to ask, the present and the grown-up button, and it works every time. The yard is for toys the child can actually pick up.

Four days of changes, and the shape that came out of them is simple to say. The child sees the toy, hears that it opens with a grown-up, and never sees a price. The grown-up sees what the child wanted, does one sum, and decides. You can see both sides in [Jomul Jomul]({app}).
