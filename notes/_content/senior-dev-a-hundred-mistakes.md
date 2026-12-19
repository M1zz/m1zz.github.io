---
title: A hundred mistakes, one at a time
description: In my checklist for junior developers, a tick means you've done the thing wrong. It took me nine months to write that on the button, and a few mistakes of my own.
date: 2027-01-26
app: Road to Senior Dev
page: JuniorDevMistakes
store: 6759643878
tag: junior-dev-mistakes
image: https://m1zz.github.io/JuniorDevMistakes/img/en/og.jpg
---
"You haven't started yet. Experience your first mistake!"

That's what the progress screen says when you open it on day one. Get all the way to the end and it says, "Congratulations! You've experienced every mistake!" I can't think of another checklist that congratulates you for committing passwords to the code (number 25), deploying on a Friday afternoon (71) and never testing a backup (80).

[Road to Senior Dev]({app}) is a list of a hundred mistakes junior developers make, in ten categories of ten. Each one is explained in three parts: what happens, what to do instead, and what you learn from it. Then there are four questions to ask yourself, and your answers collect in a journal. The first thirty are free.

All hundred were there in the first commit, on February 25. What I kept getting wrong was smaller. The app never made it clear what a tick meant, and it made you work to get from one mistake to the next.

![Ten categories, a list with ticked mistakes crossed out, and the journal of answers]({img}/app.png "Screens from October 28, with sample answers.")

## What does this circle do?

On most lists a tick means finished. Here it means "I've made this one". That's the odd idea the whole app rests on, so you'd expect it to be spelled out somewhere near the thing you tap.

It wasn't. Open a mistake and there were two small icons in the top corner. One was a bookmark. The other was an empty circle, with no words. Tap it and it turned green, and a badge saying "Experienced" appeared in the header. So the app did tell you what the circle was for, once you'd already used it.

In the list, a ticked mistake went grey with a line through it, which is how every to-do app says done. If you read number 14, nodded, and ticked it because you'd read it, nothing on the screen would have told you that you'd just confessed to something.

The circle stayed in that corner until November 17. Then it came out, and a wide button went in at the bottom of the screen, where a thumb can reach it. It says "I've made this mistake."

![A small unlabelled tick in the corner in October, and a wide button saying I've made this mistake in November]({img}/tick.png "Left, a real screen from October with my outline. Right, a drawing of the new layout.")

It's a sentence you can answer. Yes, I have, or no, I haven't, and either way you can move on.

## Number 14

About moving on. On February 26, the day after the first commit, I added paid plans. Seven of the ten categories got a lock, and there was a screen for buying, a settings tab, the code that talks to the store, and an app icon. All of it went in as one commit that touched fifteen files and added 825 lines.

Number 14 in the app is "Changing a lot of working code all at once." Its example, which had been in the app for a day by then, is someone who changes ten files and five hundred lines in one go and then can't tell which change broke things.

What broke was the first tap. You'd open a category, tap a mistake, and nothing would happen. Go back, come in again, and it would open. To add the locks I'd changed how a category opens, and that left two different ways of saying "go to this screen" inside one stack of screens. They didn't get along.

I fixed it on July 1, a little after half past ten at night. The fix was a few lines: every destination is now declared in one place, in one way. The commit that fixed it touched two files. Number 14 recommends that too.

## A hundred squares

Nineteen minutes after that fix, the progress screen changed.

It had shown ten bars, one per category, each with a name and a score like 7/10. When a category was full, its bar turned green. As a way of showing progress there was nothing wrong with it. But a bar that's seven tenths full can't tell you which three are missing, and it makes ten separate mistakes look like one quantity.

So the bars were replaced with a grid, ten squares by ten. Each square is one mistake and each row is a category in its own colour. Tick number 14 and the fourth square in the second row fills in.

![Ten progress bars beside the same 23 ticks as squares in a ten by ten grid]({img}/grid.png "The same 23 ticks, drawn both ways in the app's colours. Which squares are filled is made up.")

The names went, and so did the scores. You can still see both on the first screen, where every category card has its own little bar. What the grid has is a place for each mistake, and a hundred of them fit on a phone without scrolling sideways or shrinking to dots.

The count took longer to settle. By October the screen said 23 three times: in the big ring, on a card underneath, and again above the grid. At the end of November the second and third ones went.

## Twenty taps for ten mistakes

The other thing that changed on November 17 was the way through.

Until then, if you wanted to read the first ten mistakes in order, you opened the category, opened number 1, read it, went back to the list, opened number 2, read it, and went back. That's twenty taps for ten mistakes, and nine of them are "back". Do the whole hundred like that and it's 218.

![Dots counting taps, twenty to read ten mistakes by the old route and ten by the new one]({img}/taps.gif "Counted from the order of the app's screens, starting on the first screen.")

Now there's a "Next" button beside the big one, and the page changes to the next mistake where it stands and scrolls back to the top. The first screen has a card called "Continue", which opens the first mistake you haven't ticked. With everything unlocked, starting from nothing, that's a hundred taps for a hundred mistakes. I don't expect anyone to do it in one sitting. It's there so that reading one more costs one tap.

The same day brought a search box, because sometimes you know exactly which mistake you're in the middle of making.

## Asking before it forgets

There was one more thing in that day's commit, and it could pass for number 101.

The journal is the part you write yourself. Next to each answer there was a small, pale bin. Tap it and the answer was gone, with no question asked. And if you were halfway through writing one and swiped the page down, that went too. An app that asks you to think carefully about what went wrong could throw the thinking away with one stray finger.

Now it asks first in both places. If you haven't typed anything, the page still closes without a fuss. The bin is bigger too, and so is the circle in the list: you can hit it anywhere in a 44-point square, where before a slightly off tap would open the page when you only meant to tick the row.

None of these changes touched the mistakes themselves. The hundred are the hundred from February, and so are the questions, with more languages around them. What's changed is that you can get to the next one, and that the button tells you what you're admitting to.

If you'd like to see how many are yours, [Road to Senior Dev]({app}) is on the App Store. I'm down for number 14.
