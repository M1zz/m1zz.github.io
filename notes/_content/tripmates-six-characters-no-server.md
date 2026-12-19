---
title: Six characters instead of a server
description: My group trip planner had no accounts and no server. For three weeks that meant passing files around. Then a six-character code took their place, and the hard part turned out to be getting the code from one phone to another.
date: 2027-03-19
app: Tripmates
page: tripmates-site
store: 6846082938
tag: tripmates
image: https://m1zz.github.io/tripmates-site/img/en/og.jpg
---
The first version of my trip planner came with instructions for staying in sync, and they took four steps. One person makes the trip and posts the file in the group chat. Everyone downloads it, picks themselves, and fills in their own row. Everyone posts their file back. Everyone opens everyone else's file, and then all the phones show the same board.

That was written in the README on November 20, the day of the first commit. It worked. With four people, catching everyone up meant opening twelve files, and the next change meant doing it again.

[Tripmates]({app}) is for a few people planning one trip together: dates, places, bookings, a shared timetable. There's no sign-up and I don't run a server. On December 11 the files stopped being the way you join a trip. A six-character code took over. The code was the easy part. Getting six characters from one phone into another turned out to take two more fixes.

![Three ways a trip has travelled between phones]({img}/paths.png "Twelve files is what the November README's flow comes to for four people, each opening the other three.")

## A trip in a file

The file approach wasn't laziness. It was the whole design. Each phone keeps its own full copy of the trip, and every piece of it, every person, place and answer, carries the time it was last changed. When two copies meet, the newer version of each piece wins. I wrote about what that merge gets wrong elsewhere, so here I'll only say that it means the order doesn't matter. You can open files in any order and every phone lands on the same trip.

So the app never needed to know who was right. It only needed copies to meet. Files were the simplest way to make them meet, and the slowest.

For the next three weeks that part of the app didn't move. The commits between November 20 and December 10 are about confirming plans, proposing places and times, the map, and the translations. Sharing stayed a file you sent to the group chat.

## My own devices first

On the morning of December 11 the app learned to run on a Mac, and the first thing that needed was for my iPhone and my Mac to agree. That went through my private iCloud. Each trip is one record holding exactly what a file would hold, and what comes down is merged the same way. The comment at the top of that code still ends with a line saying other people join with files, and this only connects the devices of one Apple ID.

At 10:22 that night came silent pushes, so a change on one of my devices reaches the others without waiting. The check every minute stayed as a backup.

That still left everyone else on files. An hour and a half later, at 11:58, they weren't.

## Six characters

Every trip can now have an invite code. The code is the name of a single record in the app's public iCloud database, and that record holds one copy of the trip. Whoever types the code gets the trip, and reading it doesn't need an iCloud sign-in. After that, every phone holding the trip does the same small thing: read what's under the code, merge it into its own copy, put the merged copy back. If someone else wrote in between, it reads again and merges again. It does this when the app comes to the front, a few seconds after you change something, and once a minute while the app is open.

The merge is the same one the files used. Nothing about the trip changed. Only the meeting place did.

The code itself is six characters picked at random from 32. I left out I and 1, and O and 0, because each of those is easy to take for the other.

![The characters a code can use]({img}/letters.png "From the code generator. Each of the six places can hold any of the 32.")

That leaves just over a billion codes. A trip is public in the sense that anyone who has the code can read it. The comment in the code says the rest: codes are random, and only someone who knows one can find the trip. Attachments you've marked as only for you don't go into that shared copy at all.

## The picture without the words

The next morning, December 12, the invite got a QR code and five card designs: a boarding pass, a sunset, a postcard, a night sky, and a plain one. Scanning the QR opens a small page, and the page opens the app with the code already filled in, or sends you to the App Store if you don't have it.

The card was the big button. The plain text message was a smaller one underneath.

![The invite screen as it was on December 13]({img}/invite.png "From the App Store screenshots taken on December 13. The card is the main action, the text is second.")

The card was sent as a picture with the message attached. In many chat apps, KakaoTalk among them, only the picture arrives. The words, and the link inside them, are dropped. So the person on the other end got a nice boarding pass with a QR code on it, on the same phone they'd need to scan it with.

On December 16 the order flipped. "Send Invite Link" is the main button now, and the card sits underneath. The line below them says so plainly: if you sent the card to an app that only sends the picture, send the link too.

## The first six letters

The same commit fixed the other end.

The join screen had a field for the code. Whatever went in, it kept letters and digits, made them capitals, and took the first six. That works if you type the code. It also works if someone reads it out to you as "K7Q 2MX", or you type it in small letters.

But people don't always type the code. They copy the whole message they were sent and paste it. The first six letters of "Come along on “Jeju, 4 days”!" are COMEAL. In Korean, the old rule picked up the first six characters of the trip's name and the words after it, Hangul and all. Paste just the link and you got HTTPSM. Every one of those went off to iCloud, found no trip, and failed.

![What the old rule and the new one take from the same pasted text]({img}/paste.gif "A made-up trip with the example code K7Q2MX. The invitation is the app's own message.")

Now the field looks for the code instead of counting. A join link carries the code for sure, so that's checked first. If there's no link, it looks for six code characters standing on their own, then for three and three with a space or a dash between them. Only capitals count, so ordinary words in the message aren't mistaken for a code. Short input is still cleaned up the old way, so typing works as it did.

## What a code does now

You send a link. The person taps it and the trip opens in their app. If the link fell off along the way, they paste whatever they got, and the app finds the six characters in it. If they're reading it off your screen, there's no I or O to misread. And from then on nobody passes anything around. Each phone meets the trip under that code, merges, and leaves its own copy there.

Twelve files became one place. The place was the easy part. Most of the work was in the journey between two phones, through apps that only carry the picture, and fingers that paste the whole message.

If you're planning a trip with a few people, [Tripmates is on the App Store]({app}). Make the trip, tap invite, and send the link.
