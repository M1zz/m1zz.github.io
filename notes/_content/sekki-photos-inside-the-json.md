---
title: My food diary was saving every lunch it had ever seen, every time
description: The app quit while you photographed a finished plate. The camera looked guilty. The real weight was a 370 MB file that got rewritten whole each time you saved a meal.
date: 2027-02-09
app: Sekki
page: RoutineCamera
store: 6755164924
tag: sekki
image: https://m1zz.github.io/RoutineCamera/img/en/og.jpg
---
The commit I made just after midnight on September 11 starts with three numbers from one iPhone 16. A file of 370.8 MB. Another file of 313.8 MB. And 1.89 GB of memory, which is what my app had been using at its worst moment.

The app is [Sekki]({app}), a food diary made of photos. You take a picture before you eat, and if you like, another one after, so the two side by side show how much you actually ate. The problem I was chasing was about that second picture. The app would quit while you were photographing an empty plate.

That points at the camera, and the camera did have problems. But the three numbers above are about something else. They describe a diary that had been saving every photo it had ever taken, all over again, each time you added one more.

## A diary in one drawer

iPhones give every app a small, convenient place to keep settings. You hand it a value and a name, and it saves it to a file for you. It's built for things like "dark mode: on".

Sekki kept the whole diary there. Every meal record went into one list, the list was turned into text, and the text was stored under one name. A meal record included its photos. Not a link to the photos, the photos themselves, written out as text inside the record. Writing a picture as text makes it about a third bigger.

That works on day one. On day one the list is three records long.

Every time you saved a meal, the app turned the entire list into text again, photos included, and the phone rewrote the entire file. Save your lunch in month four and you rewrite month one's breakfasts.

![Three numbers from one phone]({img}/numbers.png "From the commit that fixed it. The old copy is explained below.")

The 370.8 MB was that file. The 313.8 MB was a copy of an older version of it. At some point I had moved the diary to a shared place, so the home screen widget could read it. The moving code copied the old data across and never deleted the original. Nothing read that copy, and it sat on the phone taking up nearly as much room as the real diary.

The 1.89 GB was the price of saving. To write 370 MB of text, the app needs the records, the photos inside them and the text it's building, all in memory at the same time.

## The photos I had already shrunk

The odd part is that I had already worked on photo size. On July 14 I made the app shrink photos before uploading them to friends: 1024 pixels on the long side, compressed harder. The note on that commit says it cut what was sent by ten to twenty times.

That was the copy that went over the network. The copy the app kept for itself was still the full photo, and the camera was set to the largest size the phone could take. On a phone with a 48-megapixel camera, the code comment written during the fix says, one picture could come close to 10 MB.

So I'd made the trip smaller and left the luggage at home the same size.

## Picking the moment it dies

The crash makes sense once you put it next to the file. You photograph your finished plate. The app saves the meal. Saving means rewriting hundreds of megabytes, with memory climbing towards two gigabytes. At some point iOS decides the app is using too much and stops it.

There was evidence of that on the phone too. Next to the diary file sat several half-written temporary files. The phone writes the new version somewhere else first and swaps it in at the end. Those leftovers were saves that had started and never finished, because the app was gone before the swap.

The same commit also fixed real camera bugs: taking a picture from a camera output that wasn't connected, a second tap on the shutter while the first was still being handled, and settings changed from more than one place at once. The record doesn't say which of these caused which quit. The storage was the part that grew worse every day you used the app, and the part I'm writing about.

## Taking the photos out

The fix was to stop treating photos as part of the record. Each photo is now its own file, with a name made from the day, the meal and whether it was before or after, like 2026-09-10_lunch_before.jpg. The record keeps only that name.

![How much one save writes, before and now]({img}/per-save.png "Sizes from the app's own record format. Before September the camera shot at full size, so real photos were usually much bigger than this sample.")

The old cost grows with every photo you've ever taken. The new cost is one photo and a list of names, and the list stays small. The first launch after the update moved every existing photo out into its own file without re-compressing it, and deleted the forgotten copy.

New photos are saved at 2048 pixels on a side, and the camera now shoots at the smallest size that can produce that, not at 48 megapixels.

## Three steps, in that order

Moving photos into files creates a new problem. Before, a save was one thing: it happened or it didn't. Now there are photo files and a list that points at them, and the app could be stopped between the two.

So a save happens in a fixed order. First the new photo files are written. Then the list is swapped for the new one. Only after that does the app delete files that nothing points to any more.

![The three steps of a save, and what's left if the app dies at each one]({img}/steps.gif "The order a save follows now, from the code that writes the diary.")

Stop the app during the first step and the old list is untouched and still points at the old photos. The new photo is a stray file nobody refers to, and it's cleaned up next time. Stop it during the second step and you get either the old list or the new one, complete, because the swap is a single replace. Every photo either list mentions is still on disk, because nothing has been deleted yet. Stop it during the third and you have the new diary plus some leftovers.

There is no point at which the list names a photo that isn't there. If a photo file can't be written at all, the photo stays inside the record the old way and the failure goes to the log. A meal is never left pointing at nothing.

## What the big fix didn't fix

I'd like to say that was the end. It was the start of three months of smaller work, most of it about the same weight showing up in other places.

The first one was nearly as dangerous as the original bug. On November 3 I found that if the app failed to read the saved diary, it started with an empty one. The next save then wrote that empty diary over the real one. The commit points out exactly when that would happen: after an update that changes how the diary is stored. I had just done one of those in September. Now a diary that can't be read is kept beside the new file, under a different name, instead of being overwritten.

![The fixes that followed, from September to November]({img}/after.png "Most of these move heavy work off the part of the app that draws the screen.")

The rest were about freezing rather than losing. An app has one line of work that draws the screen and responds to your finger. Anything slow put on that line makes the whole app stop. Sekki had a lot of slow things there. On November 6 the app lock, saving to the photo library and the food analysis came off it, and thumbnails stopped being unpacked from full photos every time a grid cell was redrawn. On November 7 saving the diary moved to its own queue, and the app now finishes any waiting save before it goes to the background. On November 20 I found saves and sync steps that failed without saying anything, and made each one leave a record. A record of habits that couldn't be read had been able to start empty and then sync that emptiness to iCloud.

On November 28 I moved the last big job, the photo work you trigger yourself. Printing the date stamp onto a fresh 2048-pixel photo, shrinking a 48-megapixel picture picked from your album, and compressing the final image had all been running on that same line, once for every meal you logged.

On December 6 I went through the crash reports that had come in from an older version. They were all in code I had already changed by then: saving to the photo library, the app lock and the food analysis.

## What a meal costs now

Saving a meal now writes one photo and a short list of names, away from the screen, in an order that can be stopped at any point. The photos are files you could count. The diary is a list you could read.

The forgotten copy is gone. The temporary files that used to pile up next to the diary were the phone's way of telling me a save had been cut off, and the new order doesn't leave any that matter. If you open [Sekki]({app}) after a year of lunches, saving today's costs about what saving the first one did.
