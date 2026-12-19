---
title: The entry I deleted came back
description: My journaling app warned that a deleted note couldn't be brought back. Then it brought it back. There were two reasons, and I had already met both.
date: 2027-03-25
app: Mochimo
page: Rebound-Journal
store: 6450388408
tag: mochimo
image: https://m1zz.github.io/Rebound-Journal/img/en/og.jpg
---
When you delete a note in my app, it stops and asks first. "Delete this note?" Under that, in smaller letters: "Once it's deleted, it can't be brought back." You press Delete, and the note goes.

Until December 15, the app could undo it anyway. Close the app, open it again, and the note you'd got rid of might be sitting in the list where it had been.

The app is [Mochimo]({app}), a journal you keep by talking with a small character. People use it to write down the things that didn't go well: the alarm they turned off, the snack at midnight. That's the kind of note someone might want gone, and it's the kind I was bringing back.

![The notes screen, with a menu of three dots on every note]({img}/notes.png "The list of everything you've written, filled with sample notes. Delete is behind the three dots.")

There were two separate ways for it to happen. I had run into each of them before, in another part of the app, and fixed it there.

## A note lives in two places

The note you see on the screen is a copy held in the phone's working memory. The real one is in a file. When you change something, the screen changes first, and the file is brought up to date afterwards.

Apple's storage system will do that second step for you. You don't tell it to save. It notices that something changed and writes it down a moment later. My app had relied on that everywhere since it was rebuilt.

A moment later is fine until the app stops existing inside that moment. It can crash. The system can end it to free up memory. You can swipe it away yourself. Whatever was waiting to be written is lost, and nothing tells you.

![A note deleted on screen but still on disk when the app closes, and the same steps after the fix]({img}/comeback.gif "A diagram of the two copies, before and after the fix.")

For a note you've just written, that means the note is missing next time. For a note you've just deleted, it means the opposite. The file never heard about the deletion, so the file still has the note, and the file is what the app reads when it starts.

## A rule from May 2025

The second way is older, and it only affects people who have used the app for a long time.

Version 1 of the app kept its notes in one kind of storage. In May 2025 it moved to a newer kind. The old notes had to come along, so a piece of code ran every time the app opened. It compared the two stores by ID and copied over anything the old one had that the new one didn't. If you run it twice, nothing gets copied twice. It was a sensible rule for moving house.

It also ran forever. The old store was never emptied, and the code never stopped looking at it. So think about what "the new store doesn't have this note" means a year later. It could mean the note hasn't been moved yet. It could also mean you deleted it last night. The rule can't tell those apart, and it treats both as the first.

I copied the old rule and the new one into a small script and ran them on the same three notes.

![A table of three old notes under the old rule and the new rule, with one deleted]({img}/rules.png "Both rules as they are in the code, moved into a script. Under the old one, note B returns on every launch, however many times you delete it.")

A note written in version 1 couldn't be deleted in version 2 at all. You could remove it as often as you liked, and it was back the next time you opened the app.

## I knew this in September

The odd part is that on September 28 I wrote the problem down in plain words.

That day I added a button in the settings that erases everything. It asks twice, and makes you type a word before it'll go ahead. At the top of the file that does the erasing there is a warning I left for myself. It says that unless the old store is emptied as well, the copying code will bring the old notes back on the next launch. Then it says: a deleted note coming back to life is the worst failure this feature can have.

So erase-everything empties the old store too. That was the right fix for it, and it's still how it works.

The delete button on a single note had been there since July 29. It has the same problem, on a smaller scale, for the same reason. That day's commit doesn't touch it.

## And the other half in November

On November 25 I spent a day reading the whole app for places where it could crash or lose something. I couldn't read the crash reports that day, so I read the code.

One of the things I found was the saving. The note in the list for that morning says that nowhere in the app is a save ever requested, so anything written just before the app dies is gone. I added a small function that writes to the file immediately, and called it everywhere you put something in: finishing a conversation, editing a note, adding a goal, and so on.

![A list of eight actions and the day each began saving immediately]({img}/saves.png "Counted from the three commits. Seven actions got the immediate save on November 25, and deleting got it three weeks later.")

I even opened the delete function that morning. A different bug lived there, where the app could crash if the note had already been removed by another window, and I added a line to guard against it. The line that saves went into seven other places and not into that one.

The comment on the new function says "what the user wrote is written down on the spot". Everything in that day's notes is about losing words. Deleting isn't writing. But a deletion is a change like any other, and it waits in the same queue.

## December 14

A round of testing ended on December 14 with a verdict of fail. One of the reasons was a deleted note that had come back.

The fix went in at two in the morning on the 15th, and it closed both doors at once. Deleting a note now saves immediately. And the copying code runs once. When it has finished, it sets a mark and never opens the old store again.

There was one awkward case. Somebody updating from the old rule has no mark yet, and may already have deleted old notes. If the new code simply copied everything one last time, it would bring those back as its final act. So it reasons like this. The original copy was saved all at once. If even one old note is present in the new store, the move has already happened, and anything missing is missing because you deleted it. In that case it copies nothing and sets the mark.

The test I wrote for it is two lines long. With old notes A and B and an empty new store, copy both. With B present and A absent, copy neither.

I should be honest about one thing. The commit names both causes, and I don't have a record of which one the testing actually hit. Both were real holes, and both produce exactly this symptom.

## Nineteen months

![Six dates from May 2025 to December 2026]({img}/dates.png "From the commit log.")

The rule that caused half of this was written in May 2025 and was reasonable for its week. It went wrong by staying on duty after the move was over. I'd come within one screen of it in September and within one line of it in November.

Both times the fix went into the place where the problem had turned up, and stopped there. In September the question that would have caught it was who else deletes. In November it was what else, besides writing, changes the file.

As I write this, the fix is a few days old, so the version in the store may not have it yet. [Mochimo is free to download]({app}), with room for three goals before you need Pro. The box that asks before deleting still says what it said before, that a deleted note can't be brought back. As of December 15 the app agrees with it.
