---
title: When should an app ask again?
description: My journaling app asks how the thing you got stuck on went. For three and a half months it asked every day, whatever you answered.
date: 2027-04-24
app: Mochimo
page: Rebound-Journal
store: 6450388408
tag: mochimo
image: https://m1zz.github.io/Rebound-Journal/img/en/og.jpg
---
A friend asks how the thing you were stuck on went, and you say you forgot about it. That's a good exchange. Now picture the same friend asking again the next morning, and the morning after, with no memory of what you said. By the end of the week you'd be avoiding them.

My app did that from July 28 to November 14.

The app is [Mochimo]({app}), a journal you keep by talking with a small character. Its most important line is a question: "How did that go?" It's what the character says when you open the app and there's something you wrote down as stuck and never came back to. I've changed what the answers are, what they do, and when the question returns, five times. Each change was about the same thing, which is how often you can ask someone before it stops being kind.

![The home screen, with a question and four answers to tap]({img}/home.png "The question as it looks now, with sample notes.")

## Why it asks at all

The reason is in the commit from July 28. If you write down that something didn't work and nothing follows, the note hardens into an entry on a list of failures. Somebody has to ask, or the story has no ending.

The same commit set some limits. The character quotes your own words back, because if the app sums you up, the words become someone else's. It says no more than two things when you open the app, since a screen full of things to say is pressure by itself. And if you answer that you did it after all, the stuck note isn't overwritten. It's closed, and a new note is added beside it, so that the next time you're stuck in the same spot there's a record of how you got past it.

There were three answers that first day: I did it, not yet, and maybe later.

## Three answers, then four

They lasted until ten the next morning.

"Not yet" was hiding two different situations. If you forgot, the goal just wasn't in front of you. There's nothing to dig into, and an app that starts analysing it is inventing a fault. If you keep putting it off, that's different. It usually means the thing is still too big, and that's worth a conversation about making it smaller.

![Three answers on July 28 becoming four on July 29, and what each one does]({img}/answers.png "The answers on the first day and since. The right-hand column is today's behaviour.")

So "not yet" split in two, and only "I keep putting it off" leads into a conversation. "I forgot about it" gets a short, easy reply and the app moves on to today.

"I did it" changed too. It became "I did it, just didn't log it". The commit says that doing the thing and not writing it down is the most common case of all, and the old wording asked for it as if you were announcing an achievement.

## A button that did nothing

Eleven minutes later I removed an answer from a different screen.

The very first time you open the app, there's no goal yet, and the character's greeting had two replies under it. One was to go ahead and write one down, and the other said "Later". I'd added "Later" to give people a way out. Pressing it got you one line from the character and then nothing. With no goal, there was no other screen to go to.

The commit calls it decoration, and says that a button that does nothing teaches you to stop trusting buttons. Not pressing anything is already "later". The first screen has had one reply since.

I kept "Maybe later" on the follow-up question, and wrote down why: that one does something. It closes the question so that the app doesn't ask again this time.

"This time" is doing a lot of work in that sentence.

## It wasn't listening

It meant until tomorrow. The rule that decided whether to ask was short. Is there a note marked stuck, older than today, that hasn't been resolved? Then ask about the newest one. The only answer that resolved a note was "I did it". "I forgot" and "Maybe later" got a reply from the character and changed nothing the rule could see. Each morning it looked at the same note, found it unresolved, and asked.

I rebuilt the old rule and the later ones in a script and gave them the same note.

![A grid of sixteen days filling in to show when each rule asks]({img}/days.gif "The three versions of the rule, copied out of the app's history and run day by day for someone who opens the app every morning.")

Say you answer "I forgot about it" on the first day. Under the July rule you're asked on all sixteen days. There was no end date, either. A note from a month ago would have been asked about just the same.

The July commits say more than once that the app mustn't push, and that asking too soon is a kind of hurrying. Then for three and a half months the code repeated its question every day. The commit that fixed it, on November 14, begins "don't ask an answered question again the next day". The comment in the code is blunter: if you hear an answer and ask again the next day, it's the same as not having listened.

## Once, then three days, then never

The rule now keeps a count on each note of how many times it has been asked about.

- Any answer closes the question for that note. The exception is "Maybe later", which lets the app ask one more time, three days on.
- If there's a newer note about the same goal, the old one is never raised. The story has moved on past it.
- Anything older than two weeks stays where it is.

![The finished grid: sixteen asks under the first rule, one or two under the second]({img}/calendar.png "The last frame. Squares are days the app asks, and the number on the right is the total.")

The two-week limit has a reason of its own in the code. If you've been away, a queue of overdue questions coming up one after another turns the app into someone checking your homework.

That commit also changed what the question is about. If your stuck note included a next step, something like "leave my phone in the living room at 11:30", the character now quotes that and asks how it's going. Yesterday's plan is a better place to pick up from than yesterday's problem.

On November 27 I wrote the app's first unit tests, nineteen of them, and six are about this. Not on the same day. Not once the story has moved on. Three days' rest after "maybe later". Not after an answer. Not past two weeks. The newest note first. The line at the top of the test file says they check whether the promise not to nag is in the arithmetic.

## The goal nobody meant

The arithmetic covered stuck notes. It didn't cover goals.

The change on December 9 came from someone who wrote in. They had typed any old thing as their first goal, and the character was asking about it every day. The way to stop it existed, but it was through the menu, into the goal list, and a swipe on the goal.

![The old five-step route to dropping a goal and the new two-step one]({img}/exits.png "The upper route is the one described in that day's commit.")

So now, when the character raises a goal you haven't got to, one of the replies is "Stop asking about this". It's the same action as letting a goal go from the list, with the same check first, and your notes about it stay. It doesn't appear on a day you did the thing, because it would look odd next to a well done.

That exit had a hole in it. Six days later, a fix that came out of a round of testing dealt with it: a goal you'd let go could still come up on the home screen. If you'd done it earlier that day, the character congratulated you on it. If it had an open stuck note, the follow-up question still arrived. The rule now checks that the goal is still one of yours first. That's the bottom pair of rows in the grid.

## What it does today

One open question at a time. It asks once. If you say maybe later, it asks once more, three days on. After two weeks, or after any other answer, or if you've let the goal go, the app doesn't raise it again. The note itself stays in your list of notes.

Across the five changes the question itself hardly moved. What changed is how seldom it gets asked, and that one of the replies now tells it to stop.

[Mochimo is free to download]({app}), and three goals fit in the free version. If you tell it you forgot, it will leave it at that.
