---
title: The answer wasn't on the list
description: My app marks people on forty cocktails for a Korean bartending exam. Sixteen minutes past one in the morning, I found two drinks where the app itself had the answer wrong.
date: 2027-01-08
app: Bartender Practice
page: BartenderPractice
store: 6827375122
tag: bartender
image: https://m1zz.github.io/BartenderPractice/img/en/og.jpg
---
In a bar, a Cuba Libre with a piece of lime on the rim is a Cuba Libre. In the recipe list I was reading at one in the morning on November 27, it's a wedge of fresh lemon. It doesn't say lime, and it doesn't say whichever you have.

My app said lime or lemon. My app was the one giving out the marks.

It's called [Bartender Practice]({app}), and it's for people taking Korea's practical exam for bartenders. You're given three cocktails and seven minutes, and the drinks come from a set of forty standard recipes. The app calls out an order. You choose the glass, the ingredients and how much of each, the method, and the garnish. Then it scores you out of a hundred and shows what you got wrong.

![An order, a marked result and a recipe in the app]({img}/app.png "The app's own screens. The English version is in the next update. The one in the App Store today is in Korean.")

## Forty recipes in one file

All forty drinks live in a single file, and it's the plainest part of the app. A name, a glass, a method, a list of ingredients with amounts, a garnish. There are 142 lines of ingredients in it, from bourbon to a spirit made with ginseng.

Everything else leans on that file. The recipe pages show it. The practice rounds ask about it. The scoring compares your choices with it, and whatever the file says is right.

I'd had the file since the first day, October 27. By November 27 the app was ready to go out, and the build I meant to release was already made. It was made at 12:55 that night. At 1:16 I saved a change to the recipes.

That change came from a comparison. I'd put the recipes next to a list put out by a Korean association of bartending professionals, the 2025 edition of the forty exam cocktails. I checked glass, method, ingredients, amounts, garnish, drink after drink.

![Forty glasses being checked, with two turning orange]({img}/forty.gif "The forty drinks in the app's order, each in its own glass. My note from that night counts 39 compared, and two that differed.")

Every amount agreed. So did every glass. Two garnishes didn't, on the Long Island Iced Tea and the Cuba Libre. In both cases my file said a wedge of lime or lemon, and the list said a wedge of fresh lemon.

## Wrong in a way you can't see

Two garnishes out of forty recipes sounds like a rounding error. Follow them through the app, though, and the number matters less than the kind of wrong it was.

If the app had asked for a cherry on a Cuba Libre, somebody would have noticed. A strange answer gets looked up. "Lime or lemon" looks fine. It's true of three other drinks on the list, and it's close to what you'd be handed in most bars.

And nobody using the app could have caught it by playing well. When you practise, you pick the garnish from a list. Lemon wedge wasn't on it. Suppose you had studied from the association's list and knew it had to be lemon. You'd go down the choices, find nothing that said so, settle for "lime or lemon", and get all twenty points.

![The citrus choices before and after the fix]({img}/choices.png "Only the choices with lemon or lime in them. The full list has more. The right answer had to be added before it could be right.")

So the app would never have told you that you were wrong. It would have told you that you were right, about something slightly different, as many times as you cared to practise.

## Seven things to do with a lemon

The fix was a few lines. I added a new choice to the garnish list, a wedge of fresh lemon, and pointed two drinks at it.

That made the list harder, and I think it should be. Twelve of the forty drinks are finished with lemon in some form, and they do it in seven different ways. There's a slice and there's a wedge. There's a strip of peel, twisted. There's a slice with a cherry. Three of the seven let you use lime instead, and each of those belongs to exactly one drink.

![Seven lemon garnishes and the drinks that use them]({img}/lemons.png "Every drink of the forty with lemon in its garnish, as the recipes stand now.")

Seen like this, "lime or lemon" isn't a relaxed way of saying lemon. It's its own answer, and it belongs to the Moscow Mule, the Sea Breeze and the Cosmopolitan. By spreading it over two more drinks I'd blurred a line that somebody preparing for this exam has to learn.

Fourteen of the forty have no garnish at all, by the way. That's a choice on the list too, and an easy one to forget.

## What twenty points are worth

Here's what a garnish costs in the app's own scoring. The glass, the method and the garnish are worth twenty points each, all or nothing. The ingredients share forty. A right ingredient in the wrong amount gets half of its share, and something that isn't in the recipe takes five points away.

![What one mistake costs on a Cuba Libre]({img}/score.png "Worked out with the app's scoring rules on the corrected recipe. The weights are the app's own, not the examiners'.")

On a Cuba Libre, forgetting the lime juice costs you thirteen points. The wrong garnish costs twenty. Of all the single mistakes in that chart, the one I'd got wrong myself is the most expensive.

You'd still pass with eighty. But this is an app whose whole promise is that it checks your answers, so its answers had better have been checked first.

## When the list looks wrong

There was one more difference, and I didn't change it.

For the Negroni, the association's page gave the method as blend. Blending means crushed ice and a machine. A Negroni is gin, vermouth and Campari in a short glass over ice, and my file said to build it, which is to pour it straight into the glass it's served in. I took the other one for a typing mistake and left mine alone.

It would've been simpler to copy everything and stop thinking. But then I'd have fixed two errors and brought home a third. A list you trust still has to be read.

What I did do was write it down. At the top of the recipe file there's now a short note that says which list I compared with, on which date, what I compared, and that I disagreed about the Negroni and why. If I turn out to be the one who's wrong, the next person to open that file will know where to look. It'll probably be me.

The same note says what I left out. The association's page has photographs and descriptions, and it asks people not to copy them. I took neither.

## Telling people

The first version reached the App Store on November 28 from the build I'd already made, so it went out with the old answers. The corrected recipes went into the next one, built on December 7.

Usually, the notes that go with an update are about what's new. These were three lines, and all three were about this. The recipes have been checked again against the association's 2025 list. The Cuba Libre garnish is now a lemon wedge. So is the one on the Long Island Iced Tea.

I named the drinks because "various fixes" would have been no use to anyone. If you'd practised those two with the old answer, you needed to know which two they were.

Recipes for an exam can change, too. A list that's right for 2025 is only right until there's a newer one. The app's page says so, and tells you to check the latest recipes from the body that runs the exam before you sit it. I'd rather send you there than have you take my word for it.

## Forty drinks, free

[Bartender Practice]({app}) is free, all forty recipes included, and it doesn't need an account. You don't have to be taking an exam. It's also a decent way to find out how much of a Margarita you actually know, starting with which glass it goes in.

And if a Cuba Libre comes up, it's lemon.
