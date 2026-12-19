---
title: The dashboard told me to go to Settings five times
description: My app asks one question, when can I quit. For three months the answer was the twelfth card on the dashboard, and the place to set it up was the tab nobody opens.
date: 2027-04-13
app: Toesagak
page: FireTracker
store: 6779654854
tag: firetracker
image: https://m1zz.github.io/FireTracker/img/en/og.jpg
---
Open my app between June and September and scroll. You pass the change since last week, goals by period, savings needed, passive income, the money that income needs, a year-end forecast, money you can spend, four number tiles, a question about paying off debt, your asset mix and a traffic light for your finances. Card twelve, at the very bottom, is the one that says how far you are from being able to quit.

That's the question the app is named after.

I make [Toesagak]({app}), an app for working out when you can afford to stop working. The name is Korean, roughly "looks like it's time to quit". You list what you own and what you owe, and it gives you a date. This is about its first screen: how it filled up, how the answer to its own question sank to the bottom, and what it took to bring it back up.

![Scrolling through twelve cards to reach goal progress, then the September version with it at the top]({img}/scroll.gif "Card order from the code. Before September you scrolled to the end. After, it was the first thing you saw.")

## A card for every idea

The dashboard filled up in the first week, one idea at a time. On June 4 it got a traffic light that rated your savings, passive income and debt in green, yellow and red. On June 7 a commit turned the weekly change into a chart, added goals by period with a line to retirement, and split goal progress out into a card of its own. That card was second from the top.

On June 11 a commit about something else entirely moved it to the bottom. The message is about making it easier to add assets: a short form, a collection of asset types, details you can split by holding. Near the end of the diff, the goal progress card is deleted from second place and added again after the traffic light. The message doesn't mention it. Two days later another card arrived, savings needed, and goal progress became number twelve.

It stayed there for three months.

![The dashboard's cards in order at four points in time]({img}/order.png)

Looking at the columns, I don't think any single card was a bad idea. Each one answers a reasonable question about money. The trouble is that they answer twelve different questions, and the app's question was one of them, in last place.

## Five ways to say "go to Settings"

The other half of the problem was where you set the goal.

To know when you can quit, the app needs to know what you're aiming for: how much you'll spend each month once you stop, how much you save now, how much income your assets bring in. All of that lived in Settings, next to things like the app lock and the display options.

The September commit that fixed this describes the situation plainly. Your goal isn't a preference, it says. It's the core input of the app, and it was in the tab you visit least, so the dashboard had to tell you to go and fill it in at Settings five times.

I went back and counted, and it's true. In the code just before that commit, five places on the dashboard send you to Settings. A tip card says to enter your age there to see goals by period. Under passive income, a line says to enter your yearly dividends roughly in Settings. Another line says you can change your target spending there. The strategy card says it can't work out a return until you enter dividends in Settings. The year-end forecast says to enter take-home pay and spending in Settings. The empty first screen, before you've added anything, makes it six.

Every one of those sentences is the app explaining a design problem to the person using it.

## Sorting by what you're trying to do

On September 11 I rebuilt the tabs. The commit has a heading that sums up the idea: not by kind of screen, but by what you're trying to do.

The answer to "when can I quit" had been spread over three places. Goal input was in Settings. Goals by period and savings needed were on the dashboard. The trend chart was in its own tab, and editing past records was a button in the asset tab's toolbar. All of that moved into one tab, called Journey: set your goal, see the path to it, see where you've been, fix a record.

The dashboard went from twelve cards to eight. Goal progress went to the top. The asset mix card went, because the asset tab shows the same chart with the same words. The comment I left above the new first card says it in one line: the answer to the question in the app's name comes first, where it used to be twelfth and you had to scroll to the end.

## The signs I left behind

Then I made the same mistake in a new way.

The goal fields left Settings that day. The sentences pointing to them didn't. Four of the five stayed on the dashboard, still telling you to go to Settings for your dividends, your target spending and your take-home pay. The first screen still said it too. If you followed them, you'd find the app lock, the display options and no goal fields at all.

![The five sentences, and what you found when you followed them]({img}/settings.png)

That lasted five weeks. On October 16 the release notes for 1.2.0 have a line that says every "enter it in Settings" hint was corrected, and that the goal is in Journey, under My goals. In the code, four of the sentences were deleted and one was rewritten to point to the right place.

It's a small thing, but it's the same shape as the original problem. The screens changed, and the words that explained the screens didn't. Moving the fields took one commit. Finding every place that talked about the fields took another five weeks.

## Four questions instead of a form

The October 16 commit did more than fix signs. It changed what you see first.

Until then, a new, empty dashboard asked you to add your assets. That's the slowest possible start: you open an app to find out when you can quit, and it hands you a form for your flat, your pension and your shares. The new start asks four things instead: how much you'll spend a month after you quit, your age, roughly what you're worth now, and how much you save a month. Then it shows you a month and a year. The rough figure goes in as a single asset with a name that tells you to delete it once you've entered things properly.

The top of the dashboard became a card called When can I quit?, with the month, how many years away it is, and your age then. The cards that most people don't need every day, like the money you'd need for your target income, the four number tiles and the debt question, went under a Show more button. And if you haven't set a goal yet, the app no longer shows its default goal as if it were yours.

Folding things away isn't a final answer either. A market mood card arrived on October 15 with a gauge, two stock indexes and a year of volatility history. By that evening it was cut down to the gauge and one line. After the branches were merged it ended up under Show more, and on November 23 I brought it back out and put it right under the sell rules, because it's the card for when to buy.

## Thirty-six things said twice

On November 29, in three commits over 47 minutes, I went through the whole app with one rule: on any screen, say each thing once.

![What was removed on November 29, sorted by screen]({img}/removed.png "Counted from the three commit messages, one item per line.")

The dashboard lost four number tiles at the bottom that repeated figures from the cards above. The traffic light stopped listing the good signals, which were the same numbers again in green, and now shows only the summary and anything that needs attention. The spendable money card left the dashboard, because the asset tab already has it. Subtitles that restated their titles went. In the asset tab, three lines of cash flow figures disappeared from the summary because the card right under it shows the same numbers. A calculator's tiles stopped repeating the headline above them.

None of these were bugs. Each line was true. The rule was the one in the commit titles: on one screen, the same thing is said once.

On December 3 the four questions became the first thing a new install shows: a short introduction, two pages of questions and then your date, with your answers saved as your first data.

## The first card now

![The When can I quit card at the top of the dashboard]({img}/app.png "The dashboard today, using the app's sample data.")

Today the dashboard opens with the date, how long until then, and your age at that point, with the amount still to go and how much of your goal you've reached right under it. Tap My Goals and you're in the place where the goal lives. Below that come your sell rules, the market mood, what changed this week, two ways to bring the date closer and your passive income. The rest is under Show more, and none of it tells you to go to Settings.

If you install [Toesagak]({app}) today, you'll get four questions before you see a single card. The first is how much you'll spend each month once you've quit. The goal the date is measured against is worked out from that one number.
