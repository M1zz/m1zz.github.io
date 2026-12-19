---
title: Big letters for what's already decided
description: My trip planner was good at asking questions and shy about answers. Then two phones agreed, politely, that a decided trip had no dates.
date: 2027-01-23
app: Tripmates
page: tripmates-site
store: 6846082938
tag: tripmates
image: https://m1zz.github.io/tripmates-site/img/en/og.jpg
---
At a quarter past eight on the evening of December 11, the largest thing on my trip planner's most important card was the word "Decided". It sat in a fat green badge. Underneath, in the same small letters as everything else in the app, were the things that had been decided: the dates, the island, the airport.

I'd just made that badge bigger on purpose, so it would be easier to notice that a trip was settled. Two hours later the sizes were the other way round.

The app is [Tripmates]({app}). A few people plan one trip together. They put in places, answer each other, split up the bookings, and end up with a timetable they all share. There's no sign-up and I don't run a server. I made the first commit on November 20. This is about what happens in it after a question has been answered, which turned out to need more care than the asking.

## The badge was louder than the dates

The app had been built around open questions. Every suggestion had buttons under it, a bar showing who'd replied, and a row of faces for the people who hadn't. That's fair, because open questions need work. But when a question closed, its answer shrank into an ordinary line of text.

My first fix was to shout that it was closed. A bigger label, white on green, and a green card around it.

![Three versions of the same card from one evening]({img}/louder.png "Redrawn from the text sizes in that evening's code. The content never changes, only what's big.")

Look at the middle one as someone who opens the app at the airport. You don't need to be told that a decision exists. You need to know which airport.

So by twenty-five past ten the sizes had swapped places. The word "Decided" went back to a small green line. The dates, the destination and the departure point became the biggest text on the screen. I also took away the little captions that said When, Where and From. A calendar symbol next to a date doesn't need the word "When" above it.

The same evening, a finished step stopped showing its checklist. Once everything on a list is ticked, the list is in the way, so the app puts it aside and moves the answer to the top.

## Nobody is in charge of the answer

To explain what went wrong next, I have to say how the phones agree at all.

Every phone keeps its own full copy of the trip. The copies travel as files, or through Apple's iCloud once you've shared an invite code, and when two of them meet, the app merges them. The trip is stored as many small records: one for each person, each place, each reply. For any single record, the newer version wins. People mostly write only their own records, so they rarely get in each other's way.

Nothing in there says "this place is confirmed". The app never saves a verdict on a place. It looks at the replies and works the verdict out again each time, so any two phones holding the same replies reach the same result, whatever order the copies arrived in.

Everything people vote on works by that rule, and at first that included the trip's dates.

## Three days of voting on dates

On December 10 I'd added a way to start a trip before anyone knew when it was. You put up a range of days, and everyone answered with yes, I'll follow, or no. When every person had answered a range and nobody was against it, you could press a button to make it official. The destination worked the same way.

It's tidy on paper. Now think about what people mean when they say no to a date. One has to be back a day early. Another can't leave until the 31st. They aren't objecting to the trip. They're telling you when they can be there, and the app had only given them a red button to say it with.

![The same three people as a vote and as written days]({img}/days.png "Three date ranges from the app's sample trip. On the left I assumed each person says yes only to their own days. Green on the right means everyone is there.")

On December 13 I took the vote out. That commit removes more than three times as many lines as it adds. You don't agree on dates in Tripmates now. You write the days you're going, and the destination is simply typed in. The first person to do it gives the trip its dates, and if yours are different, they just stay different. Two days later the app started drawing everyone's days under each other, so the stretch where you're all together shows up by itself.

Places had a milder case of the same thing. One person who didn't fancy a place could block it for the whole group. That changed on the 13th as well. The answers are now "I'm in", "I'll tag along" and "I'll skip", and if you skip, the others can still go. If a place only makes sense with everybody, you can mark it that way, and then one skip does stop it.

## Two phones agree, and they're both wrong

With the vote gone, a trip's dates were a plain fact that somebody had typed in. You'd think a fact would be easier to keep than a vote. On December 15 I was fixing a way for the app to lose it.

Here's how. The name of the trip, its destination and its dates were all kept together in one record. Say Minji writes down her days, so the trip now has dates. Junho's phone hasn't heard yet. He types in the destination, and his phone saves that whole record, including the part that says there are no dates. His version is newer. When the two copies meet, his wins, all of it.

![Two phones merging under the old rule and the new one]({img}/merge.gif "An illustration of the two merge rules, using names from the sample trip.")

Both phones now say the trip has no dates yet. The merge did exactly what it promised. Everyone ended up with the same answer, and it was the wrong one. I'd spent an evening making decided things enormous, and here they could quietly go back to being undecided.

It could happen on a single phone too, if the trip's details were saved from an older copy.

## Looking at what people wrote

I could have split that record into smaller pieces. What I did instead, on December 15, was bring the dates back under the rule I already trusted: don't rely on a saved verdict when you can work it out.

Minji's days are also in her own record, and nobody else's edit had touched that one. So now, after every change, every load and every merge, the app checks. If the trip claims to have no dates, but somebody on it has written down when they're going, then it has dates, and they get filled in from that person. Every phone looks through the list in the same order, so they all pick the same person.

![Three situations run through both rules]({img}/merge-rules.png "I copied both versions of the rule into a small script and ran three situations through them, merging in both orders.")

The last row isn't in my notes from that day. It only showed up when the two rules were run side by side for this article. The old code stamped the shared record as freshly changed whenever it filled in dates, so a person writing their days could also wipe out a destination they hadn't heard about. The new code doesn't touch that stamp, because the dates can always be found again. One fix had closed two holes.

There's a test for it now, and its name is a sentence: written dates never go back to undecided.

## What gets the big letters today

The first screen of a trip still opens with that green card. Since December 14 it shows your own version: your days and your departure point, even if the rest of the group travels differently. There's a pencil in the corner, because decided doesn't mean locked.

![The decided card, the places and the timetable in the sample trip]({img}/app.png "The sample trip as it looked on December 13. The button on the card has since changed, and the steps along the top now number five.")

Further down, everything that's still open says so. A place tells you it has two answers out of five, or that everyone's in and it needs a time. The full timetable, which you can send to people as a picture, says at the top that things are still being decided and may change. It keeps saying it until that's no longer true.

A group chat is good at discussing a trip. What it can't do is hold still afterwards. Scroll up far enough and the dates are in there somewhere, between a photo of somebody's lunch and a thumbs-up.

[Tripmates is free]({app}), with no purchases inside. There's a sample trip to Jeju you can open and poke at on your own. It has five people, three sets of dates and eight places to argue about, and one card at the top that has stopped arguing.
