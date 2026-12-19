---
title: Two people, one seat
description: My compass app gave each person in a group a numbered seat, and wrote each seat as one record. Five fixes in six days before I asked the question underneath them: whose seat is it?
date: 2027-03-10
app: PairCompass
page: PairCompass
store: 6808478977
tag: paircompass
image: https://m1zz.github.io/PairCompass/img/en/og.jpg
---
Someone in a group looks at their phone, and one of the arrows has a different person's name on it. Same colour, same place in the list, new name. A little later it can switch back. Nobody has left, and nobody has changed their name.

The app is [PairCompass]({app}). Up to four people share a group code, and each phone shows an arrow pointing at the others, wherever they are. Turn towards each other at the same time and both phones notice. This piece is about the oldest idea in the app, the one that decides which arrow is whose, and the week it fell apart.

## A seat is a colour, and a record

The first commit, in July, describes a group as four fixed seats. Seat 1 is orange, seat 2 sky blue, seat 3 green, seat 4 pink. The seat number is the colour, so the same person is the same colour on every phone in the group without anyone having to agree on anything.

On the server, it was just as tidy. Each seat is one record, named after the group code and the seat number. Your phone writes your position into your seat's record every so often, and reads the other three.

![Four seats, each with its own colour and its own record on the server]({img}/seats.png "One group. Each seat is a single record on the server, named after the group and the seat.")

That design has a quiet assumption in it, and it was written down. Next to the code that saves a seat, a comment explained that whoever saves last wins, "which is exactly right: only my device ever writes my seat."

Until December, nothing in the records says otherwise.

## December 9

Then on one evening, December 9, two features went in. You could now be in more than one group at a time. And whoever made a group could remove someone from it.

Both of them put weight on the seat. With several groups, the app had to keep track of which seat you had in which group, and who you'd seen there. With removals, it had to work out who was sitting in a seat in order to send them away.

What followed was six days of fixing what looked like separate problems.

![Five fixes between December 9 and December 15, each with the part I thought was at fault]({img}/fixes.png "From the commits. The first four each fixed something real, and none of them was the cause of the fifth.")

The same night, a new group started showing names from an older one. When there had only been one group, the app kept a list of the people it knew. That list now got attached to whatever group you made next. I moved it to the first group only and cleaned out the names that had wandered.

Three days later, someone couldn't take a seat at all. The server said they weren't allowed to write that record. The record had been made by another person's account, and by default only the account that makes a record can change it. I opened up writing on those records. That was the day the comment above got rewritten.

![The same comment in the sync code before and after December 12]({img}/comment.png "The first line is from the original code. The rewrite admits that a seat can change hands.")

Before December 12 it said only my device ever writes my seat. After, it said a seat might have been made by someone else, because seats get taken over. I wrote that sentence as a fix. Reading it now, it's the whole problem stated out loud. If a seat can change hands, two hands can be on it.

The next night, names from the group you'd just left leaked into the one you'd just opened. If you switched groups while the app was still waiting on an answer, the answer arrived and got filed under the new group. That also meant a removal could be checked against the wrong group. I made the app throw away any answer that came back after you'd switched.

The evening after that, removing someone from a group removed a different person. Because a seat record can be passed on, the app had been reading the record's creator to decide whose account to block. The creator was whoever had first sat in that seat, which wasn't necessarily who was sitting there now. I changed it to read the last person who wrote. I also made leaving a group delete your seat's record only if it was still yours.

Each of these was a real bug with a real fix. Each time, I treated the seat as something that just happened to be shared now and then.

## The seat that looked empty

The fifth one, on December 15, was the names swapping. The report had two real people's names in it. I'll call them B and C.

Here is what the old rules did, in order.

![The old seat rule as a sequence: B switches sharing off, C takes seat 2, then both keep writing the same record]({img}/swap.gif "Drawn from the explanation in the December 15 fix, with letters in place of names. It isn't a recording.")

B switched location sharing off. The app treated that as leaving, and deleted B's record. Then C joined the group. The app looked for an empty seat, and seat 2 had no record in it, so C got seat 2. When B switched sharing back on, B's phone still believed it was in seat 2, so it wrote seat 2. C's phone wrote seat 2. The other phones read seat 2 and saw whichever had written last. The sky blue arrow belonged to B and then to C and then to B.

Switching sharing off wasn't the only way in. The app also counted a seat as empty once its record had gone fifteen minutes without an update. That's how it noticed someone had gone. But fifteen quiet minutes is also what an evening with the app closed looks like.

To check this, I copied the old rule and the new one out of the app into a short script and ran both on the same situations.

![What seat a newcomer gets under the old rule and the new one, in four situations]({img}/rules.png "Both rules copied from the app. Pink means the newcomer was handed a seat that someone else was still using.")

Under the old rule, B lost the seat in three of the four cases. In the first one it didn't matter how long B had been away, because the record was already gone. Under the new rule B keeps the seat until a week goes by.

## Whose is it

The old code asked one question about a seat: is anyone using it right now? The question that mattered was a different one. Whose is it?

So since December 15 a seat belongs to the person in it for seven days after the last time they wrote to it. Switching sharing off doesn't delete anything any more. It leaves a record in your seat with your name and no position. It says the seat is taken without saying where you are. Closing the app for the night doesn't free your seat, and neither does a long weekend. The app also refuses to write over a seat that someone else is holding. It checks the server's copy first, and the save is set up to fail if the record changed in the meantime. If it turns out someone else got there first, your phone leaves their record alone and moves you to a free seat. Your colour changes. Your name stays with you.

There's one exception, and it goes the other way. If the group's owner removes someone, their seat is freed straight away.

Ten tests came with this change. They cover sharing off, three quiet days, eight days gone, a removed member, a full group, the order seats are offered in, and the rule that nobody writes over a seat that's held.

## The phones that haven't updated

There's one thing a fix like this can't reach. Older versions of the app read a seat record with no position as an empty seat, the way they always did. Two people on old versions can still end up in one seat.

So every record now carries the build of the app that wrote it. If someone in your group is on an older version, the app tells you once, and the group screen has a button that sends them a link to update. It can't make anyone update. It can at least tell you why a name might look wrong, and who to ask.

## What changed underneath

Four of those five fixes still matter. A new group shouldn't show another group's names. An answer that arrives late shouldn't be filed in the wrong group. A removal should reach the right person. But four times I fixed what I could see and kept the picture of a seat that caused it. The rewritten comment on December 12 was the closest I came to saying so before the fifth bug said it for me.

Today, the seat in [PairCompass]({app}) is still a colour and still a single record. What changed is that it has an owner, and the owner keeps it for a week of silence.
