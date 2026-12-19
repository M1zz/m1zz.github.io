---
title: You have two pans but only one pair of hands
description: I built a cooking timer that ran both pans at once. It took four more versions to get the cook right.
date: 2027-01-07
app: Geusaie
page: geusaie
store: 6793473149
tag: geusaie
image: https://m1zz.github.io/geusaie/img/en/og.jpg
---
Spaghetti with garlic and oil takes about fifteen minutes and almost no ingredients. It also has a moment, near the end, when the pasta has to come out of the water and the garlic has to come off the heat. If either one waits, dinner gets worse.

Recipes don't prepare you for that. They're written as a list, one step after another, and the stove doesn't work like a list.

I make [Geusaie]({app}), a cooking timer for dishes that need two pans at once. The name is Korean for "in the meantime", as in: the pasta is boiling, and in the meantime you make the sauce. Right now it says one thing at a time, and it knows whether that thing can wait.

![Two screens from the app, one for slicing garlic and one for frying it]({img}/app.png "Green means there's no rush. Red means it can't be put off. Only the pans have a countdown.")

Getting there took five versions of the same plate of pasta. The first four each drew a tidier chart than the last, and each was wrong about the cook.

## Everything at the same time

The first commit is from July 20, at 4:33 in the afternoon. I'd taken a real recipe and turned it into a chart measured in seconds. There was a row for the noodles, one for the sauce and one for finishing the dish. Wherever two bars sat above each other, those things happened together.

That was the whole idea. Cooking isn't a line, it's several lines at once, and an app could show them.

![The first chart, with two jobs for your hands overlapping near the end]({img}/first-chart.png "Drawn from the recipe data in the first commit.")

The chart is correct about the food. Water takes five minutes, pasta takes eight, and garlic started at minute eight is done when the pasta is. But look at 12:45. You're stirring garlic, which burns if you leave it, and you're also scooping out a cup of pasta water. The chart had no objection, because those are two different rows.

It had left something else out as well. The garlic goes into the pan at minute eight, and nothing on the chart says that anyone sliced it.

## One pair of hands

Forty-eight minutes later I committed a new rule, and the message starts with it: you only have one pair of hands.

Two pans can run together. Two jobs for your hands can't. So the rows changed from parts of the dish to who does the work. One row was for your hands, in strict order, with nothing allowed to overlap. The other was for things that carry on without you, like water heating or pasta cooking. I added a check that goes through a recipe and catches any two hand jobs that touch.

Now the slicing and chopping had to go somewhere, and they fit in while the water was heating. This was the first version that looked like a person cooking, rather than like a dish being cooked.

Then I went too far with it. The new row had gaps, about three minutes of them in all, and I treated them as waste. Fourteen minutes after the first rule, I committed a second one: the hands should never be idle. I filled the holes with grating cheese, warming plates and getting things out of the cupboard, until the number of seconds with empty hands was zero.

![The row for your hands in three commits from the same afternoon]({img}/hands.png "The small bars are adding the pasta and draining it. By 5:35 there isn't a free second left.")

I also gave each pan its own row in that commit, so a dish with two pans had three timers, one for each pan and one for you. That part has lasted. The zero hasn't.

The next morning I renamed the project. After that there isn't a commit for two months.

## Somebody has to light the stove

When I came back on September 23, one of the things I found missing was the fire.

The chart said water heats from 0:00 to 5:00, as if it did that by itself. Somebody has to fill the pot and turn the burner on. So every stretch of time a pan spends alone now had to be started by something a person does, and I wrote a check for that too.

The same day I went after the feeling of being chased. With no gaps in your row, there was always a number running down and always another job behind it. I took the countdown off whatever your hands were doing and replaced it with a bar that fills up, next to words like "take your time". I removed the alert that told you a hand job was over. From then on, the phone only called you when a pan was done.

All my checks passed that day. No overlaps, no idle seconds, nothing starting on its own. On paper it was the best schedule I'd made, and I replaced it before the next morning.

## The schedule didn't know you were late

Every version up to then had something in common. Each step had a time written on it. Add the pasta at 5:00. Start the garlic at 7:20. Drain at 12:40. The app held on to one fact, the moment you pressed start, and worked out everything else from it.

That only works if you do everything on time. Say the water boils at five minutes and you're still chopping, so the pasta goes in two minutes late. The chart doesn't know that. At 12:40 it tells you to drain pasta that's two minutes short, over garlic it had you start two minutes early.

![The same dish under fixed times and under the new plan, with the pasta going in two minutes late]({img}/late-pasta.gif "Above, the times written into the September 23 recipe. Below, the app's current planning rules, run for this article with the pasta added late.")

You could pause it, but that was one clock for everything, and your pan doesn't pause.

So in the early hours of September 24 I took the times out. A recipe in the app no longer says when anything happens. It only says what comes after what. The pasta goes in after the water boils. The draining comes after the pasta is done. The app looks at what you've really finished and when you finished it, and works out the rest from there, over and over, while you cook.

The sauce is planned backwards. It's tied to the moment the pasta comes out, so the app counts back from there to decide when the garlic should go in. If the pasta is late, the garlic is late too, and that's exactly what you want.

## What can wait

Taking the times out left a question I'd been skipping. If everything can move, what happens when two things want you at once?

They aren't equal. If you stop halfway through a clove of garlic and come back three minutes later, it's still half a clove of garlic. If you stop halfway through draining pasta, it goes soft. I'd been putting both in the same row and calling them hand jobs.

So there are three kinds of work now, and the note at the top of the recipe file says this sorting is the whole app:

- **Work at the board.** Slicing, grating, measuring. It can always wait.
- **Work at the stove.** Your hands are tied up while you do it, and some of it can't be late.
- **Time the pan spends alone.** It starts when you start it, and after that it doesn't wait for anybody.

![The current plan for the same recipe, sorted into three kinds of work]({img}/three-kinds.png "The arrow is the backwards part: when to start the garlic is counted from when the pasta comes out.")

Work at the board is no longer measured by the clock. The app counts how much of it you've done. When the pot needs you, the slicing stops where it is. When you've dealt with the pot, it picks up from the same spot.

This is also why the two screens at the top look so different. Slicing garlic is green and tells you there's no rush. Frying it is red. They're both jobs for the same two hands, and until that night the app had treated them as the same kind of work.

## Twenty seconds

The current plan for this dish takes 15 minutes and 20 seconds, which is 20 seconds longer than the old one. There are 20 seconds in it when your hands have nothing to do, just before the garlic goes in.

In July I'd have found a job to put there. I don't look for one anymore. A schedule with no slack is only right for a cook who's never late, and the slack was never the problem anyway. The trouble was treating a clove of garlic and a pot of pasta as if they were in the same hurry.

The times in the recipes are still estimates. Your burner isn't mine, and a wide pot boils differently from a tall one. The app can follow you when you're late, but it only finds out what happened when you tell it, by pressing Next or saying it out loud if your hands are wet.

[Geusaie is on the App Store]({app}), and the garlic and oil spaghetti from this article is free, along with a tomato cream pasta. Put the water on first. The garlic can wait.
