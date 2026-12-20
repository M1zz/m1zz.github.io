---
title: Can you start it now? It took me four tries to ask
description: My to-do app asked what percentage of the job each step was. Nobody splitting up a job can answer that, so I spent a week finding a better question.
date: 2027-05-05
app: Rainbow of Desire
page: ScheduleDensity
store: 6755280882
tag: rainbow-of-desire
image: https://m1zz.github.io/ScheduleDensity/img/en/og.jpg
---
You have a report to write, so you break it into steps. Decide the outline, gather the files, write it, send it. Now, what percentage of the whole is "gather the files"?

I don't know either. But for one day in August, that's what my app asked.

I make [Rainbow of Desire]({app}), an iPhone app that shows how full your weeks are, with each commitment drawn as a band of colour. It also has a to-do list, and a to-do can be split into steps. This is about that one feature, and the week I spent working out what it should ask you.

## Five minutes, twelve times

The reason for splitting anything was a problem of my own. I had been cutting small repeated chores out of my day, and the time I got back was real. I'd wanted it for writing. I still didn't have time to write.

The time came back in crumbs. Forty seconds here, two minutes there. Five minutes twelve times isn't an hour, because writing needs a few minutes just to remember where you were, and by then the five minutes are gone. Mine mostly went into scrolling.

So some work fits in a crumb and some doesn't, and you need to know which before the crumb turns up. If you start choosing when you get five free minutes, the choosing uses them up. That was the job I gave the app. Take a big to-do, split it, and have something ready to pick up.

## Try one: what share is it?

On August 23 I built it top down. You said how long the whole thing would take, and that was the hundred percent. The steps shared it out. Four steps got a quarter each, and if you changed one, the others moved so the total stayed right.

![Changing one step's share makes all the others move]({img}/percent.gif "The August 23 arithmetic, run again on an example. Black means you've fixed that share by hand.")

I was careful with the sums. Split an hour seven ways in whole minutes and four are left over. I made sure they were handed out too, so the total was always exactly a hundred.

The arithmetic was correct and the question was useless. If you haven't written the report, you can't know that the outline is 10% of it. And suppose you did know. Nothing about the number 10 helps you begin.

## Try two: what's in the way?

I threw it out the next day.

What decides whether you do a step, I wrote at the time, is what's still left before you can put your hands on it. So each step got one of five words instead of a number. Roughly translated, they were "right away", "once it's laid out", "in deep focus", "decide first" and "waiting".

Each word also told you when. Something that needs its papers laid out is for a moment when you can lay them out. Something waiting on a reply isn't your problem until the reply comes.

The hours turned around as well. Instead of pouring down from the top, they added up from the steps. Even the progress bar had to change. A step that's waiting on someone takes none of your time, so under the old sums you could finish it and the bar wouldn't move. I switched to counting steps.

It had one bad habit, which I fixed a day later. The app also made its own guess from the words in a step's name, and the guess won. You could mark a step "right away" and be told, on the same screen, that you had nothing you could do in five minutes. If I ask you something, I shouldn't overrule the answer.

## Try three lasted 36 minutes

Choosing a word also filled in a time, and the two were shown together. "Right away, 15 min." "Laid out, 30 min."

Is that a condition or a length? It read like one lump, and each half made the other harder to follow.

On the evening of August 28 I set out to repair the wording. The five words became proper phrases: ready now, needs setting up, needs focus, needs a decision, waiting for an answer. I moved the time outside the label. I added a line of explanation under every choice.

![Four commits between 21:03 and 21:39 on August 28]({img}/evening.png "Times taken from the commits.")

Seventeen minutes later I took the labels off the list, because writing down one line shouldn't mean making three decisions. Seven minutes after that I took them off the detail page, where they were covering up the steps. That left a filter and a few odd corners, and at 21:39 I deleted the whole idea.

The whole design had rested on there being only one thing to choose. It had to be obvious, and if it needed a line of explanation under every option, it wasn't.

For the next day and a half, all the app asked about a step was how long it would take.

## Try four: stop asking first

I still needed to know which steps fit in five minutes. What I'd got wrong was bigger than the wording. With a label, the app hands you a verdict. If the verdict is off, you have no way to see why, so you can't tell whether the app is wrong or you've misunderstood it.

So on August 30 I put the reasoning on the screen instead, as two questions anybody can check.

- **Does it start with no warm-up?** If you have to read back to where you were, five minutes goes on that.
- **Can you finish it in five minutes?** If not, it stays half open in your head and leaks into the next thing.

Two yeses make it a five-minute step. Anything else needs time set aside.

![What the app asked, in four versions]({img}/asks.png "The questions are shortened and translated. The dates are from the commits.")

The other change was who goes first. The app now answers both questions itself, from the step's name and its length. "Call the clinic" starts cold and ends when you hang up. "Write the report" doesn't. You only step in when it has guessed wrong, and then your answer stands.

Writing a line down went back to being just that. You type it and move on.

## And then everything took five minutes

There was a hole in this, and it showed by the next day.

If you typed only a name, with no time, the app treated the missing time as no time at all. Something that takes no time certainly fits in five minutes. So nearly everything you wrote got a little green bolt, the mark for "pick this up now".

![Six to-dos with only a name, judged by two versions of the app]({img}/bolts.png "Both versions of the judging code, run again for this article. I typed the names in Korean, the app's only language then.")

Moving house: five minutes.

It was fixed on August 31, and the fix was to teach the app a third answer. Without a time, and with no familiar word in the name, it now says it doesn't know yet. A bolt is worth something only if you can trust it, and one on every line is the same as none.

That's also why the very top of the list is closed to the app's guesses. Only steps you've marked yourself go there.

## Steps that don't wait for each other

Once the app knew which steps were ready, another old assumption showed. It had always treated steps as a queue and offered you the first unfinished one.

For draft, revise, publish, that's right. For moving house it isn't. You can book the movers, change your address or pack a box in any order, and the app was showing you one of the three and hiding the others.

![A chain shows one step, a loose set shows three]({img}/order.png "A drawing of the switch, with the two examples I was working from.")

I could have let you connect steps to each other with arrows. But someone splitting a job by hand ends up with four or five lines, and those are nearly always all in order or not at all. So there's one switch for the whole set: in order, or any order.

## What's left of the percentage

It's still there, in a way. If you give your steps times, the app shows what share of the whole each one takes. It's useful, since the step that comes out at 60% is the one to split again.

It was the same number all along. I had been asking you for it, when it was something the app could work out and tell you.

![The two questions and a split to-do in the app]({img}/app.png "Screens from the app's store pictures, with sample to-dos.")

The guessing still isn't clever. It goes by words. Type "File the taxes" in English today and the app gives it a bolt, because "file" is on its list of quick jobs. So open the step, see which of the two answers is silly, and flip it. I can live with an app that's wrong about your taxes, as long as you can see why and it takes your word for it.

[Rainbow of Desire is free to download]({app}), and splitting to-dos and the two questions are part of the free app. Take something you've been putting off, and look for the one step in it that needs no warm-up.
