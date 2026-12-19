---
title: Two stations, one name, and the rule I started with
description: My transit app for Japan began by joining stations that share a name. Japanese stations break that rule in both directions, and each break needed a list written by hand.
date: 2027-03-06
app: Japan Transit
page: JapanTransit
store: 6827173470
tag: japan-transit
image: https://m1zz.github.io/JapanTransit/img/en/og.jpg
---
At Ginza you can change to the Yurakucho Line, but not at Ginza. Its platform is at Ginza-itchome, a station with a different name, and between the two there's no tunnel. You go out through the ticket gates, up to the street, and walk a couple of hundred metres to another entrance. Since 2020 that walk has been an official transfer.

My app shows a line of text for that moment: "Exit the ticket gates and walk outside. Leaving is correct." It took a while to learn that the app needed to say it at all.

I make [Japan Transit]({app}), an iPhone app for people riding trains in Japan, especially people who can't read the signs. It finds a route, shows what the sign you're looking for actually says, and can check with the camera whether the train in front of you is the right one. This is about something underneath all of that. Before an app can tell you where to change trains, it has to know which stations are the same station.

## The rule I started with

The first version went in on the night of October 21. It had 20 lines in Tokyo, and it decided where you could change trains with a simple rule: two stops with the same name are one station.

That rule is mostly right. Shinjuku is the clearest case. Today the app has eight lines stopping there: the Marunouchi Line, two Toei lines, four JR lines and the Keio New Line. On every one of them the sign says 新宿. Join them by name and you get one big station you can change at, which is what Shinjuku is. Today the app has 181 stations where several lines meet under one name, and the rule handles every one of them without any help.

The data file for exceptions was already there that night. It was called transfers.json, and its description said that stations with the same name join on their own, so only differently named ones need to be written down. The list of groups in it was empty.

![A two by two grid of same or different names, and same place or apart]({img}/four.png "Every station pair the app knows falls in one of these four boxes. Only the top left one is free.")

## Seven minutes later

The next change went in seven minutes after the first. It added 22 groups by hand, each with a link to the source it came from: Toei's and Tokyo Metro's own station pages, or the Japanese Wikipedia article for the station.

Most of them are the bottom left box. Daimon on the Toei lines and Hamamatsucho on JR are different names for one place, joined by a passage. Akasaka-mitsuke and Nagatacho are the same. Otemachi and Tokyo are two names for a walk underground. One group joins 市ヶ谷 and 市ケ谷, which is a single station spelled two ways, with a small ケ and a full size one. The app now folds the two spellings together before it compares any names.

Eight of the 22 were the bottom right box, and those needed something new. Ginza to Ginza-itchome, Tsukiji to Shintomicho, Meiji-jingumae to Harajuku. In each case you leave the gates and walk on the street. A route that asks you to do that should say so out loud, because walking out of a station feels like giving up on it. The same change made a route search count those walks as costing more than a change on the platform, and more again than a walk inside to a differently named station.

There was also one entry in the top right box, the one I find hardest to see coming. Kuramae, on the Asakusa Line and the Oedo Line, has one name and two separate stations, and to change between them you go out into the street. My rule had joined them as if you could just cross a platform.

The same evening, the change also taught the app the opposite case. If two stations are joined by a passage, reaching one counts as reaching the other. The monorail's Haneda Terminal 1 station and Keikyu's Haneda Terminal 1 and 2 are the example in the commit. If you asked for one, the app shouldn't tell you there's no way to get there from the other.

## More cities, more of the same name

Five days later, on October 26, the app went from Tokyo to nine cities and 59 lines. The commit has one line about the rule, and it's the important one: stations are now told apart by city and name.

Until then a station was identified by its name alone. That was fine with one city. It stops being fine with nine, because Japan reuses names. There's a Kyobashi in Tokyo and a Kyobashi in Osaka, 400 kilometres apart. Tokyo's Nihonbashi and Osaka's Nippombashi are written with the same characters. Motomachi is in Kobe and in Sapporo. With the old rule, a route could in principle step off a train in Osaka and onto one in Tokyo, because the two stations had the same name and the app had nothing else to go on.

So now every station is a city plus a name, and a station in Osaka can never join one in another city.

The hand-written list grew to 34 groups that day, and the top right box got two new entries. Ryogoku has a JR station and an Oedo Line station more than 300 metres apart. Kyobashi in Osaka has no connecting gate between JR and the subway, so you leave through the gates and take an underground passage.

I went back and ran the first rule on the data the app has today, 85 lines in total, to see what it would get wrong now.

![The first rule produces 16 wrong joins across cities, 4 between companies, 3 street walks treated as inside, and misses 61 groups]({img}/rules.png "My port of the app's station rule, run on today's line files. Each row is a different kind of mistake.")

Sixteen names appear in more than one city. Three same-name stations need the street. And the rule can't see any of the 61 groups of differently named stations that really are one transfer, because it only ever compares names.

## The same name, a different company

The second row of that picture came last. On November 21 the app grew to 85 lines, including the lines out to Kansai Airport, the routes to Kyoto's Arashiyama and to Nara, and the Tsukuba Express. Some of those brought a new version of the old problem. In Kyoto there's an Arashiyama station on the Hankyu line and another on the Randen tram, about 650 metres apart. They are in the same city now, with the same name, and they are not one station.

City plus name couldn't separate them. So each of those stations got a second name, the one the app files it under, while the name on the sign stays as it is. Hankyu's becomes Hankyu Arashiyama. The Tsukuba Express station in Asakusa becomes TX Asakusa, about 610 metres from the others. Kintetsu's Imazato and Hanshin's Amagasaki got the same treatment. You still see 嵐山 on the screen, because that's what you'll see on the platform.

![How the hand-written transfer groups grew over a month]({img}/groups.png "Counted from transfers.json at each commit. Orange groups mean leaving the gates.")

The list of groups reached 61 that day, and 40 of them mean leaving the gates. Most of the growth is Osaka and Kyoto. The Umeda area alone has stations called Umeda, Higashi-Umeda, Nishi-Umeda, Osaka-Umeda, Kitashinchi and Osaka, all joined on foot and all out of the gates.

## A name inside a name

The same day fixed a problem that wasn't in the data at all. It was in people.

Shinjuku-sanchome is not Shinjuku station. It's a separate subway station on the Marunouchi, Toei Shinjuku and Fukutoshin lines, and it has the word Shinjuku right there in its name. If you're meeting someone "at Shinjuku" and you search for it, both turn up, and picking the wrong one puts you on the right street but at the wrong building.

The app now checks every station for a bigger one nearby whose name sits inside its own. Same city, within 1.5 kilometres, and the one with the most lines wins, because that's the station people mean when they say the short name. If it finds one, the station picker adds a line under the name: "Not the same as Shinjuku Station, about 430 m away." If the two are connected by a passage inside the gates, as Shinjuku-nishiguchi is, it says that instead.

![Six stations near Shinjuku whose names contain Shinjuku]({img}/shinjuku.gif "The app's lookalike rule rerun on today's data. Positions are the stations' real coordinates.")

Run that rule over every station and it finds 116 lookalikes. Ueno has three. Umeda has three. Five of the 116 are joined by an indoor passage. The other 111 are separate stations that someone could easily mistake for the big one.

## Seven lines, four marks

One more fix came that morning, a few hours later, and it's the same problem from the screen's side.

Every station in the app is drawn with its line numbers, the coloured square marks you see on Japanese station signs. Shinjuku had seven lines at the time. The screen drew at most four marks, and the four that fit were the Marunouchi, Oedo, Shinjuku and Saikyo lines. JY17, the Yamanote Line's mark, was the one cut off.

![Shinjuku's marks before and after the fix]({img}/marks.png "Redrawn from the commit and the line data of that day.")

The commit says why that mattered. Harajuku is JY19. If you were going from Shinjuku to Harajuku, nothing on the screen told you they were on the same line. Now every mark is drawn, wrapping onto a second row when needed. When there's a route, the mark of the line you'll ride comes first, with the line's name next to it, and the others fade. So Shinjuku shows a green JY17 and Harajuku a green JY19, one above the other.

It's a small thing, but it's the same mistake again. The app knew Shinjuku and Harajuku were linked and the screen hid it, just as the first rule saw that two Kuramae stops matched and hid the street between them.

## What the name is for now

The name on the sign is still the most important thing the app shows. It's what you'll be looking for on the wall, so every station is drawn with it big and in Japanese. What changed is that the name is no longer what the app uses to decide anything.

Stations join by city and name, except where a second name says otherwise. Differently named stations join only where a group in transfers.json says so, and every group carries a link to where that came from. A walk outside the gates says it's outside, and when two stations are far enough apart to matter, about 150 metres or more, the transfer picture shows the distance and the minutes to walk it.

[Japan Transit is free]({app}), and all 85 lines are stored on the phone, so none of this needs a connection. Try it at Kuramae: one name on the map, and two stations once you're there.
