---
title: Four days off for Chuseok, and the app said you hadn't rested
description: I built a reminder that works out when you're due a break. For three and a half months it only believed in rest that came with a leave form.
date: 2027-04-22
app: Goldweek
page: Goldweek
store: 6755983135
tag: goldweek
image: https://m1zz.github.io/Goldweek/img/en/og.jpg
---
Korea had a generous autumn in 2026. The Chuseok holiday began on a Thursday, so with the weekend it made four days off in a row. A week later a holiday on a Saturday pushed its day off to the Monday, and four days after that came another Friday holiday. That's ten days away from work inside three weeks, without anyone spending a day of leave.

Take someone whose last booked leave was two days at the end of August. On the Tuesday after all of that, the rule my app had used since June would have told them it was 46 days since their last rest, and put them in its most serious band.

I make [Goldweek]({app}), an iPhone app that keeps count of your leave and finds the days that join a holiday to a weekend. It also tries to notice when you've gone too long without a break. This is about what that second part thought a break was.

![A strip of calendar from September 21 to October 13 with two counters, one climbing to 46 and one falling back to zero at each holiday]({img}/count.gif "The same three weeks counted by the old rule and by the current one.")

## One evening in June

The log for June 20 has four commits between 7:04 and 7:27 in the evening, and together they are the whole feature.

The idea came from two things I'd read about holidays. One was that the lift you get from time off fades within about a month of going back. The other was that short breaks every couple of months do more for people than one long holiday a year. I'm not the person to argue either of them, and the app doesn't diagnose anything. I used them as two numbers, 30 and 60.

From those I built three sums. The first is a reserve: every past break tops it up, a longer one more than a shorter one, and it drains to nothing over 30 days. The second is your own rhythm, the usual gap between your breaks, with 60 days standing in until you have a few on record. The third runs the first two forward to find the date you'd cross into the worst band if nothing changed.

By 7:12 the home screen had a gauge for the reserve and a line that named the date. By 7:27 the app could send an alert on a bad day and offer the nearest cheap long weekend along with it.

![Six commits from the evening of June 20, the first four adding and the last two removing]({img}/evening.png "Times are from the commits. The last entry is just after midnight.")

Then look at the bottom of that list. At 11:40 the gauge and the forecast line came off the home screen, and the forecast became a dotted ring around a week on the calendar with a card above it to explain. Forty-seven minutes later the card went too. My note for that commit says to keep only the light mark. A fuel gauge for a person had lasted four and a half hours.

What stayed was the arithmetic underneath, and I hadn't looked hard at what I was feeding it.

## Rest that came with a form

The engine works on a list of breaks. Where the list came from is one short function, and its comment says what counted: leave that comes out of your allowance, and business trips, because a trip takes you out of your routine.

Public holidays weren't on the list. Neither was the weekend next to your leave. Two days off on a Thursday and Friday went in as two days, and the app considered you back at work on Saturday.

The eleven tests I wrote that evening all passed, and they were never going to catch it. Each one handed the engine a list of breaks I'd typed out by hand. They checked that the sums were right for a given list. None of them asked who was making the list.

So the reminder could only see rest you'd applied for. In an app whose whole job is public holidays, that's a strange idea of rest, and it sat there for 109 days.

## Days you were really off

The fix is dated October 7, and its note says it plainly: the app only counted leave records, so someone who'd rested through a holiday break was told they hadn't rested in a long time.

Now a break is a run of days you were really away. The app starts from two kinds of anchor, a leave you took and a public holiday that lands on a working day, and from each one it walks outwards through whatever days off are attached. A holiday on a Friday becomes three days. A week of leave from Monday to Friday becomes nine.

There are two things it leaves out on purpose. An ordinary weekend with nothing attached isn't a break, because if every weekend counted, nobody would ever be due one and the reminder would never speak. And a holiday that falls on a Saturday isn't an anchor, since you'd have had that Saturday anyway.

![Two score bars for October 13, one at 0.71 in the strongest band and one at zero]({img}/verdict.png "The person from the top of this article, scored by both rules.")

The word on the home card changed that day too, in four languages. It had said "leave". It says "rest" now, which is what I'd meant all along.

There was a second group the old rule was worse to. If you'd never entered any leave at all, the app had no breaks to work with, so it told you there was no rest on record and scored you higher than the person above. One of the tests from October 7 is for that person. With an empty history, on October 13, the answer has to be two days.

## A business trip is not a break

That fixed the rest the app couldn't see. In December someone wrote to say the date of their last break was wrong, and this time the app was seeing rest that wasn't there.

Go back to the comment from June. Business trips counted, on purpose. I'd reasoned that a trip breaks your routine, and I still think that's true. It also isn't rest, as anybody who has come home from one knows. Meanwhile a day off in lieu, which is about as pure as rest gets, didn't count, because it doesn't come out of your allowance. And once leave by the hour existed, two hours off for an appointment reset the clock like a week at the beach.

![A table of ten kinds of day and whether each counted as rest in June, October and December]({img}/kinds.png "Three versions of the same list.")

I'd been using "does it use up leave" as a stand-in for "did you rest", and the two only agree by coincidence.

Since December 16 the app asks. Every leave has a switch that says whether you took it to rest. It starts in a sensible position: on for annual leave, half days, days in lieu and special leave, off for sick leave, official leave, business trips and leave by the hour. Then you can change it, in either direction. A day of annual leave spent waiting in for a plumber can be marked as not rest. Sick leave that turned into three quiet days can be marked as rest. One of the new tests books an errand day in November and checks that the count still runs from the Hangul Day weekend.

## The number in the alert

The same message turned up a fault in the alert itself.

![Two alert drawings, the earlier one saying 36 days and the later one saying 37 with the date of the last break]({img}/alert.png "Monday is November 16 here, and the last break ended on October 11.")

The old alert was written the moment you opened the app and set to ring at ten the next morning. So the number in it was already a day old when it arrived. Worse, once it was set, the app treated it as sent and wouldn't touch it again for a week. If you opened the app, saw the warning and booked a day off there and then, the alert still rang in the morning to say you hadn't rested.

Now the pending alert is thrown away and rebuilt every time you open the app and every time a leave changes. The count is done for the minute it will ring. And under the title there's a line with the date of your last break, so that if you think the number is wrong, you can see which day it's counting from and tell me.

## What's left on the screen

The reminder is quieter than it was on the evening I built it. The calendar still draws the dotted ring around the week it's worried about. The chart of your pace only appears on the home screen when there's a warning to give, and you can fold it away for a week. The alert has a switch in Settings.

![Goldweek's calendar today, with a legend that includes holidays, leave, weekends and the dotted ring]({img}/app.png "The ring is the last item in the legend.")

I spent that June evening on the sums, the fade and the forecast. The part that was wrong for three and a half months was the list they were given. Even after October it was still wrong in the other direction, and it took somebody's message in December to show me that.

[Goldweek is free to download]({app}), and so are keeping track of your leave and the switch that says a day was for rest. If the date under the alert isn't the last time you rested, the switch is on that leave's page.
