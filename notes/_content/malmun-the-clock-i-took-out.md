---
title: The language app that knew what time it was
description: I built a banner that offered the Indonesian you'd need at this very hour. All night, every night, it had exactly one idea.
date: 2027-01-14
app: Malmun
page: IndonesianSmallTalk
store: 6764088776
tag: malmun
image: https://m1zz.github.io/IndonesianSmallTalk/img/en/og.jpg
---
At nine in the evening, my language app would suggest you practise a conversation in a hotel lobby. It suggested the same thing at ten, at midnight and at three in the morning. If you'd already finished that conversation, it put a green tick on it and went on suggesting it.

It did this for nine hours every night, all week. I had built it to be helpful.

[Malmun]({app}) is an iPhone app for practising small talk. You pick a scene, somebody says something, you choose what to say back, and the conversation goes a different way depending on your answer. Today it covers six languages. In the spring it covered only Indonesian, with five conversations that had nothing to do with each other.

![A banner that follows the clock through one day and gets stuck on one scene from 21:00]({img}/banner.gif "A drawing of the banner, not a screenshot. The scenes come from running the rule from September 9 for every hour of one Wednesday.")

## A hundred words

The conversations came first, in April. On May 10 I put a hundred words in beside them, chosen for a business trip. Hello, please, how much, left, right, the bill. Each word came with two example sentences, and they were sorted into three levels, with the ones you can't do without at the top.

A list like that is satisfying to work through, because you can count it. The trouble shows up when you open your mouth. Indonesian has more than one way to say nearly everything, and which one is right depends on who's standing in front of you.

So the words I added the next day mostly came in pairs. There's a sentence for your boss and a sentence for your friend, marked formal or casual. I also added a way to read them as a chat, formal on the left as if somebody else were talking, casual on the right as if it were you.

![Three pairs of Indonesian sentences, formal on the left and casual on the right]({img}/register.png "Three of the pairs added on May 11.")

That's better than a list. But the words sat in one part of the app and the conversations in another, and a pair of sentences can't show you who you'd be saying them to.

## The wrong answer isn't wrong

Here's a sentence every beginner can manage: "Jalan-jalan aja." It means "just travelling around". The grammar is fine and a friend would nod at it.

Now say it to an immigration officer who has just asked, very formally, what the purpose of your visit is.

![The immigration scene with a full answer on one side and a casual answer on the other]({img}/scene.png "Part of the first scene of the day in Bandung, with the app's own lines.")

In the app, that answer gets you more questions. How long are you staying? Where? The full sentence, with the purpose, the number of days and the city all in it, gets you waved through. A note under the casual one explains that "aja" belongs to relaxed talk, and that at this desk it sounds a little rude.

No flashcard can tell you that. The words are right on both sides. It's the place that makes one of them wrong, so the place has to be in the lesson. This scene comes from the course I wrote in September, and the place is where that course starts.

## Three days, eighteen scenes

On September 9 I stopped collecting separate conversations and wrote three days instead.

There's the first day of a trip to Bandung, from the immigration desk to the hotel. There's a first day at a new office, starting on the back of a motorbike taxi. And there's a weekend in a neighbourhood, with a market, a barber and a night market. Each day has six scenes, each scene has a time and a place, and between them there are small notes on how you get from one to the next.

![Three days drawn as lines with six scenes each, from 07:30 to 21:30]({img}/days.png "All eighteen scenes and their times.")

I like what a day does to a lesson. Nobody remembers unit seven. But you know what comes after landing at an airport, so you know where you are in the course without being told.

I went back and checked the May word list against these scenes. Of the hundred words, 62 turn up somewhere in the eighteen conversations. The other 38 include "left", "right" and "straight on". None of my three days has you asking for directions, it turns out.

## So I added a clock

Once every scene had a time, the next step looked obvious. Your phone knows what time it is too.

I split the day into six parts, gave each course its days of the week, and put a banner at the very top of the home screen. Now: Wednesday, 12:10. Here's the team lunch, practise it. The line under it said these were words people really use at this hour.

It went further than the banner. A red line on the day's timetable showed the present moment, a badge marked the scene that was happening "now", and you could sort the course to start from the current time. On the weekly grid, the cell for this hour had a red border.

There was even a backup rule. If no scene fell in the current part of the day, the app would look for the nearest one.

## Nine hours in the lobby

For this article I took that rule and ran it for every hour of a week.

Five of the six parts of the day were three hours long. The sixth was called night, and it ran from nine in the evening to six in the morning. Of the eighteen scenes exactly one fell inside it, the hotel lobby at 21:30, where you ask the front desk about tomorrow.

![A week of 168 hours with the nine night hours of every day marked]({img}/week.png "One square is one hour. Pink is when the banner had the hotel lobby and nothing else.")

That's 63 hours out of 168. And because there was always one scene at night, the backup rule never ran. It was waiting for an empty part of the day, and there weren't any.

The daytime was odd in its own way. The immigration desk is the first scene of the trip, the one you'd want to get right before you land. The rule put it at the top of the banner for fifteen minutes on Saturday and fifteen on Sunday, a little after nine in the morning. On weekdays it never came first, because at nine o'clock the office course had a scene too, and that one won.

None of this is a bug. The code did what I'd asked. What I'd asked was the wrong question. The time on the phone is the learner's time, and the time on the scene belongs to the day in the story. Someone learning Indonesian on a sofa in Seoul at eleven at night isn't in a hotel lobby. They might be flying on Friday, and what they need is immigration.

## Taking it out

On October 19, a little after midnight, I took the clock out. The banner, the red line, the badge, the sort order and the highlighted cell all went, along with the code that picked scenes by the hour. More than eight hundred lines were deleted, most of them translations of sentences about the time of day.

The commit lists everything that was removed and doesn't say why. What I can say is that the clock never reached the App Store. The three days did, in the version that went out the day after.

What stayed is the part that has nothing to do with now. Scenes still have times, because a day needs a shape. The weekly grid is still there, and it tells you something the clock couldn't.

![The weekly grid with learned and not yet learned scenes]({img}/grid.png "A drawing of the grid with made-up progress. The Bandung trip has no weekday, so in the app it has its own row below.")

You can see which parts of the week you could already talk your way through, and which you couldn't. Tap a cell and you can practise whatever happens there, at any hour you like.

## No need to start at the beginning

One small card came through the change untouched. It sits at the bottom of every course, and it argues with the timetable above it. It says you don't have to start from the beginning. Real days don't come in order either. Each scene is its own conversation, and you can open any of them without having done the one before.

I think that card had the right idea before the rest of the screen did. The timetable is there so you can find your place in a day. Which part of the day you need is something only you know, and the app does better when it leaves that to you.

The three days are free to practise. To find them, set the language you're learning to Indonesian.

[Malmun is on the App Store]({app}). If you have a flight coming up, begin at the immigration desk, whatever time it is.
