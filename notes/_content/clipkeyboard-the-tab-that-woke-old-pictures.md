---
title: A new keyboard tab woke up pictures nobody could see
description: I added a Recent tab to my keyboard and it stopped opening for some people. The cause was pictures saved months earlier, invisible in the list, sitting in a file the keyboard now read every time.
date: 2027-03-07
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
Three days after I added a new tab to my keyboard, I was looking at a message that said, in full, "The keyboard won't open." No app, no phone model, no version. Just that.

I make [ClipKeyboard]({app}). You save the things you type again and again, like an address, a greeting or a bank detail, and they turn into keys on a keyboard you can use in any app. On an iPhone, a keyboard like mine isn't part of the app. It's a separate small program that iOS starts whenever you tap into a text field, and it gets far less memory than an app does. The record I keep puts it at tens of megabytes. If a keyboard goes over, iOS ends it. There's no error and no warning. The keyboard simply doesn't appear, or it starts to rise and disappears.

That limit sits under everything in this story. I'd already run into it once in September, and I'd written it down before that.

![Six weeks, from the commit log]({img}/days.png)

## The photo that worked in the app

On August 27, in the notes for version 5.0.4, I left myself a line under "left for the next version". The keyboard loaded every photo key's full picture each time the key appeared, with no smaller copy and no cache. "With many photo snippets, that's risky," I wrote. Then I moved on.

In September someone wrote to me that a snippet with a photo attached copied fine from the app, but nothing happened when they pressed it on the keyboard. Same snippet, same photo.

A photo from an iPhone camera is around 3000 by 4000 pixels. Saved, it's a few megabytes. To draw it or hand it to the clipboard as a picture, the phone opens it up into raw pixels, four bytes each.

![One photo, opened up in memory]({img}/photo.png "Before September 8, pressing a photo key opened the full photo, then made a fresh copy of it for the clipboard.")

That's 48 megabytes for one picture, before anything else the keyboard holds. The app has room for that. The keyboard didn't, so it was quietly ended at the exact moment the key was pressed. From the outside, that looks like a key that does nothing.

The fix on September 8 was to stop opening the photo at all inside the keyboard. The picture on the key is now made at 400 pixels while it's being read, so the full-size version never exists in memory, and those small pictures share a cache capped at 6 megabytes. For the clipboard, the keyboard hands over the file's bytes as they are. The clipboard needs the file, not the pixels.

Fixing that found one more thing. In the app, a snippet with both text and a photo put the photo on the clipboard and then the text. Each time you put something on the clipboard, it replaces what was there, so the photo was gone by the time you pasted. Now both go in as one item with two forms, and the app you paste into takes the one it can use.

The note I'd left on August 27 was right. Someone found it before I did.

## A keyboard that couldn't get up

In late September, someone told me that in version 5.1.5 the keyboard crashed every time they switched to it. They couldn't use it once until they deleted the app and installed it again.

The app itself already had a guard for this, a way to notice that the last start didn't finish and start more carefully next time. The keyboard had nothing. On September 27 it got one. When the keyboard starts, it leaves a mark. If it stays up for a few seconds, or you put it away, the mark is cleared. If two starts in a row leave their marks behind, the third start skips the snippets and the usual layout and shows a plain screen with two buttons.

![What the guard does, drawn]({img}/safe.gif "A drawing, not a recording. Two starts that don't finish, then the minimal keyboard.")

It's not a fix. It's a way of making sure a broken keyboard is at least a keyboard you can switch away from, with a button that opens the app so the app can do whatever's needed. And the app counts how often it happened, so I find out about crashes I'd never see on my own phone.

Two days later I found one crash in the keyboard's start. While it was getting ready to appear, the keyboard asked iOS whether it needed to show the globe key for switching keyboards. The answer depends on information from the app you're typing in, and just before appearing, that information sometimes hasn't arrived yet. When it hasn't, iOS throws an error that Swift can't catch, and the keyboard dies. The question now waits until the keyboard is fully on screen, and the first drawing uses the answer from last time.

I don't know if that was the crash from the late September message. The guard was built so I wouldn't have to know for the next one.

## The tab

On October 4, version 5.1.8 put a new tab at the very front of the keyboard, called Recent. Someone had asked to keep things they'd copied for a week or a month, and pick them straight from the keyboard's first page. So the keyboard showed the app's copy history, the same list the app had kept for a long time, and I raised how long it keeps things from 7 days to 30.

To show that tab, the keyboard read the whole copy history file every time it appeared. Three days later, the message arrived.

## What was in the file

I couldn't reproduce the message, because I didn't know anything about the person's phone. So I went through what the keyboard was reading.

The copy history was older than the keyboard tab. Until August 31, when you opened the screen for a new snippet with a picture on your clipboard, the app offered to bring it in. If you said yes, it also saved that picture into the copy history, shrunk to 1024 pixels and turned into text, so it could sit inside one line of the file. And it marked that line to be kept, not to expire.

On August 31 I took out that whole offer, for other reasons. The app stopped looking at the clipboard on that screen. It didn't touch the pictures it had already saved.

![What one line of the copy history weighed]({img}/row.png "The address line is a made-up example. The pictures are the average from the test file: 50 pictures in 20 megabytes.")

Old lines only get cleared when a new one is added, and the kept ones are never cleared. So anyone who'd brought in pictures that way still had them, possibly months later. And no screen anywhere showed them. The list only showed the label, "Image (1024x768)". There was no button to paste the picture. They were weight with no use.

For months, it didn't matter, because the keyboard never opened that file. Then I gave it a tab that read the file every time it appeared.

## Not asking for it

I made a history file with 50 old pictures, 20 megabytes, and measured the keyboard's memory while it read it in the simulator. Reading it the way the tab did, it grew by 40 megabytes. On a keyboard with tens of megabytes to spend, that's the whole budget.

The fix on October 7, at 9:30 in the morning, was mostly about not asking. When the history is read, the part that turns it back into objects simply doesn't ask for the picture field anymore, so those strings are never built in memory. The file is mapped, which lets the phone bring in only the parts that get used, and lines that were pictures are dropped. The same file now adds nothing. Once, when the app starts, away from the main thread, a history file that still holds old pictures is rewritten without them. In the test, it comes out at less than a hundredth of the size, and the second time there's nothing to do. And the code that put pictures in the history is gone, so no one can turn it back on by accident.

Within about an hour, three more commits went in along the same line. The keyboard now reads the copy history only when you're actually on the Recent tab. Each time you inserted a snippet, the app used to reread all your snippets, rebuild comparisons and send a full backup a few seconds later. Now inserting a snippet saves the new count and skips the rest, and the backup is skipped when nothing but counts changed. And a photo you attach to a snippet is no longer saved as the original. A 12-megapixel photo stored as PNG used to take 15 to 25 megabytes and up to a second to save, on the main thread. It's now stored at 2048 pixels on its longest side. Photos already saved are left as they are.

## What I keep from it

The October problem wasn't the new tab, and it wasn't the pictures. It was a file that had quietly become a place to keep large things, at a time when nothing small read it. The tab was the first small reader.

What I wrote down for next time is a rule about where things go, not how to read them. If a picture ever needs to be in the history again, it goes in its own file, and the line holds just the name, the way snippet photos already work. Nothing large goes in a file the keyboard reads when it starts.

And I still don't know for certain that this was what happened on that person's phone. The message had no version and no device. I fixed what I could find in the code. The keyboard's guard now counts starts that don't finish and says at which step they stopped, which is how I'll know if something else is still there.

[ClipKeyboard is on the App Store]({app}). If your keyboard ever opens as the plain one with two buttons, it's telling you something went wrong. The next time you open the app, I'll hear about it too.
