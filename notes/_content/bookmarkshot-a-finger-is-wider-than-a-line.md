---
title: A finger is wider than a line of print
description: My app lets you underline a photo of a book page and keeps only that sentence. The first version kept twice as many words as you touched.
date: 2027-01-02
app: Bookmark Shot
page: BookmarkShot
store: 6792787106
tag: bookmarkshot
image: https://m1zz.github.io/BookmarkShot/img/en/og.jpg
---
Take a photo of a book page and look at it on your phone. The lines of print are now about 13 points apart, where a point is the unit a phone measures its screen in. When my app works out what your fingertip is touching, it allows 10 points in every direction. That's a band 20 points wide, sliding along lines that are 13 points apart.

So you can't touch one line. You can aim at one, and you'll get its neighbours too.

I make [Bookmark Shot]({app}) for people who'd rather not write in their books. You photograph the page, run a finger over the sentence you like, and the app keeps that sentence as text, with the book and the page number. The finger is the whole idea. A phone can already read a page. What it can't know is which part of it you cared about.

![The same sentence underlined in the first version and in the version two days later]({img}/swipe.gif "The page is my own sample text. I ran the app's reading and picking code from July on a Mac, with an imaginary finger that follows the lines perfectly.")

## Twice what you touched

The first version, from July 20, was as short as it sounds. Take a photo, let the phone find the words, swipe.

When the phone reads a page it gives you back each word and a rectangle saying where the word is. The app watches your finger, and whenever the finger comes within 10 points of a rectangle, that word turns yellow.

For this article I wrote a page of sample text, tilted it the way a page tilts when the other hand is holding the book, and put it through that July code. The sentence I was after has 22 words. The app picked 44.

Every stroke had collected the line above and the line below. That finger was a perfect one, too. It was a program moving along the exact middle of each line. Yours would be doing this on a train.

There was an eraser from the first day, so you could rub out what you hadn't meant. But an eraser has the same width as the finger.

## Boxes that don't tilt

The size of the finger was half of it. The other half was the shape of the rectangles.

They stay level. If a word runs downhill, its rectangle can't lean with it, so it grows taller until the whole slanting word fits inside. On a tilted page all the rectangles grow like this, and they start to overlap the words above and below.

![Word boxes on a tilted photo overlap, and on a flattened page they don't]({img}/boxes.png "The rectangles the phone returned for my sample page, before and after flattening.")

You can see why a careful finger doesn't help much on the left. There are places on that page that belong to two lines at once.

## Flatten first

On July 22, two days after the first version, a step went in between the photo and the finger.

The app looks for the page in the picture and puts a dot on each of its four corners. If it has guessed wrong, you drag the dots to where they belong. Then it pulls those four corners out to a rectangle. The desk, your thumb and the other page are cut away, and the lines run level.

![Four dots on the corners of a tilted page, and the page pulled out flat]({img}/corners.png "The corners here were found by the same kind of request the app makes to iOS.")

This does two jobs. The rectangles shrink back to the height of their words. And since the page now fills the space the desk used to take up, everything is bigger. On my sample the lines went from 13 points apart to 18.

That alone brought the 44 words down to 24. There were still two strays, one at each end of the sentence, a word from the line before and a word from the line after.

I should say what four corners can't do. They describe a flat sheet that's been photographed at an angle. If the page curls down into the spine, the corners know nothing about the curl, and it stays in the picture. It helps to press the book open.

## A smaller finger

The same update let you pinch to zoom in, up to six times. That sounds like the ordinary thing to do, and on its own it wouldn't have solved the problem.

The catch is what the 10 points mean. If the app measured them on the page, then zooming in would make the words bigger and the touch area bigger along with them, and you'd be exactly as clumsy as before, only closer.

So the allowance is divided by the zoom. At twice the size, the app allows 5 points on the page, and at four times, two and a half. Your finger hasn't changed, but relative to the print it gets finer the closer you look, like a pencil that sharpens itself.

With the page flat and the zoom at two, the count on my sample page is 22 words out of 22, and the text matches to the last full stop.

I tried the zoom without the flattening as well. At three times the size, on the tilted photo, it still picked 28 words, and they were in the wrong order.

## The wrong order

Too many words is the part you notice. A tilted page also shuffled them.

Look again at the text the July 20 version produced. "About a kettle or a door" comes before "out with one small sentence". The sentence has been cut into lines and put back together wrong.

It comes from the rule that puts the lines in reading order. Two pieces of text at nearly the same height are treated as sitting side by side, and the one further left goes first. On a level page that's what you want. "Nearly the same height" is measured against the height of the rectangles, though, and a whole line of print that runs downhill has a very tall rectangle. On my sample page, lines that were 13 points apart came back in rectangles 45 points tall. By that measure, each line and the next were at the same height.

I tilted the page one degree at a time to see when it starts.

![How many lines are read out of place as the page tilts from 0 to 12 degrees]({img}/order.png "The July 20 reading order, run on the sample page at thirteen angles.")

Up to four degrees, nothing goes wrong. At five, two lines change places. At seven, not one of the twenty lines is where it should be. Seven degrees is not a bad photograph. It's a photograph taken with one hand.

Flattening the page first brings every one of those angles back to zero. The release notes from July say the letters look clearer and bigger. They don't mention that the step was also keeping sentences in one piece, which may be the more useful half.

## What if you can't swipe

All of this is about making one gesture more exact, and the gesture has a bigger flaw. Some people can't use it at all.

If you use VoiceOver, the iPhone reads out whatever is under your finger. Sliding your finger is how you explore the screen, so it can't also be how you underline. And a photo of a page, read out loud, is just "image".

On October 29 each line of the page became something VoiceOver could land on. You'd hear the line, double-tap, and it was underlined. That opened the door, but the unit was wrong. Printed lines end wherever the paper ends. To get my 22-word sentence you'd have to take three lines, and they'd bring along two words from the sentence before and six from the one after.

![Choosing by line brings extra words, choosing by sentence doesn't]({img}/sentence.png "The sample page split both ways. Pink words came along without being asked.")

So on November 21 the page got a second form. Next to Swipe there's now List. The app joins the lines together, splits the text where the sentences end, and shows them one under another. You tap the one you want. With VoiceOver on, that's where you start.

I'd built it for people who couldn't see the page, and the note I left in the code says it's also for anyone who can't be bothered to swipe. The list is the only version of this where your finger can be as wide as it likes.

## Two ways to say "this one"

I've kept both. The list only knows whole sentences, and what you want from a book is sometimes four words out of the middle of one. The finger can do that, now that it's thin enough.

In both cases the reading happens on the phone, and the photo of your page isn't sent anywhere. You end up with the sentence and the page number, and the book goes back on the shelf with nothing written in it.

[Bookmark Shot is on the App Store]({app}), and it's free for your first 10 books and 100 sentences. The corner dots will usually land by themselves. If they don't, they're worth the two seconds, because a straight page is most of what makes a finger accurate.
