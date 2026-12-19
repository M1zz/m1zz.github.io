---
title: One sheet, two columns
description: My lecture app knew the exact minute of every question, and showed it as a dot. Getting the words next to the notes took until December.
date: 2027-01-04
app: LectureQ
page: LectureQ
store: 6794597095
tag: lectureq
image: https://m1zz.github.io/LectureQ/img/en/og.jpg
---
"How big should each step be? Who decides?"

That's a perfectly good question if you were in the room. Find it in a list a week later and it could be about stairs. It was written at 10:18 in a lecture on machine learning, just after the words "take small steps against the gradient", and without those words there isn't much left of it.

[LectureQ]({app}) is an app for that kind of question. You're listening to a lecture, something doesn't make sense, and you press a shortcut, type it in the plainest words you have, and go back to listening. Later you find the answer and write it down in your own words. The question above comes from the sample lecture I use for the app's screenshots.

From the first version, on July 25, 2026, every question had a place for its moment. The moment mattered enough to get a field on day one. It took me until December to put it where you could read it.

## The field nobody has time for

A moment is easy to want and hard to collect. In the first version there was a small box under the question that said "Time in lecture, for example 12:34, optional". It was empty.

Think about who was supposed to fill it in. You're in a lecture. You've already stopped listening to write one line. Now you're meant to look for a clock, read it, and type four digits and a colon, while the speaker carries on without you.

![The time field in July and in August]({img}/moment.png "A drawing of the box under the question. The words in it are translated from the first version, which was only in Korean.")

On August 5 I had the app fill in the current time when the box opens. You can change it, or clear it if you don't want one. If you save and keep writing, the next question gets its own new time. The computer had known what time it was all along, and for eleven days I'd been asking people to tell it.

## The block that wouldn't stay deleted

Notes in LectureQ are kept in blocks. A block has a start, a length, and whatever you wrote during it, so ten to eleven is one block and the hour after the break is another. Questions go on a line down the side, at the height of the minute they were asked.

That only works if there's a block to stand next to, so I'd written a helper. When a question fell outside every block, the app made a block around it. If you had a thought at 3:11 in the afternoon, long after class, you got a small afternoon block with your question on it. It covered the space before the first block, between two blocks and after the last one.

Then I tried to delete a block, and it didn't go away.

It did go, for an instant. The block disappeared, the questions from that hour had nowhere to stand, the helper noticed, and it built them a home. What came back looked like the same block, except that the notes in it were gone.

![Deleting a block in July, and in August]({img}/block-came-back.gif "The July rule run on the app's sample lecture. Deleting 11:10 to 12:00 brings back an empty block from 11:00 to 11:52.")

Each half of this was doing its job. Deleting removed the block. The helper looked after stray questions. What was missing was any idea that a person had wanted the block gone. Since August 5, once you delete a block in a lecture, the helper stops working in that lecture for good, and the questions that lost their block wait at the end of the last one you kept.

There was a smaller obstacle as well. The only way to delete a block was to right-click it, and nearly the whole block is a text box, which kept the right-click for itself. So now there's also a delete button in the block's settings, with a question first, because the notes go with it.

## Right about the minute, quiet about the words

By autumn every question sat at the correct minute. I could have called that finished. This is the main screen, and it's still the one you get today if you don't change anything.

![The main screen with the same question marked in three places]({img}/three-places.png "A real screen with the sample lecture, from October. One question, three places.")

Follow the question about the steps. Its words are in the list on the left. Its moment is a round mark on the line in the middle. Its answer is on the right, under the same words again. The notes that explain what a "step" is are in the middle too, next to the mark, and the mark doesn't say anything. To read the question together with what was being said, you have to match a dot on one column with a line in another, or point at the dot and wait for a label.

The extra views didn't help with that. There was a summary, a graph of which question led to which, a page of all the blocks in time order, and a page about what you hoped to learn. In July they were a row of ten icons at the top of the window. In August I folded most of them into one menu, and in September I took out the colours, badges and gradients. Each time the window got calmer, and the question still wasn't next to the notes.

I'd been tidying the screen around the problem. The app was good at knowing that a question belonged to 10:18, and it treated the job of showing you what 10:18 was like as yours.

## Somebody solved this on paper

There's an old way of taking notes by hand that students still get taught, called Cornell notes. You draw a line down the page, off to the left. Notes go in the wide column on the right. Questions and prompts go in the narrow one, level with the notes they're about. At the bottom you leave room to sum up what you learned.

I had all three of those. They were in three different places, and one of them was a pop-up window.

On December 7 I built the page. On the Mac there's a pale blue line down the sheet. Right of it are your notes, block by block. Left of it are the questions from that block, written out in full, in the order you asked them, each with its time. Follow-up questions are set in a little. What you learned is at the bottom.

![Questions moving from a list to their place beside the notes]({img}/into-place.gif "A drawing from the layout code, using the sample lecture. It starts as a plain list, then each question goes to the block where it was asked.")

None of the data had to change. The question that was a dot at 10:18 is a line of text at 10:18, and the sum that decides which block it belongs to is the one that used to place the dot. An iPhone is too narrow for two columns of text, so there the left side keeps the times and marks, and notes and questions take turns down the right.

## Two boxes for one thought

With the sheet in place, a few things started to look odd, and the checkboxes were the first.

When you'd worked out an answer, you typed it and ticked "Resolved". Then a second box appeared, "Include in What I Learned", already ticked. I'd added it because not every answer is worth keeping. But it meant that finishing a question asked you about filing, at the moment you'd just understood something.

On the new sheet there's one button, and it says "Answer and Resolve". If you haven't written an answer, it doesn't scold you, it puts the cursor where the answer goes. If you have, the question turns green and drops into what you learned at the bottom. If you'd rather not keep one, you can remove it later, when you're reviewing.

![The whole sheet, with cues on the left, notes on the right and learned answers below]({img}/one-sheet.png "A drawing of the Mac sheet with the sample lecture. Two of its four learned answers are shown.")

The six views I'd ended up with are down to two. One is the notebook. The other is review, where the questions you still haven't answered come first and the things you learned come after. The graph and the rest haven't been thrown away. They're in a menu, where you go if you want them.

## It's behind a switch, for now

I haven't made this the normal screen yet. For now it's a preview, on iPhone and Mac. Open Settings, then the page of upcoming features, and turn on the new design. It reads the same lectures and the same questions, and if you turn it off, the old screen is there with everything in it. On iPad and Vision Pro it isn't ready, so you won't see the switch there.

The first ten lectures are free, with the questions, the timed notes and the summary. [LectureQ is on the App Store]({app}) for Mac, iPhone and iPad.

As for the steps in the first paragraph, the sample lecture has the answer. You decide, it's called the learning rate, and around 0.01 is a good place to begin.
