---
title: The tab my subway app was built around, and the day I deleted it
description: Korea Navi began as an app for saving places you find on Instagram. The subway was the third tab. Four months later the saving was gone.
date: 2027-02-26
app: Korea Navi
page: KORA
store: 6775176578
tag: korea-navi
image: https://m1zz.github.io/KORA/img/en/og.jpg
---
The first description I ever wrote for my subway app doesn't contain the word subway. It's one line at the top of a readme file, in Japanese, and it says: find it on Instagram, go there with KORA.

That was May 25. The app had five tabs. The first was Save, where you pasted a link to a café somebody had posted and the app turned it into a card with a name and an address. Then came Go, a map that planned a route between your saved places. The third tab was public transport. After it were Now, for what was open nearby, and Share, for reviews.

[Korea Navi]({app}) is what that app turned into: a guide to the subway in Korea for people who are visiting, on one screen with no tabs. This is about the first tab, which I hid on the first night, brought back two days later, moved to the front, and then carried for four months before I deleted it.

![The app's tabs at five moments between May and September]({img}/tabs.gif "Drawn from the tab bar code at each of those five saves. The tab names were in English, Korean and Japanese at different times and are translated here.")

## The third tab took the day

The first commit is at 12:30 in the afternoon. By 1:25 I'd added a list of stations for each line, station names in Japanese and English, markers for where you can change, and a first version of a trip guide. All of it went into the third tab.

At 11:51 that night the tabs came off. The note says the app was now a single screen for one question, where to next. The fare tables went, and so did the route map and the river bus.

I didn't delete the saving. I hid it. The comment I left in the code says the data behind it stays in place, so that links you send to the app are kept and "will be picked up automatically when the Save UI is reintroduced". In the same commit that hid the tab, I added a share extension. That's the small piece of an app that shows up when you press Share in Instagram, so you can send a post straight to it. I had built a new way in for a screen that no longer existed.

So when I say I cut the app down to one screen that night, that's only half true. There was a whole second app folded up behind it.

## Back in two days

On the morning of May 27 the second tab returned. It was called "want to go", and it had a list and a map with a coloured pin for each place.

It took less than two hours to find out that the main idea didn't work. You were meant to paste an Instagram link and get the place. But Instagram doesn't hand a post's details to a program that asks for them. My code got nothing back, kept quiet about it, and searched the map service for the link itself. That search found zero places, every time.

The fix was to stop pretending. Paste a link and the app now asked you to type the name of the place yourself. Five minutes after that I added a quicker path that saved only the name and the link. Those places had no location, which a map reads as zero degrees north, zero degrees east. That's a spot in the sea off West Africa, so the same change had to keep them off the map.

The feature whose whole promise was "paste a link" had become "paste a link, then type what it was".

I kept going anyway. On May 28 the saved places became the first tab, the one the app opens on. Each place got photos and opening hours from a Korean map service. The share extension learned to read the text in a picture and offer the lines that looked like a place name. On May 29, at twenty to two in the morning, the tab was rebuilt around the map, with more photos from a second service. Later that morning I took out a small dialog that asked where you were starting from, and 43 minutes later I put it back.

![Lines of code for places and for the subway guide at seven dates]({img}/lines.png "Counted from the Swift files at each save. The share extension is counted with places, the widget with the subway guide.")

By the end of May the two halves were about the same size.

## What it took to keep it

A feature costs more than its own code. Here is what each half of the app leaned on.

![What saving places needed from outside the app, next to what the subway guide needed]({img}/needs.png "From the code as it stood just before September 19.")

Nearly everything on the right is in the phone already. The left column is full of other people's services, each with a key to look after, and a second small program that has to be built, signed and reviewed along with the first.

The review is where I started paying. The first version came back from Apple's review at the start of June. One reason was that the permission messages were in Japanese whatever language the phone was set to. There were three of those messages. One was for the photo library, which only the saving feature used. Another was for the camera, which nothing in the app used at all.

The second reason was the iPad. I added iPad support that night, and part of that work was making the grid of saved place cards look right on a 13-inch screen. Twenty minutes later, after Apple refused the build over screen rotation, I turned the iPad off again. The grid stayed in the code.

Two days after that the widget was rejected. I had left the sample widget that Xcode creates, with an emoji and a clock on it. I needed something real to put there, and I used the list. From June 4 the widget showed your three most recent saved places.

In the same week I went looking for code nothing could reach. I found about 1,500 lines of it: the Go tab, the Now tab and the review screen from the first morning. They hadn't been on screen since the first night. They had been compiled into every build for a week.

## Thirty-three commits

On June 5 I simplified the subway screen. It had a section that listed your saved places near the station you were at, as shortcuts. I took it out. From then on the two tabs had little to say to each other. What was left was one button on a place card that asked the subway tab for directions.

Then I worked on the app for three and a half months.

![Each commit from May 25 to September 19 as a small square, coloured by whether it touched the places code]({img}/ticks.png "The last column is September 19. The orange square in it is the commit that deleted everything.")

In that time the app learned to tell where the train was by blending the city's live train data, GPS, motion and the timetable. It got a camera that reads the sign on the platform. It grew from Seoul to 928 stations across the country. The version number went from 1.0.0 to 1.0.4.

Counting the one on June 5, that's 33 commits, and none of them changed a file that belonged to saved places. Nobody fixed a bug in it or changed a word. The first tab of the app, the screen it opened on, went a whole summer without anyone working on it, and the only person who could have was me.

I don't have a note from that summer that says why. I have the list of what I chose to work on each day I sat down, and saving places was never on it.

## September 19

The commit that removed it is 57 files long. Twenty-nine of them were deleted outright.

![The deleted files grouped by what they did, with line counts]({img}/deleted.png "8,313 lines in 29 files. The whole commit removed 9,299.")

The largest group is the odd one. It's a file of 307 pieces of text for the saved places screens, and by then nothing read it. The screens had been getting their words another way, and the old file was left behind. More than a third of what I deleted that day had already stopped doing anything.

The rest was live. The screens, the map, the share extension, both search services and their keys all went, and the photo library permission went with them. The widget lost its list and became a single button that opens directions.

One thing went that I'd have liked to keep. The app could tell you which exit to take, using a list of 1,836 station entrances stored on the phone. But it worked by measuring from the coordinates of a saved place. With no saved places it had nothing to measure from, so I removed it as well.

The release note says the app is now a single screen focused on subway guidance. That's all I wrote down about the decision.

## What came back

Exits returned on October 13, built the other way round. They no longer start from a place you saved. The app starts from the station and lists what is near each exit, from data the subway operator publishes for Seoul's lines 1 to 8 and part of line 9. The place names are left in Korean so you can match them to the signs in the station.

On October 26 you could type a place again. The search box for stations now also knows 82 landmarks. Type COEX and it shows Samseong station, exits 5 and 6, and you pick the station from there. Every place is in a file that ships with the app, with its source noted. I filled in exits only where I could confirm them, so seven of the 82 show a station without one.

Compared with what the first tab did, that's small. It can't save anything, it shows no photos, and there's no link to paste. But it answers the question a visitor has on the way to somewhere, and it works without a connection or a key.

The readme has been rewritten since, and Instagram isn't in it. The old line is still there in the first commit, describing an app that lasted about eleven hours.

[Korea Navi is on the App Store]({app}). Finding a route is free. The exit list opens during your first three guided trips, and after that it's part of a one-time purchase.
