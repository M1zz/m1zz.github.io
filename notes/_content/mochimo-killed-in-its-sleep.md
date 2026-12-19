---
title: Killed in its sleep
description: In July I wrote down a risk I wasn't going to take with my app's data. It had already been taken for me by a default, and it ended the app while nobody was using it.
date: 2027-02-28
app: Mochimo
page: Rebound-Journal
store: 6450388408
tag: mochimo
image: https://m1zz.github.io/Rebound-Journal/img/en/og.jpg
---
Most crashes have a witness. You tap something, the screen freezes, the app is gone, and you know what you were doing when it happened. The one in this story happens with the phone in a pocket. The app isn't on the screen. It may not have been opened that day. The system starts it quietly, puts it to sleep, and then ends it.

The report it leaves behind has a code in it, 0xdead10cc. Read the letters and digits aloud and you get "dead lock". Apple uses it when an app was ended because it went to sleep while holding a lock on a file.

My app is [Mochimo]({app}), a journal you keep by talking with a small character. Three of these reports came in during November, from three different versions. What caused them was a decision I'd made in July, and written down, not to move the journal's data somewhere risky. The data had moved there anyway.

![An app opening its journal in a shared folder, being put to sleep, and being ended]({img}/asleep.gif "A diagram of what the reports describe, in four steps.")

## The risk I said no to

On July 29 the app got a widget for the home screen and the lock screen. It shows the character and one line from it, and that's all.

I was careful about how the widget gets that line. The commit says the widget judges nothing. Every sentence is written by the app and left where the widget can pick it up, and the widget only draws. If two places decide what the character says, sooner or later they say different things, and then it stops being one character.

For the widget to pick anything up, the app and the widget need a place they can both reach. On an iPhone that's a shared folder, and you get one by giving both of them the same permission. I did that, and put one small file of settings in it.

The journal itself I left alone, and wrote down why. To let the widget read the journal I'd have had to move the database into the shared folder, which means moving the data of people who were already using the app. The commit ends that thought with: that's not a risk worth taking to add a widget.

## What the permission did

I didn't write any code that moved the journal. I also didn't write any code that said where it should be.

The storage system the app uses has a setting for that, and I'd left it at its default. Apple's documentation for the default is one sentence long: it tells the system to use the app's primary group container as the root location for storage. A group container is the shared folder. The app hadn't had one before July 29. From that day it did, so that's where the journal was created.

![Three diagrams: the plan in July, where the journal really was, and where it is now]({img}/where.png "The middle column is the diagnosis from November 27. In the code, nothing separates it from the left one but a default.")

So the widget never read the journal, exactly as planned, and the journal sat in the shared folder next to the one small file the widget did read. I had the risk without the feature.

## Three reports

Nothing went wrong that anyone could see. The app opened and saved as it always had.

A shared folder has one rule that an app's own folder doesn't. Other programs can reach it, so the system won't let a sleeping app keep a lock on a database there. If the app has gone to sleep holding one, the system doesn't wait to find out whether somebody else needs the file. It ends the app.

Most of the time an app isn't holding a lock when it goes to sleep. It opens the database when it starts, in a fraction of a second, long before anyone puts the phone down. But iPhones also start apps in the background, ahead of time, so they open faster when you do tap them. An app started that way can be put to sleep at any point.

One of the three reports caught it happening. The main thread was inside the app's very first function, on its way through the storage system and into the database code, opening the journal. It never came back from there. The app had been started in the background, was put to sleep partway through opening its own data, and was ended for it.

## Reading the code couldn't find it

Two days before the diagnosis, on November 25, I had spent a day reading the whole app for places it could crash. I couldn't get at the crash reports that day, so I read the source, and fixed what I found in four rounds: the microphone, the character's voice, photos, imports.

This one wasn't there to be found. Every crash I fixed that day was in something I had written. This one was in something I hadn't written, a location nobody chose. You can read every line of an app and not see a default, because a default has no line.

![Five dates from July to November 2026]({img}/dates.png "From the commit log. The blue dot is the day of reading, two days before the reports were read.")

On November 27 I had the reports, and the fix to the crash itself was one argument. Where the app sets up its storage, it now says that the group container is none. The journal opens in the app's own folder, where no other program can reach it and the rule about sleeping doesn't apply.

That left the thing I'd refused to do in July. There were now journals in the shared folder, and they had to be moved.

## A database is four things

It's tempting to think of the journal as a file. It's a set. There's the main file, two companions the database uses while it's working, and a hidden folder for large values, which here means photos. If you move three of the four and something stops you, what you have in the new place isn't a smaller journal. It's a broken one.

So the move is all or nothing. It collects every piece that belongs to the set and moves them one by one. If any single move fails, it puts back the ones it has already moved, and for that launch the app opens the journal where it has always been. You still see your notes. It will try again next time.

It also has to cope with being run again, because it runs at every launch. If there's already a journal in the app's own folder, it touches nothing.

![Folder listings before and after the move in three cases]({img}/move.png "The move rule, copied into a script and run on empty stand-in files: a first launch, a second launch, and a launch where one piece is blocked.")

The commit says I tested this in a temporary folder before it went out: the set moves, the other files in the shared folder stay, and a second run changes nothing. The table above is that test done again for this article, with the blocked case added.

## What I haven't seen

That commit ends with a sentence I should repeat here. Whether existing notes still show up on a real phone after the update is something a person has to check. I don't have a record that says it was checked, and I don't have one that says the 0xdead10cc reports stopped. The fix went into version 2.3.2, whose release notes say only that the app could suddenly close and now shouldn't.

What I can say is narrower. The storage setup no longer leaves the location to a default. It names it. And the widget still reads one small file and nothing else, as it was meant to from the start.

[Mochimo is free to download]({app}), with room for three goals before you need Pro. In July I thought the risk was moving people's data. The data had been sitting in the risky place all along, and moving it was the way out.
