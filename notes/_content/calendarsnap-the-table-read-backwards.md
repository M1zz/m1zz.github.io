---
title: Arabic reads the table from the other side
description: Adding Arabic to a calendar app meant digits, date order, a second calendar, and tables that run right to left. It also turned up a bug that had nothing to do with Arabic.
date: 2027-04-02
app: Kids Schedule
page: CalendarSnap
store: 6789881830
tag: calendarsnap
image: https://m1zz.github.io/CalendarSnap/img/en/og.jpg
---
On an Arabic school notice, ١٢/٧ means the twelfth of July. Before November 22, my app would have read it as nothing at all. Teach it the digits and it reads the seventh of December. Teach it the order too and it lands on the right day, in a calendar that many Arabic-speaking phones don't use by default.

I make [Kids Schedule]({app}). You photograph the monthly calendar or a notice that comes home from daycare or school, and the app reads the dates and turns them into a schedule with reminders. It started in Korean. On October 22 it gained twenty-three more languages in one day, and every one of those commits has the same shape: app translation, store text, release notes.

Arabic was added on the morning of November 22, and its commits have a different shape. They touch the photo reader, the date parser, the month grid, the widget and the way the app picks a calendar. Translation is one line out of seven in the first commit. This is about the other six, and about a bug the work turned up in a place I hadn't been looking.

## Digits that weren't numbers

Arabic has its own digits. ١٢ is twelve. Phones in several Arabic-speaking countries show them by default, and a notice can be written with them.

The app's date reader looks for patterns like "number, slash, number". I checked what the old code would do with ١٢/٧. The pattern matches, because to the pattern a digit is a digit. Then the code turns the matched text into a number, and that step only understands 0 to 9. It gets nothing back, so there is no date. The line falls through to Apple's own date finder, which also finds nothing.

The fix is small. Every line the photo reader returns, and every text message pasted in, now goes through a step that swaps Arabic digits for 0 to 9 before anything else looks at it. When the app is in Arabic it also asks the photo reader to read Arabic, if the phone's version of iOS can. Until then it had only ever asked for Korean and English.

## Day first

Once ١٢/٧ becomes 12/7, the old reader makes the next mistake. In Korea a date written with a slash is month first, so 12/7 is the seventh of December. Arabic notices put the day first. In Arabic the app now reads 12/7 as the twelfth of July.

![One date read in three steps, with what the old code would have done at each]({img}/date.png "The Saudi calendar date was worked out on a Mac for July 12, 2026.")

That's the second step in the picture. The third took longer to understand.

## A calendar the phone doesn't use

A phone set to Saudi Arabia uses the Islamic calendar by default, with Arabic digits. I checked on a Mac: for that region the system's calendar is the Umm al-Qura calendar. In it, July 12, 2026 is the 27th of Muharram, 1448.

Kids Schedule does its own date arithmetic everywhere. It works out which day of the week the first of the month falls on, how many days the month has, what "this Friday" means in a pasted message. If all of that followed the phone, the month grid on screen would be an Islamic month, while every event read from a notice would carry a Gregorian date. And one screen could mix ١٢ and 12.

So when the app runs in Arabic, it uses the Gregorian calendar and the digits 0 to 9 for everything it shows and counts. The comment above that code gives the reason. Daycare and school notices come with Gregorian dates, and the photo reader works out Gregorian years, months and days. Every other language still follows the phone, so a Thai phone that counts years in the Buddhist era keeps doing that.

The weekend moved too. The month grid colours Sunday red and Saturday blue, the Korean way. In Arabic it's Friday red and Saturday blue, the weekend in the Gulf states. The arrows for last month and next month now point along the direction of reading, so "back" faces right.

![The app in Arabic, the scan screen and the calendar]({img}/app.png "From the store screenshots. The week runs from the right, and Friday is red.")

## The table from the other side

Notices about outings often come as a table: date, place, class. The photo reader doesn't hand back a table. It hands back pieces of text, each with a box around where it was on the page. The app gathers the pieces that sit at the same height into one row and joins them in order from left to right, so the date comes first and the place and class follow.

In an Arabic table the date column is on the right. Joined left to right, the row came out backwards: class, place, date.

![One row of an Arabic table joined in the old order and the new]({img}/order.png "The rule from the code, run on one row. The labels are translated so they can be read here.")

The rule now is that if any piece in a row has Arabic letters, the row is joined from the right edge. That's fourteen minutes after the first commit, and the same commit also fixed some punctuation. The settings screen names the calendars it adds, in curly quotes like ‘this’. In a right-to-left sentence those quotes paired up wrongly on screen, so in Arabic the names go in «guillemets», which Arabic uses, and lists are separated with the Arabic comma ، instead of ours.

## The bug that wasn't Arabic

The first commit has one line in it that isn't about Arabic at all. "The month calendar and weekday header follow the phone's first day of the week. Only the week view did, so in regions where the week starts on Monday the weekdays were one column off."

Here's what that means. The calendar tab can fold into a single week and open out into a month. Since August it opens folded, so the week row is the first thing you see. The row of weekday letters above it always started on Sunday. The month grid started on Sunday too, so the open month was fine. But the folded week asked the phone where a week begins, and in Germany, France or the UK the phone says Monday.

![The month folding into a week, before and after the fix]({img}/fold.gif "The old rules run for November 2026 on a phone whose week starts on Monday.")

So on those phones the first screen of the calendar put Monday under S, Wednesday under T, and the red Sunday under the blue Saturday letter. Korean phones start the week on Sunday, so in Korea none of this could show up, and until late October the app was only in Korean. The first version in other languages went out on October 26. The fix went out on November 22 in version 1.0.8. For about four weeks, anyone whose phone starts the week on Monday saw every day in the folded week under the wrong letter.

I would not have found it without Arabic. To get Friday red I had to stop assuming which column was Sunday, and the moment the header was built from the phone's first weekday, the week and the month disagreed in a way they never could in Korean.

The release note for 1.0.8 says "Weeks start on the day you chose." It's true. It's also the gentlest possible way to describe a calendar that had been putting days under the wrong letters.

## What I can say about it now

Everything above is in the code and the commits from that one morning. The examples I've drawn here are made up to match the rules. What the app does with a real Arabic notice, photographed at an angle on a kitchen table, I can only find out from real photos, the way everything else about reading pictures in this app was found out.

The folded week is the part I'm sure of. If your phone starts the week on Monday, open the calendar tab in [Kids Schedule]({app}) and the 18th of November will be under W, where it belongs.
