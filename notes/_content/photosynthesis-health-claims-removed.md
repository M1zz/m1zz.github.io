---
title: I hid the health claims in July. I deleted them in December.
description: My daylight app launched with seventeen health tips full of percentages. They left the screen months before they left the app, and in between they came back as the labels on a setting.
date: 2027-03-11
app: Photosynthesis
page: SunlightTracker
store: 6758931631
tag: photosynthesis
image: https://m1zz.github.io/SunlightTracker/img/en/og.jpg
---
Since December 1, if you open the settings in my app to pick a daily goal, one of the four choices is called "45 min - Best for depression". The line under it says this is the most effective exposure time for easing symptoms of depression. The choice above it promises you'll fall asleep 23 minutes sooner, with 25% lower cortisol.

I made a screenshot of that screen for the App Store page. On December 18 I took all of it out and retook the screenshot. As I write, that change is in the next version, which hasn't gone out yet.

![The daily goal choices in the December 5 screenshot, and the same screen on December 18]({img}/goal.gif "Real screenshots of the app, cropped to the goal section.")

I make [Photosynthesis]({app}), an iPhone app that counts the minutes you spend in daylight. Your daily goal fills a small sun with twelve rays, and once you've been out long enough, it's full. Until this month it was called Sunny Sunflower. This is about the health claims it carried for most of a year, how they left the screen without leaving the app, and why that difference mattered.

## Seventeen tips

The app first went out on February 9. The commit that shipped it lists its features, and one of them is "a health tip system, seventeen scientific facts". A card on the main screen showed one at random.

Most of them were mild. Daylight helps your body make vitamin D. Morning light helps set your body clock. But seven of them had either a precise number or the name of an illness in them.

![Seven of the seventeen tips, the ones with a figure or an illness]({img}/tips.png "Shortened from the app's English text.")

Sunlight lowers cortisol by 25%. A desk by the window raises productivity by 15%. Sixty minutes of sun brings systolic blood pressure down 11%. Enough vitamin D cuts colds and flu by 40%. People with insomnia sleep 51 minutes longer. Sleep quality goes up 30%. Thirty minutes a day is effective for treating seasonal depression.

Nothing in the record says where each number came from. The tips had no sources of their own. In settings there was a separate list, "Health benefits of sunlight", with five rows from 10 minutes to 60, and a single line under it naming five sources at once, from a podcast to a university study, without saying which claim came from which.

The app measures how long you were outside. It has never measured anyone's cortisol.

## Off the screen

On July 2 the main screen got simpler. It had eleven sections, and it went down to six. The commit says the health tips, the sunrise and sunset times, the list of sessions and the weekly chart were handed over to the history tab.

The tips never arrived. Going back through the history, after July no screen in the app showed them. The list of seventeen tips was still in the code, along with a function to pick a random one, and nothing called it.

So the claims were gone from the screen, and I'd have told you they were gone from the app. They weren't. They were sitting in a file, and the next thing that happened to them was translation.

In October the app went from Korean to many languages. Translation in an iPhone app works from one catalog of every string the code contains, and the tips were in the code, so they were in the catalog. By December each tip, and each long sentence under it, had been translated into 25 languages. Nobody could see any of them.

![Where the health claims were, month by month]({img}/where.png "Solid: on screen or in the store. Dotted: in the code and the translations, not on any screen.")

The settings list was never hidden at all. "45 min - Best for depression" had been sitting in settings since February 9, in a section below the controls, under its line of sources.

## Back on the screen

On December 1 I redesigned the main screen and the settings. One change was the daily goal. Until then it was a slider with 24 stops, from 5 to 120 minutes. Twenty-four choices is a lot for a question most people answer once, so it became four: 15, 30, 45 and 60 minutes.

Four choices need four names. The comment I wrote above them that day says it plainly: attach the reason for picking each one, the health effect, directly to the choice. And a second comment says the wording reuses the translations from the health effects list.

That second comment is the practical reason. The health effects list already had rows for 15, 30, 45 and 60 minutes, already in 25 languages. Using them meant the new goal screen worked in every language on day one. So the reference list at the bottom of settings went away, and its rows became the four buttons at the top of the goal section, with the depression line on the third.

The same day, the claims went from something you could scroll past to something you had to read to pick a goal. Four builds went out with that screen, between December 3 and December 11, and on December 5 it went into a new set of store screenshots.

## December 18

On December 18 they all went, over two commits about half an hour apart.

The four goals now only describe a length of time. 15 minutes is Quick, a breath of fresh air on a busy day. 30 is Everyday. 45 is Relaxed. 60 is Plenty. The line naming five sources was replaced with one that says the app doesn't give medical advice and that you should talk to a doctor if you're worried about your health.

The comment above the goals changed too. It now says no illness, treatment or effect figure is written here, and it cites App Review Guideline 1.4.1, Apple's rule for health and medical apps that could give people inaccurate information.

Two notifications had carried the same kind of promise since February.

- "Just 15 minutes gets serotonin flowing" became "Even a short walk is a nice change of pace".
- "Today's minutes of sun will help you sleep better tonight" became "You got this many minutes of sun today".

And this time the seventeen tips, the function that picked one, and every translation of them were deleted, not just left unused. The commit calls it the health tip and advice code that wasn't used on any screen.

The second commit was the App Store keywords, the hidden words that help search find the app. Since October they had included words for depression and seasonal depression in several languages. In December "therapy" had joined them in English. Those came out of thirteen languages at once.

![Keywords removed on December 18 and the words that replaced them]({img}/keywords.png "From APPSTORE.md, the file the store listing is published from.")

The screenshot was retaken that afternoon, in all 25 languages.

## What the dotted line was

Judged by the main screen, the claims were gone in July. That was wrong twice. The settings list was still there. And the tips, which really were gone from every screen, were still in the code, still being translated, and still available to the next person who wanted ready-made wording.

That next person was me, in December, and the ready-made wording was the most convenient thing in the project, because it was already translated. Hiding a sentence keeps it cheap to bring back. Deleting it is the only version where it can't return by accident.

## What it says now

The app counts minutes in daylight and tells you how many. The goal is a length of time you pick. Sunlight still has the effects it has, and you'll find plenty written about them. You won't find any of it presented as a result from this app.

Counting, the daily goal, the minutes from your Apple Watch and your history are free in [Photosynthesis]({app}). Pick 15 minutes if your day is busy. It's called Quick now, and that's all it claims.
