---
title: I put the paywall in front of the only people who would pay
description: For six months my timer charged by the bell. I changed the number four times before I saw that the bells were the wrong thing to count.
date: 2027-04-26
app: Rereminder
page: Rereminder
store: 6752551268
tag: rereminder
image: https://m1zz.github.io/Rereminder/img/en/og.jpg
---
You're giving a thirty-minute talk tomorrow. You'd like your phone to nudge you at ten minutes to go, again at five, and once more at one. In March, in my timer app, the first of those bells cost nothing. When you tapped to add the second, a screen came up asking for money.

Someone else had the same app open that day, running 25 minutes of work with one bell near the end. They never met that screen, that day or any other.

The app is [Rereminder]({app}), a timer that rings before the end as well as at the end. This is about how I charged for it. I tried five rules in six months, and the first four were the same mistake with a different number in it.

![The same two timers set up under five versions of the rules]({img}/wall.gif "A pomodoro and a talk, under each rule the app has had. The outcomes come from running the rules, which I copied out of each version of the code.")

## Charging by the bell

Purchases arrived on February 21. The free version allowed two bells before the end, and Pro allowed as many as you wanted. Pro also had custom alert messages and label colours, which are the sort of thing an app locks when it doesn't yet know what it's selling.

Nine days later I decided the free version was too generous. The note on that change says that people weren't buying because free already covered them, and that the app should lock things that change how you use it. So presentation mode and overtime tracking moved to Pro, the messages and colours became free, and the bell limit went from two to one.

The logic of that last part is easy to follow. The app is about getting more than one warning, so one warning is free and the rest is the product.

![The free bell limit from February to August]({img}/limits.png "Dates are from the commit log.")

## Five more tries

In May I softened it by giving the extra bells a trial. You could start five timers with more bells than the limit. After that a paywall appeared with a second button on it, "Try 5 more times". After ten there was only the price.

It was still a count. I'd added a second count on top of the first.

## A number that would have fooled me

On August 22 I sat down to decide the limit properly, and found I had nothing to decide it with.

The app counts, without knowing who you are, how many bells people set. The obvious thing was to look at that for free users and see what they wanted. Then I noticed what the figure would say. Free users were capped at one bell, so a chart of free users would show nearly everybody on one bell. I would have read that as proof that one is plenty. It would have been a chart of my own rule.

The only people whose bell counts weren't squeezed by the limit were the ones who had already paid. So I split the figure by plan, and wrote the test down beside it: if paying users mostly set far more bells than the limit, the limit can go up and there's still something to sell.

Eleven minutes later I raised the limit back to two. The reasoning in that commit is the closest I'd come so far to the real problem. With one bell, the sentence "it warns you several times" isn't true. One warning before the end is something the clock app already does. People were meeting the wall before they'd had the thing the app is for.

I added one more softener that day. If you hit the limit, the app let you through once a day and told you it would be Pro next time. I noted that the only way to judge the idea was whether people who got that pass paid later.

It was in the code for eight days.

## Who was at the wall

On August 30 I stopped adjusting the number and looked at who it stopped.

![When each kind of user first sees the paywall, under five rule versions]({img}/who.png "Bells per timer down the side, rule versions across the top.")

Read the bottom row. Someone who needs three bells is dividing time into parts. That's a person giving a talk, teaching a class or running a workshop, and under every rule from February to May they reached the paywall on the first day or the sixth. Now read the top row. Someone who needs one bell never reached it at all.

Under the two-bell rules the pomodoro user and the person timing a meeting both passed through untouched. In the spring, under the one-bell rule, everyone who wanted a second warning was stopped, which is everyone who had installed the app for its actual purpose.

I'd had it the wrong way round. The people most likely to pay for a talk timer are the ones who give talks, and they were the ones I turned away before the app had done anything for them. The people who would never need to pay were the only ones getting the full experience. And what they were getting, with one bell, was close to the timer already on their phone.

Nobody pays for an app they've stopped opening. The wall stood right where the reason to keep opening it was.

## Selling a different thing

So the bells became free, all of them. The limit, the trial on it and the once-a-day pass were deleted the same afternoon.

That left the question of what Pro was. Forty-five minutes later I had one sentence for it, and it went on the paywall as the headline.

![What the paywall said and sold in March and at the end of August]({img}/sold.png)

The idea was that a presenter's real work is in the setup. You work out your sections and your bells once, and you want them back next week. So saving and loading templates became the paid part, along with getting your last setup back on the dial when you reopen the app. Session mode sat in the same purchase, where each section has a name and your notes. I renamed that from presentation mode, because a Pilates teacher doesn't read "presentation" as meaning them.

Two things I left free on purpose. The watch and Mac apps stayed free, since a timer buzzing on a teacher's wrist in the middle of a class is the only advertising this app gets. And the app kept quietly storing a free user's last setup even though it wouldn't show it to them, so that it would be there the moment they paid.

## What the change took from people

I had moved the wall, and I hadn't thought about the people who were already inside the old one.

Before August 30, free users could save three templates and their dial came back the way they'd left it. After it, both were Pro. They gained unlimited bells and lost two things they had been using, and the app told them nothing. People who had bought Pro earlier got a screen explaining what was changing for them. The free users were the only group who didn't get one.

On September 17 I wrote that screen. It lists what you gained, what moved to Pro, what stayed and why, in that order. My notes from that day say that explaining without giving anything back reads as "you've lost this, please pay". So templates made before the change load for free again. On the same day I gave the app a budget for mentioning Pro at all: three times per install, once per place, and never twice within three days.

## Asking later

The last move, on November 1, was about when to ask.

An install now gets everything, with no walls and no mention of Pro, until it reaches a threshold. I wrote the threshold carefully, because I'd been here before. If it counted timers, someone doing four pomodoros a day would reach it in days, and a teacher with three classes a week would reach it last. That's the August mistake again. So it counts different days on which you finished a timer, fourteen of them, or five finished sessions, whichever comes first.

![When a pomodoro user and a teacher reach the first mention of paying]({img}/days.png "Worked out from the two thresholds in the code. The top half is the version I didn't build.")

After the threshold, the free app is wider than it was in September. Your last setup comes back. Saved templates load. Overtime is free. You can save three new templates, and you see the last thirty days of history along with everything from before the threshold. The paid plans are for what piles up, which is unlimited templates and full history, and for session mode, which you can run five times first and five more if you ask.

So "the app remembers your setups" lasted about two months as the thing behind the wall. I don't mind that. It was the first sentence that described what a presenter would pay for, and moving half of it to free was a much smaller step than finding it.

![Setting three bells, session mode, and a session running]({img}/app.png "Rereminder today. The left screen is the one that used to stop at one bell.")

## What I can't tell you

Whether it worked. I'm not going to print sales figures, and without them all I could say is "better" or "worse". I'd rather say nothing than that.

I can tell you what I'd check first next time, before touching any number. I'd take two real people, one who uses the app for what it's for and one who uses it like the timer they already own. Then I'd walk both through the rules by hand and see which one gets stopped. I changed the number four times before I did that.

[Rereminder]({app}) is free to download, and so is every bell you add to it. Where the limit used to be in the code there's now a comment, telling whoever reads it not to bring it back.
