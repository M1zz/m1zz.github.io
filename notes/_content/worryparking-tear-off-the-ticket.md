---
title: Parking a worry
description: My app asked people to put a worry away until six o'clock, and gave the reason in one line of small print. The next day I rewrote the first five minutes.
date: 2027-01-27
app: Worry Parking
page: WorryParking
store: 6813391278
tag: worryparking
image: https://m1zz.github.io/WorryParking/img/en/og.jpg
---
Put your thumb at the left end of the dotted line and drag. The paper opens behind the scissors, the stub starts to hang, and there's a small tick under your thumb at every tenth of the way. Stop at sixty percent and lift your thumb, and the ticket closes up again as if nothing had happened. You have to mean it.

![A ticket torn to sixty percent closes up, then one torn past eighty-five percent comes off]({img}/tear.gif "Drawn with the app's own rules for where a tear starts, where it holds and where it doesn't.")

What you've torn off is a worry. It's parked now, and it comes back at six.

[Worry Parking]({app}) is an iPhone app for the thoughts that go round and round. You write one down, say how loud it is from one to five, and park it. Until your daily Worry Time the text is blurred on its ticket, and the reminder only says which parking space is ready, never what's in it. Then you give it fifteen minutes, answer whether the thing you feared really happened, and let it go, turn it into a next step, or park it again.

Tearing wasn't in the first version. Neither was any real answer to the first question a person might ask, which is why on earth this would help.

## One line of small print

The first commit is from September 18, a little after three in the afternoon. When you opened the app for the first time you got three pages. The first said hello. The second was called "How it works" and had three numbered steps: write it down, park it, go to the exit gate. The third asked what time you'd like to do your worrying.

At the bottom of the second page there was one more line, smaller than the rest. "Based on worry postponement, a technique from cognitive behavioral therapy (CBT)."

That was the whole explanation. The page told you what to do, three times over, and said nothing about why. For a timer that would be fine. Here, the app was asking somebody to take the thing that was bothering them most, type it into a phone, and then not look at it until tomorrow evening. "It's a technique" is a thin reason to do that.

Eleven minutes later I added an example. It followed one worry through the app: "What if I blank during tomorrow's presentation and everyone decides I'm not good enough?" It's parked at 11:40 at night with a loudness of four. It comes out at six the next evening, and by then it's a one. The pages moved along by themselves every four seconds.

The example is still there, and it does explain the steps. But look at what it shows. A made-up worry goes from four to one because I typed a four and then a one. You sit and watch it happen to somebody else.

## Three reasons, with names on them

The following evening, September 19, the three numbered steps came out and a page called "Why it works" went in.

![The first version's three steps with one small line at the bottom, beside the three reasons that replaced them]({img}/pages.png "Redrawn from the app's code, with the wording shortened. The yellow outline is mine.")

It gives three reasons, and each one comes with the research it leans on.

The first is about having a set time. Worries turn up in bed, in the shower, on the way home. The idea is that if worrying has its own slot, the rest of the day stops being for it. Psychologists call this stimulus control. In the studies the app cites, people who moved their worrying into a short daily period spent less time worrying, and reported less anxiety and fewer sleep problems.

The second is about writing. The studies here found that making a concrete plan kept unfinished tasks from barging into people's thoughts, and that five minutes of writing before bed helped people fall asleep faster.

The third is the one that explains the exit gate. When people with chronic worry kept track of what they worried about, 91 percent of it didn't come true. So the app asks you each time, and keeps count.

Under the cards you can open the list of papers, six of them, from 1983 to 2020. Under that is a sentence that keeps the papers in their place: research describes average effects, results differ from person to person, and this is a self-help tool, not a medical device or a treatment.

An average is a strange thing to hand to one person with one worry, though. You can believe every paper on the list and still have no idea whether it'll do anything for you. So the same commit added a second thing.

## Now do one of yours

After the explanation, the app now says "Try it now" and asks for one worry that's on your mind. A real one. It isn't a demo that gets thrown away when the introduction ends. It goes into the first parking space and comes back at your Worry Time like any other.

You say how loud it is. You park it. Then the app says, "Take one slow breath. There's nothing to do about it right now." For about two seconds it doesn't ask you anything, and the Next button stays faded. Only then does the question appear: now that it's parked, how loud is it?

The answer starts out on whatever number you picked before. If you don't touch it, you've said that nothing changed. I could've started it one lower, and a lot of people would've been told they felt better.

Then it asks how that felt, and there are three answers.

![Three answers, a little lighter, about the same, on my mind more, each with its own reply]({img}/answers.png "The app's own replies, shortened.")

Two of the three mean the app hasn't helped, at least not yet, and it has to be able to hear that. If it's about the same, you're told that's normal, and that the effect usually builds over days rather than minutes. If the worry got bigger, the app says that can happen when you look straight at one, and that you don't have to solve it now. No answer gets you a cheerful screen that ignores what you just said.

The question comes back once more, after the first worry has left through the exit gate. If it bothered you more while it was parked, that reply ends by saying that if worry is getting in the way of your days, talking to a professional can really help. Your answers show up later in the log under "Your experience". By then the average from the papers has some company.

One small thing had to move to make room. The app needs permission to send reminders, and if the trial had asked for it, a system box would have dropped on top of somebody's slow breath. The request now sits on the page where you choose your time, before the trial begins.

You can also skip all of it. There's a "Skip for now" under the button. Not everyone has a worry ready on demand, or wants to type one into an app they met three minutes ago.

## A dotted line that did nothing

In that version you parked a worry by tapping a yellow button that said "Park it".

It worked the way buttons do. Meanwhile the app had been talking about tickets from the first day. It drew them on cream paper with a dotted line and a notch at each end, and the dotted line didn't do anything. Late on September 23 the button went away, and the line became the way you park.

A tear needed more rules than I'd have guessed from tearing paper. It has to start in the left third or so of the ticket, so that a stray swipe across the middle does nothing. It only runs forward: pull your thumb back and the paper doesn't mend under it. Let go before 85 percent and it springs shut. Get to 98 and it comes off without waiting for you to let go.

There's a cost, and it's that a drag is harder than a tap. For someone using VoiceOver, the whole ticket acts as one button, and activating it tears it. With Reduce Motion turned on, the stub fades instead of falling.

In the introduction, the tear got a page to itself, between writing the worry and breathing out. Your own sentence is printed on the ticket while you're still holding it. There's a button underneath to go back and change the words. Once it's off, the sentence blurs.

![The parked ticket with its text blurred, the exit gate at Worry Time, and the log of what really happened]({img}/app.png "The app's own screens, filled with sample worries.")

## What it can honestly promise

Since then the app has learned about two dozen languages, and you can now say a worry to your watch. The first few minutes still go in the order they settled into that week: why it might work, an example, your time, then one worry of your own and a ticket to tear.

Each page does a job the others can't. The papers can tell you what happened to other people on average. The example tells you where the buttons are. Neither can tell you how loud your own worry will be at six o'clock, and the app doesn't pretend to know. It asks you before, it asks you after, and it writes down both.

[Worry Parking]({app}) is on the App Store. If what's circling is heavier than a parking space can hold, please take it to a person first.
