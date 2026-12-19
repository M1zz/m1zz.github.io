---
title: City Hall was missing from Line 1 for five months
description: I typed in Seoul's subway lines in an afternoon and thought that part was done. The list kept being wrong in new ways, and each way needed its own kind of fix.
date: 2027-04-23
app: Korea Navi
page: KORA
store: 6775176578
tag: korea-navi
image: https://m1zz.github.io/KORA/img/en/og.jpg
---
Until October 26, if you asked my subway app how far it was from Dongdaemun to Seoul Station on Line 1, it said two stops. It's five. Three stations in the middle of central Seoul, Jongno 5-ga, Jongno 3-ga and City Hall, weren't on the app's Line 1 at all.

I make [Korea Navi]({app}), an app that gets you through the Korean subway and tells you when to get off, with every station named in Korean, English, Japanese and Chinese. Every route it finds starts from a plain list of stations, one per line, typed in order. I typed in the Seoul lines on the first day and treated them as the finished part, the part underneath that I'd never need to look at again.

This is about how many ways a list of stations can be wrong, and what each one asked of the app.

## A station is its name

There's one design choice behind almost everything below. In my app, a station is its Korean name. Line 1 is a list of names, and so is Line 2. Two lines meet wherever the same name appears in both. Nobody types in the transfers. They fall out of the spelling.

That's simple, and it means the lists carry more weight than they look like they do. A missing name isn't just a missing dot on a map. It's a missing interchange, a wrong stop count and a wrong time to get off.

## Translated, not spelled out

The first problem was the English names, on the second day.

Korean station names are spelled out in English letters, not translated. Soyosan is Soyosan, even though san means mountain. A few stations have official English names that are translations, like City Hall, and those stay. When I went through the list on May 26, eight stations had been translated into English that no sign in Korea uses. "Soyo Mountain". "Osan College". "Dongdaemun-gu Entrance" for a station that's actually named after Dongguk University.

![Nine English station names before and after May 26]({img}/names.png "Someone standing on the platform reads the right-hand column on the wall. The left one only ever existed in my app.")

Fixing eight names is easy. Not making a ninth is the part that lasts. So I added two checks. One runs inside the app while I'm developing it and complains if any English name contains a word like Mountain, Hospital or Office, unless that station is on the list of official translations. The other is a small script that reads the same file without the app at all. On its first run, 383 stations passed and 31 were on the official list.

Eleven minutes after that commit, the check inside the app caught one I had missed. Seokchon Ancient Tombs became Seokchongobun.

## The same name twice

The next problem came from the Chinese names, a few hours later, just after midnight.

The Chinese names lived in a dictionary, a lookup table from each Korean name to its Chinese one. Three stations, Itaewon, Gwanghwamun and Yeouido, had been typed into it twice. Swift notices this when it builds the app, but only as a warning, and the app builds anyway. When the app then fills that table for the first time, it stops. A duplicate key in a table like that isn't a mistake it shrugs off.

So when I added three stations north of Danggogae on Line 4 in June, I left one of them out of the coordinates file on purpose. Byeollae Byeolgaram was already in that table. Typing it again would have crashed the app the first time anyone looked up a location. That extension had opened in 2022, so for the first four weeks I worked on the app, its Line 4 stopped where the real line used to stop.

## One name, four lines

In July I added the rest of the country: Busan, Daegu, Gwangju, Daejeon, Incheon, GTX-A and a set of newer lines around Seoul, 928 stations in all.

That's when names stopped being enough. Busan has a City Hall station. So does Daejeon. If a station is its name, and lines meet where names match, then Busan Line 1 now crosses Seoul Line 2.

![Four lines with a station called City Hall, joined by name and kept apart]({img}/cities.png "A drawing, not a screen. The lines and the names on the right are the app's.")

Two changes stopped that. Every line now belongs to a region, and a route can't cross from one region to another. And about thirty stations that share a name with one somewhere else got a label in brackets, City Hall (Busan), City Hall (Daejeon), Yangpyeong (Seoul), Bujeon on the Donghae Line. When the app asks the live arrival service about one of them, it takes the brackets off again, because the service knows only the plain name. Before that release went out, the transfer check found zero links between regions.

The same release fixed a station that was simply missing. On the Gyeongui-Jungang Line, Hongik University wasn't in the list. The Sinchon on that line was also tangled up with the Sinchon on Line 2, which is a different station.

## Three stations in the middle

Then came October 26 and the line I started with.

Line 1 went from Dongdaemun straight to Jonggak, and from Jonggak straight to Seoul Station. That was in the second commit of the whole project, on May 25, eighteen minutes after the first. For five months the app gave no sign of it, because it had no way to know. There was nothing broken to notice. Routes came out. They were just short.

![Line 1 between Dongdaemun and Seoul Station, in the app's list before and after October 26]({img}/line1.png "The three red stations were in central Seoul the whole time. The app's line ran straight past them.")

Two things went wrong because of that gap. The stop count came out three short. And City Hall is where Line 1 meets Line 2. Without City Hall on Line 1, the app couldn't see that interchange at all.

The fix was one line of data, plus coordinates and English and Japanese names for Jongno 5-ga, the one station of the three the app didn't know anywhere else. More useful in the long run is a test that now runs with the others. It walks Line 1 from Dongdaemun and checks that the next five names are Jongno 5-ga, Jongno 3-ga, Jonggak, City Hall and Seoul Station, and that City Hall is on Line 1. If the list ever loses them again, the tests say so.

## The seam in the circle

Line 2 had the opposite problem. Every station was there. The trouble was where the list started.

Line 2 is a loop. A list has to start somewhere, and mine starts at City Hall and goes round to Chungjeongno, which is the stop just before City Hall. In the list they're at opposite ends. On the train they're one stop apart.

The app knew Line 2 was a loop. It used that to say which way round the train was going. But the step that cut a ride out of the list didn't use it. It looked at the two positions and took the stations between them, which is right for a straight line. Ask for City Hall to Chungjeongno and it took the whole list, 42 stops the long way round.

![A ride from Hongik University to City Hall on Line 2, cut out of the list the old way and the new way]({img}/loop.gif "Both are that one step of the app, before and after November 20, run on the app's real Line 2 list.")

Since November 20, on a loop, the app measures both ways round and takes the shorter one. Hongik University to City Hall went from 38 stops to 5. The new test asks for City Hall to Chungjeongno and expects exactly those two names back.

## The one somebody else found

On December 4 I fixed three things people using the app had reported, and one of them was a missing station. Line 8 went from Bokjeong straight to Sanseong, and Namwirye wasn't there. It went in that day, with its names in English, Japanese and Chinese.

That's five months, a nine-name table, a translation check, a duplicate that crashed, a region rule, about thirty brackets, two tests and one report from outside. None of it came from the code that finds routes being clever or not. It all came from the lists.

## What the lists are now

What changed most is how I think of the data. On the first day it was the part I'd finished. Now each kind of mistake that has happened has something that would catch it next time: the translation check for English names, the region rule for names shared between cities, and a test each for the two stretches that were wrong. Missing stations are the one kind that nothing catches by itself. Three of them were in central Seoul and one was found by someone else.

[Korea Navi is on the App Store]({app}), and finding a route is free. If a station you use isn't in it, or the count between two stops looks short, that's worth telling me. The last person who did is the reason Line 8 has Namwirye.
