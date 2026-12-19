---
title: Two screens, two different numbers
description: My leave tracker showed one count on Home and another in the history, under the same label. The tests I wrote agreed with both of them.
date: 2026-12-22
app: Goldweek
page: Goldweek
store: 6755983135
tag: goldweek
image: https://m1zz.github.io/Goldweek/img/en/og.jpg
---
Say you get 15 days off a year. By the middle of August you've had three days in March, a half day in May, two sick days and a three-day business trip. How many days have you used?

Until August 16, my app had two answers. Home said 3.5. One tap away, in the leave history, it said 8.5. Both numbers had the same word over them: Used.

I make [Goldweek]({app}), an iPhone app that finds where a day of leave will stretch a public holiday the furthest. To do that it has to know how many days you've got left, so it also keeps count. Counting is the dull half of the app. It's also the half where being wrong costs somebody a holiday.

![The same four leaves entered one by one, with Home and Leave History drifting apart]({img}/two-screens.gif "An illustration. The numbers come from the rules both screens used until August 15, copied into a small script and run on a made-up year.")

## Both of them could count

Neither screen had its arithmetic wrong. They were answering different questions.

Home was counting what had been taken out of your 15 days. A sick day doesn't come out of them, and a business trip certainly doesn't. Three days and a half day make 3.5.

The history was counting the days you weren't at your desk. Everything on the list went in, whatever kind it was. That's 8.5.

You could want to know either. But if you're standing in front of the history with 15 days in your head, you take 8.5 away from 15 and plan the rest of your year around 6.5. The real answer is 11.5. Five days have gone missing, and the app never told you they were a different sort of day.

## The fix that caused it

What bothers me most is that the history hadn't always done this. I changed it on purpose, on May 3, and I called it a bug fix.

Before that day, the history left out anything that didn't come off your allowance. That gave it a strange face. Suppose the only thing you'd recorded was one sick day. The card at the top said zero days, and right beside it, one entry. Zero days and one entry can't both be right, or at least they don't look it.

So I made the history add up every kind of leave. The sick day became one day, the card stopped contradicting itself, and I wrote a comment above the code to say that this was intended.

![What each version of the history showed for three different people, next to Home]({img}/history.png "The old rules and the current one, run on the same records.")

Look at the middle row. I fixed the card by making it disagree with Home. The contradiction hadn't gone away. It had moved from inside one screen to the gap between two, where it's much harder to see, because nobody looks at both at once.

There was another way out that I didn't notice until August. The zero was right. It was the "one entry" that was counting something else.

## Twenty-eight tests, all green

The same commit came with 28 tests for the leave counting. Checking numbers by hand across several screens is tedious, and this is what tests are for. I ran them, they passed, and I trusted them.

A test is a small program that runs your code on a known case and complains if the answer is off. Mine didn't quite do that. The sums lived inside the screens, where a test can't easily reach them, so I had copied each screen's sum into the test file and tested the copies.

One of those tests took a day of annual leave, a sick day and a day in lieu, and checked the result from each side: 1 for Home, 3 for the history. Then it checked that the history was the larger of the two. It even had that in its name.

![Where the tests got their numbers before and after August 16]({img}/tests.png "Before, the tests looked at copies. Now the screens and the tests use the same code.")

So I had two screens telling people different things, and a test whose job was to make sure they kept doing it. For three and a half months, anyone who tidied up the history would have been stopped by a red light.

The tests did exactly what I'd asked. I'd asked them whether the code still behaved the way it did on the day I wrote them. I never asked whether the same word meant the same thing in both places.

## Six copies of one sum

When I finally went looking, on the night of August 16, the sum wasn't in two places. It was in six. Home had one, the history had one, and so did Settings, the page where you add a leave, the page where you edit one, and the suggestions.

Copies drift. In May I had taught Home, Settings and the widget to look only at the current year, because last year's days have nothing to do with what's left in this one. I hadn't taught the page for adding a leave.

![Days left according to Home, Settings and the Add leave page]({img}/copies.png "The rules from the August 15 code, run on one set of made-up records that includes a previous year.")

With ten days recorded last year, Home would tell you that you had 9.5 days left. Then you'd go to book one of them, and the page for booking would say you didn't have enough. That isn't a difference of opinion about sick days. It's a locked door.

## One place, and a definition

The repair was to give the sum a home of its own. There's now one file that works out how many days you've used and how many are left, and those six places ask it. They aren't supposed to add anything up themselves.

Moving the code was quick. Writing down what the words mean took more care, and that part sits at the top of the file. A leave belongs to the year it starts in. It counts as used if you've marked it used, or if it was planned and the date has gone by. A cancelled one counts nowhere. And any number shown next to your yearly total has to be days that come out of that total.

The other number wasn't a bad number, so it has its own name in there now. It answers "how many days was I away", and it's kept well apart from "how many have I used". The entry count beside the total follows the total's rule, too. If the days leave out your sick leave, so does the count. That settles the zero and the one.

A quarter of an hour later I threw out the copies in the tests. They call the same file as the screens now. The test that insisted on the history being larger says the opposite today: the two must be equal.

## Twenty-six minutes

I'd like to say that was the end of it.

Some companies give you extra days, for working a holiday, say, and those often expire. Home had been careful about that and ignored the expired ones. When I moved its sum into the new file I wrote a shorter version, extra days given minus extra days used, and the expired ones came back to life on Home. Settings still had its own careful rule for this, so for a moment the two disagreed again.

It took me 26 minutes from the first commit to the one that put it right. Before, I'd needed three and a half months to find a difference like that. I'd have found this one slowly as well if there had still been six places to compare.

## Everyone agrees, and everyone is wrong

There was one more mistake in the counting, and this time every screen had it.

If you booked Friday to Monday, Goldweek took four days from your allowance. It was counting squares on the calendar. At most jobs that's two days of leave and a weekend you already had.

![Friday to Monday counted as four days before September 29 and two days after]({img}/weekend.png "Public holidays are skipped in the same way.")

All the screens agreed on four. Getting them to agree was never going to turn up something like this, because agreeing only means they've read the same definition. Somebody still has to check the definition against a real week off.

But the repair was a different kind of job. On September 29 I changed what a day of leave is, and that day the totals on Home, in the history and on the widget moved together, along with the pages for adding and editing. Leaves saved earlier from a suggestion, weekend included, were split up into the working days they should have been.

Since then the rules have become much fussier. Your leave year can begin on the day you were hired, even if that's the 21st of March. Days can carry over from last year and expire in spring. Some people earn a few hours with every payday. I've added each of those to that file, under the same list of definitions, and I wouldn't have wanted to add any of them six times.

![Goldweek today: the home card and next January's calendar]({img}/app.png "Today's app with sample records. Used, planned and left sit under one bar.")

## The word on top

I used to think of this as a problem with numbers. The sums were right all along, though. What I'd got wrong was the label. I had put one word over two things, and then, each time somebody might have been confused, I'd adjusted the number instead of reading the word.

On the history page now, Used is the number from Home. If you want the sick days and the business trips, they're one tap further in, listed by kind, each under its own name.

[Goldweek is free to download]({app}), and keeping track of your leave doesn't cost anything. In our made-up year, it says 3.5 wherever you look, and the other five days are still there, called what they were.
