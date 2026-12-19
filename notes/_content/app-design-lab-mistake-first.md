---
title: I gave learners the right answer, then asked what was wrong with it
description: My design workbook asked people what felt off about a screen. For its first four days, nothing was off, because I'd handed them the corrected one.
date: 2027-01-06
app: App Design Lab
page: HigGym/app
store: 6808132576
tag: app-design-lab
image: https://m1zz.github.io/HigGym/app/img/en/og.jpg
---
Here's an exercise from a lesson I wrote in August. You're on the last page of a checkout. Type a few digits of your card number, go to another tab, and come back. What happened to what you typed?

Nothing happened to it. There was no other tab. The screen I had put in front of you was the good version of that checkout, the one where the tabs had been taken away so nobody could lose a card number.

I make [App Design Lab]({app}), a workbook for learning how app screens are put together. Each lesson takes one decision, such as where a button goes or what may be cut off when space runs out, and lets you use a small working app to feel the result. That's the idea, at least. It took me a while to let anybody feel anything.

![The same instructions on the two versions of the checkout screen]({img}/lesson21.gif "Lesson 21, drawn from the code of its two screens. The old lesson gave you the left one.")

## A catalogue with moving parts

It began in July as a web page of notes on toolbars, tabs, sheets and text. By August it had 68 entries, and every one came with two good examples and two bad ones, in words.

The first version of the app, on August 18, added working examples of all 68, plus a series of a hundred mistakes boiled down from the bad examples. You could open almost anything and poke it. You could also do what people do with a catalogue, which is look at a page, agree with it, and turn to the next one.

Three days later I rebuilt it around a course. A lesson had five steps in a fixed order. Use a screen, with a small task. Write down what you noticed. Read the reason next to your own words. Compare the good screen with the bad one. Write down what you learned.

The writing was the part I cared about. In the notes for that change I put the reason plainly: an answer you read first feels like something you already knew. So the explanation had to wait until step three, after you'd committed to a sentence of your own.

I was careful about the explanation. I wasn't careful about the screen.

## Nothing to notice

The screen in step one was the corrected one. Always. I had a theory for it, and it's still there in the history of the code: hold a screen that follows the rule first, and later you'll recognise what's missing from the one that doesn't.

Then step two asked what you'd noticed.

Think about what there is to notice. You were asked to make three notes using one hand. The button was right under your thumb. You made three notes. A well-placed button doesn't announce itself, and a person who has just had no trouble has nothing to write.

Some of my questions tried to get around this by asking you to imagine. If Delete and Sort had been up there too, what might you have hit? If copying were blocked, what would people end up doing? Those aren't questions about something you did. They're a quiz about something I was thinking.

![Three questions before and after the change]({img}/questions.png "Lessons 3, 7 and 16. The left column is my translation, since the app was only in Korean then.")

And the later lessons were stranger than that. I'd put a sample answer in pale grey in the box where you write. By August 25 there were 23 lessons, and for this article I went back through those samples and checked which screen each one was talking about.

![Grid of 23 lessons coloured by the screen their sample answer described]({img}/twentythree.png "My own sorting of the text as it stood on the morning of August 25. In all 23, the learner had been given the fixed screen.")

Fourteen of them described the broken screen. "The badge still said 1 after I'd read everything." "The amount stopped at ₩1,284,0…" The person reading that had just watched the badge go down to nothing, and had read the amount in full.

In three lessons the task itself couldn't be done. Lesson 13 told you to press the Compose tab in the middle, and the good version doesn't have one, because the whole lesson is that writing isn't a place. Lesson 22 told you to change the quantity behind the payment sheet, and the good sheet blocks exactly that.

When I wrote those lessons I was picturing the mistake. The app was showing the cure.

## Broken on purpose

On August 25, about an hour after adding the last ten lessons, I turned it round. Step one now hands you the broken screen. I rewrote the tasks, questions and sample answers of all 23 to match.

Changing which screen appears is a tiny edit. What it does to the steps around it isn't.

Step two can finally ask a straight question. It also says that if nothing felt wrong, you can write that. I wanted that in bold, because the places you walk straight past are the ones step three most needs to point at.

Step three has to begin with a confession. It tells you that the screen you just used was the version that breaks the rule, and that if something felt off, this is why. Without that line, people do a very natural thing with a clumsy screen, and decide that they're the clumsy one.

Step four used to open on the broken side. It now opens on the fixed one, since that's the side you haven't met.

![The first four steps of a lesson in the app]({img}/steps.png "Lesson 1 in the App Store pictures. In step one the new note button is at the top right, out of reach. A few labels have been trimmed since.")

Lesson 8 needed a little more honesty than that. Its mistake is a full-screen page with no way to close it, and if you really hand that to somebody, they're stuck in your app. There was already a red dashed button on it for getting out. Now the question owns up to it: that's an emergency exit this course added, and what would you have done without it?

## The lesson that wouldn't go wrong

A broken screen also has to actually be broken, and I'd got that wrong as well.

Lesson 11 is about large text. A delivery address is forced onto one line and allowed to shrink. When somebody turns their text size up, the line runs out of room and the end of the address disappears, which is the part with your floor and door number.

I'd built that demonstration earlier, for the series of mistakes. When I went to make a lesson of it on August 21, I found that turning the text up did nothing at all. The address stayed whole at every setting.

I had written the text at a fixed size. Text like that ignores the reader's setting completely. My example of what goes wrong with large text had never shown large text.

![The same address at four text sizes, with a fixed font and with one that follows the setting]({img}/bigtext.png "Worked out with the lesson's own rule on one phone width. Fonts and widths are close to the app's, not exact. This is the English address, which is longer and gives up sooner than the Korean one.")

Even after the repair, the Korean address needed the very largest setting before anything got cut, because the shrinking hides the problem until it can't. The lesson now sets that size for itself.

The rest of the app had the same fault. On August 25 I counted 442 places where the text had a fixed size, in an app with whole chapters telling you not to do that. They all follow your setting now, apart from the little phone drawings, which are pictures.

## Giving it away again

Having worked out that the answer should come last, I then leaked it.

The app has a quiz, and part of it is made from those good and bad examples. Each one was stored as a single line, with the example, a long dash, and the reason. The quiz cut the line at the dash and showed you the first half. In late September I removed every long dash from the project, for the sake of the writing, and the dash inside the cutting code went with them. From then on the code was looking for nothing, and it never found it.

So a question that should have read "a large title on a chat screen, good or bad?" arrived with its reason attached: the conversation gets pushed down from the very first screen. It took me eighteen days to fix. The two halves are now stored separately, so there's nothing to cut.

## How much to say first

I can't keep the secret completely. Since October, the first time you open the app, a short introduction tells you that the first screen of each lesson breaks the rules on purpose. I added that because somebody who doesn't know will reasonably take it for a bug and leave.

So you know something is wrong. You don't know what, or whether you'll catch it, and I think that's still worth having. Then you write a sentence, and the app puts its own sentence next to yours.

The first three lessons in [App Design Lab]({app}) are free. The first one opens on a notes app with its most-used button in the far corner, and it's supposed to be there.
