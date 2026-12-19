---
title: I saved coordinates nobody ever saw
description: For four months my sticker app wrote down exactly where you put each stamp on the page, then drew it somewhere else. Finding that out changed how I cleaned up.
date: 2027-02-11
app: Punching
page: StampCamera
store: 6779659029
tag: stampcamera
image: https://m1zz.github.io/StampCamera/img/en/og.jpg
---
Between June and October, if you hung a stamp on a wall in my app, the app wrote down where your finger was. Not roughly. It kept the page and two numbers, how far across and how far down, and my tests checked those numbers to four decimal places. They survived restarts. They were saved to disk every time.

Then the wall drew your stamp in the next empty square, in the order you'd added it, as if you had never touched the page at all.

I make [Punching]({app}), a camera that cuts stickers out of what it sees. You shoot, you get a sticker, and it goes into a sticker book that doubles as a sticker pack in Messages. This is about the books and the walls, and about the week in June when I couldn't decide what a page was.

## Five words for one thing

The first version, on June 7, had one screen for everything you'd made. Its title was "My Collection". The next day I added books, so stamps went into a stamp book. The day after that I added walls. A wall, which the app called an exhibition, was where you hung the stamps you liked best, picked out with a fan of cards you could swipe through like a hand of hwatu.

The screen that held the books and the walls together was called the gathering. That's four words in three days, and I wasn't done. The app was only in Korean then, so the words below are my translations.

![Five words for a group of stamps, with the dates they first appeared and what happened to them]({img}/words.png "Counted from the app's own text, commit by commit. Four of them are gone.")

The strangest one is "collection". On June 9 it still meant all your stamps. There was a button that said "back to the collection", meaning off the wall and home again. By the early hours of June 10 the exhibitions had been renamed, and "collection" meant a wall. The same word had swapped sides in less than a day.

Later that morning the gathering screen was split in two by a switch at the top, books on one side and collections on the other. On June 12 the stamp books became sticker books. The Korean word means something like a collecting box, and the English version of the app calls it a book. Stamps also stopped leaving the book when you hung them on a wall, so a wall became more like a playlist than a shelf.

From then until October the app had three words on screen for ways of grouping stickers. Sticker books, collections, and the gathering screen that showed them both.

## Five layouts in under three days

The words were the part you could see. Underneath, the wall changed shape even faster.

![Five ways the wall laid out stamps between June 9 and June 11]({img}/layouts.png "Each one is from a commit. The times are when it was committed.")

On June 9 a wall was a list. You dragged stamps up and down to change the order, and that was all.

Early on June 10 it became twelve slots to a page, three across and four down. A slot could be empty, so you could leave gaps. You could swap two stamps. There was always one blank page after the last one, waiting.

Just after midnight on June 11 the slots went, and a wall became a free page. You picked a stamp from the fan, kept it in your hand, and tapped anywhere to put it down. Each stamp now stored a page number and an x and a y. Thirty-six minutes later I added a switch to each wall, so you could pick between free and tidy.

That evening, at 17:49, I took the free layout out. Every wall became three by four, in order, again. The commit says "free layout removed" and nothing more. The same commit also replaced the page-curl animation with plain swiping, and moved dragging a stamp to a long press because it had been fighting the swipe. I don't know if that was the reason. The record doesn't say.

What the record does show is what I didn't remove.

## The part I left behind

Taking out a free layout should mean taking out the free positions. I took out the code that drew them. I left the code that saved them.

So from the evening of June 11, the wall worked like this. You picked up a stamp and tapped a spot on the page. The app took your spot, kept it inside the page margins, and wrote it down. Then it drew every stamp in the order it had arrived, twelve to a page, and your spot was never read again.

![Five taps on the left, saved with their positions, and five stamps on the right, drawn in order]({img}/tapped.gif "The same five stamps under the app's real rules. Stamp 3 was tapped right at the edge and saved a little further in.")

It even went further than that. If you hung a stamp from a menu, without tapping a spot, the app made one up. It put the first one about a third of the way in and each later one a little further down and to the right, so they wouldn't sit exactly on top of each other. Nobody ever saw them sitting anywhere.

The page number had the same fate. Swipe to the third page, tap, and the stamp was filed as being on page three. The wall drew it after the last stamp, wherever that happened to be.

None of this broke anything, and that's why it lasted. Nothing crashed. The order was right and the stamps were there. The tests were green, because the tests asked whether the positions were saved and loaded back correctly, and they were. Not one of them asked whether anything on screen used them.

## Finding it in October

I didn't find it by looking at the wall. I found it by trying to make the app smaller.

On October 21 I sat down and wrote one page about what Punching is for. It's a camera for moving stickers, and every feature has to help with one of three jobs. You tear a sticker off, you keep it, and you use it. Anything that didn't fit was to be hidden in settings, made automatic, or removed. The same page has a table of words. One column is the words people are allowed to see, and one is the words to stop using. "Collection", "exhibition", "gathering" and "stamp book" are all in the second column.

That meant the walls had to go into the books. Before moving anything I had to know what a wall held that a book didn't. So I went through what was actually stored and what was actually drawn, and wrote the answer into the plan in one line. Collections only save x and y, and the screen draws them in order, three by four.

That one sentence decided the rest. If the positions had been used, folding walls into books would have meant throwing away people's layouts, and I would have needed a free page in the books first. Since they weren't used, there was nothing to throw away. What a wall really gave you was two things. One was the paper behind the stamps, which came in ten styles. The other was an order you had chosen by hand.

## Moving the walls into the books

The update did it once, the first time the new version opened.

![The old walls file next to the new books file and the renamed copy]({img}/files.png "What the app does with the old file. The field names are real, the values are an example.")

Every wall became a sticker book with the same name. If you already had a book with that name, the new one got the word "collection" added in brackets. The stickers on that wall moved into it, because you had picked them by hand, and that choice was the one to keep. The paper and the order came across. The pages, the x's and the y's did not.

Then the old file was renamed, not deleted. It's still there on every phone that had walls, under a new name, and no part of the app reads it. I left it so the move could be undone by hand if I'd got something wrong.

What you can do now is in one menu. On any book, "Decorate Freely" lets you pick the paper and hold a sticker to drag it into a new place in the order. "In order taken" puts it back the way you shot them. That's everything a wall actually did, in the place you already were. Changing the order is part of the paid Plus plan today, but an order that came across from a wall stays as it was, whichever plan you're on.

The same day, the gathering screen went, along with the collections tab, the wall, the fan of cards, the sheet for making a new collection, and the button on each sticker that hung it on a wall. The filters in a book went from six to four. Nineteen tests about walls were replaced by eleven about decorating and moving. Pressing back from a book now takes you to your list of books and not straight to the camera, so you always know where you are.

![A sticker book today, three by four on cream paper]({img}/book.png "A sticker book today. The stickers are cut from sample photos.")

## Where the free page went

I didn't pretend the idea was bad. Sticking things wherever you like, a bit crooked, is most of the fun of a sticker book made of paper. So it went onto the list of features the app says are coming, in plain words: stick anywhere on a page. It has its own name in the code and it's still marked as planned.

When it comes back, it won't come back as a number nobody reads. It has to start from what you see, because the last time I started from what was saved.

That's the lesson I took, and it's a small one. A test that checks something was saved is not a test that it mattered. For four months I had a feature that was complete underneath and missing on top, and everything I used to check my work said it was fine.

Making stickers, keeping them in books and sending them is free in [Punching]({app}). What a book stores about a page now is the paper and the order, and you can see both.
