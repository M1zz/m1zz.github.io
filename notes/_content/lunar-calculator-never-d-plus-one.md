---
title: Why a birthday should never say D+1
description: A birthday that has passed isn't over, it's next year's. Getting a countdown app to believe that took one wrong number, one skipped January and four months.
date: 2027-05-03
app: Lunar Calculator
page: DDayCounter
store: 6819750108
tag: lunarcalculator
image: https://m1zz.github.io/DDayCounter/img/en/og.jpg
---
Take someone born on October 5, 1960. Ask the first lunar version of my app, on September 26, 2026, how long until their birthday. It answers D+24,097.

That's a correct count of the days since 1960. It's also no use to anyone who needs to buy a cake.

In Korea we count towards a date with a D. D-30 means thirty days to go, D-DAY is the day itself, and D+1 is the day after. [Lunar Calculator]({app}) is a small app that does this counting for dates on the lunar calendar, where many Korean families keep their parents' birthdays and the memorial days of relatives who have died. You enter the lunar date once, and the app works out when it falls.

![The day after a birthday, in the July version and the current one]({img}/after.gif "The same birthday run through two versions of the app's own date code. The dates on top are the only thing that changes.")

D+1 is fine for an exam. The exam happened, and you may want to know how long ago. A birthday is different, because it comes back. The morning after, the useful number is 354.

This is about how long it took the app to stick to that.

## A date that won't stay put

The first commit, on the afternoon of July 21, was an ordinary countdown app. The lunar calendar went in the same night, a few minutes before midnight.

A lunar month follows the moon, so twelve of them come up about eleven days short of a solar year. Every two or three years an extra month goes in to catch up. The result is that a lunar date wanders.

![Where the 15th day of the 8th lunar month falls from 2020 to 2035]({img}/wander.png "Sixteen years of one lunar date, worked out by the app. The earliest is September 8 and the latest is October 6.")

Being born on lunar 8/15 means your birthday is September 25 this year and September 15 next year. Nobody can do that in their head, which is the whole reason to have an app.

So what do you save? I didn't save "8/15". I saved one ordinary solar date, plus a small mark that says read this as lunar. When the app needs the birthday, it takes the solar date, asks the calendar which lunar month and day that was, and then looks for the same month and day in the year it cares about.

That last step, looking for a lunar day inside a given year, is one short function. Everything goes through it. The picker uses it when you choose a date, and the countdown uses it every time it draws a number.

## It only worked on the 29th and 30th

Lunar months have 29 or 30 days. If you were born on a 30th and this year's month stops at 29, the app should fall back by one day. So the function tries the day you asked for, then the day before it, and stops at 29.

Read that again with a birthday on the 15th. It starts at 15, it's supposed to count down to 29, and 15 is already below 29. There's nothing to count. The loop ran zero times and the function reported that no such day exists.

![Which lunar days the app could find before and after the fix]({img}/found.png "Filled means the app could find that day. In the July 21 version, 28 of the 30 lunar days could not be found.")

I'd written the rule for the rare case and it had locked out the normal one. The only birthdays that worked were the two kinds I had been worrying about.

Nothing crashed. When the function came back empty, each place that called it had a polite way to carry on. The picker left the date as it was, so you could choose lunar 8/15, press save, and store whatever solar date had been there before. The countdown returned the original date without moving it, so once the day had passed it just kept going: D+1, D+2, D+3.

From the outside those look like two separate faults. One screen won't save, and another won't start a new year. They were the same 29. On the afternoon of July 23 I changed it to a 1, about 38 hours after I'd put it in.

## The January nobody had lived through

I wrote the bug up in a to-do file and added two boxes underneath. One said to check that a lunar birthday saves. The other said to check that the day after a birthday, the count goes to the next year, D-3-something.

Neither box is ticked, even now. I only noticed that while writing this.

There was something to find. The July code picked a birthday in two steps: get this year's, and if it has passed, get next year's. That sounds complete. But the lunar year runs late. Its last month falls in January or February of the next solar year, and so does part of the one before it. When the function was asked for "lunar 12/10 in 2026", it gave the one that belongs to lunar 2026, which falls on January 17, 2027.

So I ran the July code through the turn of the year, with a birthday on lunar 12/10. On December 31, 2025 it says 28 days. On January 1 it says 381.

![Days left until a lunar 12/10 birthday, in the July code and today's code]({img}/january.png "Until December 31 both versions agree. Then the July code jumps over the birthday on January 28. After it, they agree again.")

It never says D+ anything, so it looks healthy. It has walked past a birthday four weeks away and is counting to the one after. You'd have to open the app in January to see it, and between July and November there hadn't been a January.

## Stop asking which year

On November 25, the day the app got the Korean name it has now, I rewrote that part. I threw out the two steps instead of adding a third for winter.

Now the app doesn't decide which year the birthday belongs to. It works out the date for last year, this year and the next two, crosses off everything before today, and takes the nearest one left. Lunar and solar dates go through the same few lines. It's shorter than what it replaced, and a date in the past can't come out of it, because those are gone before it chooses.

The other half was making sure people end up with this. Repeating every year had been a switch that started off. A birthday entered without touching it was a one-time event, and D+1 was the correct answer to the wrong question. New dates now start with it on. The edit screen shows the next birthday before you save, with its solar date and which birthday it'll be.

![The list of countdowns and the edit screen]({img}/app.png "The app today, with sample dates. Every row counts down, including the solar one.")

If you turn the switch off for something that has already happened, the app says so, and mentions that a birthday should repeat. Then it counts up from the day, as it should.

## A check that asks one question

Three minutes after that commit came another, with a small program that runs before every release. It takes 576 original dates between 1950 and 2027, treats each one as solar and then as lunar, and walks through three years in steps of three days. If any of those 420,480 answers begins with D+, or is more than 400 days away, the release stops.

For this article I pointed it at the old versions. The July 21 code fails 194,768 times. The July 23 code, the one with the missing January, fails 15 times.

Fifteen is low for a bug that skips birthdays. Most of the skipped ones landed under 400 days, so the check let them through. It caught the fault by luck, on the few dates that went just past the limit. The number on the screen was plausible, and plausible was all I had asked for.

## The right count to the wrong day

That turned out to matter. On December 16 a round of testing on a real phone set up lunar 1/1, the Lunar New Year. The app said February 6, 2027. In Korea it's February 7.

The first comment in my lunar file says the Korean lunar calendar is the Chinese one. The app uses the Chinese calendar that comes with the iPhone. Nearly always, that's the same thing. But a lunar month begins on the day of the new moon, and the day depends on whose clock you read.

![The new moon of February 2027 on clocks in Beijing and Seoul]({img}/moon.png "Seoul is an hour ahead of Beijing. Here that hour has midnight in it.")

That new moon comes at 23:56 in Beijing and 00:56 in Seoul. One moment, two dates, and a whole lunar month that sits a day apart in the two countries. The app counts down to the wrong one, smoothly, with no D+ in sight. My check passes it.

I fixed it on December 18. Before that I compared the two calendars from 2020 to 2035, and eight of those sixteen years have one month that differs like this. So a comment I wrote on the first night as a fact was really a guess, and the Korean calendar now sits in its place. I checked every day from 1900 to 2100 against the system's own Korean calendar.

Never saying D+1 was a rule about which birthday to count to. Whether the day itself is right is a second question, and it needs its own check, against dates somebody else has published.

[Lunar Calculator is free on the App Store]({app}). It counts to February 7 for Lunar New Year 2027 in Korea.
