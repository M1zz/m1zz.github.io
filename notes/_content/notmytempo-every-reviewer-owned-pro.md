---
title: Every reviewer already owned Pro
description: I changed a paid metronome into a free app with Pro and promised earlier buyers they would keep everything. The rule that kept that promise also handed Pro to every App Review tester.
date: 2027-03-09
app: Not My Tempo
page: HandsFreeMetronome
store: 6781537149
tag: notmytempo
image: https://m1zz.github.io/HandsFreeMetronome/img/en/og.jpg
---
On July 7 a new line went up on the app's web page. This was the last week to buy it as a one-time purchase. After that it would become free with a Pro upgrade, and everyone who had bought it would keep every feature forever.

By the morning of July 10, the first version that tried to keep that promise had come back from App Review. The reviewer couldn't find anything to buy.

I make [Not My Tempo]({app}), a metronome you control with your voice so your hands can stay on the instrument. Until early July it was a paid app. This is about the week it stopped being one, and the single line of logic that decided who had already paid.

## Who already paid

On July 9 the app split in two. The metronome itself, voice control and every accessibility feature stayed free. Three practice tools moved behind Pro: practice mode, the accent editor with its presets, and the chromatic tuner. Pro could be a yearly subscription or a one-time purchase.

That left the promise. People who had paid for the whole app couldn't wake up to find part of it locked. They also hadn't bought Pro, because Pro hadn't existed. Apple has no list of "people who bought the paid version" to look up. What it does have is a record of the first copy of the app each person downloaded. On iPhone that record carries the build number of that first download.

The paid versions had been builds 1 and 2. The free version with Pro would be build 3. So the rule I wrote that morning was short: if the first build you ever downloaded is lower than 3, you bought the paid app, and Pro is yours. The answer was saved on the phone once it came back yes, so it would never need asking again.

It's a good rule for the App Store. It was a bad rule everywhere else.

## The answer from the test store

Apple runs two stores. The real one sells the app to people. The other is a sandbox, where purchases use test money and nothing is charged. TestFlight builds run against the sandbox. So does App Review.

In the sandbox, the record of your first download doesn't hold a real build number. It says "1.0". The rule takes the part before the dot, gets 1, sees that 1 is less than 3, and decides you bought the app back when it cost money.

Every tester, and every reviewer, was a loyal early customer. Pro unlocked for them the moment they opened the app. The purchase screen appears when you reach for something locked, and nothing was locked.

![What the App Review tester saw, before and after July 10]({img}/review.gif "Opening the tuner is an example. Any of the three Pro tools went the same way.")

The rejection cited guideline 2.1(b): the reviewer couldn't locate the in-app purchases. They were in the app. They just weren't for sale to someone who already owned them.

## A warning I had already written down

The strange part is that the rule's own comment, from the morning of July 9, said this. It noted that TestFlight and the sandbox report the first version as "1.0", so testers would look grandfathered there, and that production values were real.

The comment treated it as a note about testers. App Review is also a tester.

Things got more confusing that afternoon, because the same rule caused a different problem in the builds I ran from Xcode. In those builds there's no App Store receipt at all. Asking for the first-download record then makes the system put up an Apple Account sign-in sheet, right on top of the purchase screen I was trying to test.

The fix at 16:46 was to skip the rule entirely in builds made for development. That made the sign-in sheet go away and the purchase screen testable. The comment on that fix mentions both the sign-in sheet and the "1.0", and says testers would otherwise all look grandfathered. But the skip only covered development builds.

![Two questions the July 9 fix treated as one]({img}/two-axes.png "Whether a build was made for development or for release is one question. Which store it talks to is another.")

It didn't. "Is this a development build" and "is this the real store" are different questions. App Review installs a release build. A release build skips nothing. It just happens to be talking to the sandbox, which answers "1.0".

At 22:52 the same evening, development builds started unlocking Pro by default, because I use the Pro tools every day and the purchase screen shouldn't block that. A launch flag puts the real gate back when I want to test buying. That made my own copy even less like the reviewer's.

## Asking the right question

The fix on the morning of July 10 is one line. Before the rule runs, the app checks which environment the first-download record came from. Only the real App Store counts. Anywhere else, the rule doesn't apply, and you see the same purchase screen as someone who downloaded it yesterday.

The build number went from 3 to 4, and it went back to review.

![Who got Pro for free under the rule at three points]({img}/verdicts.png "I ported each version of the rule to a few lines of Python and gave it the same five people. Orange means the result was wrong for that person.")

Writing the rule out as a table, the way it reads above, is the thing I should have done on July 9. Each column is a version of the rule. Each row is a kind of person who opens the app. The person the whole feature was for, someone who bought the paid version, gets Pro in every column. It was never at risk. Everything that went wrong happened in the rows for people who don't exist in the real store at all.

## Prices that arrived one at a time

The same two days had a smaller version of the same mistake, in the part of the purchase screen that shows prices.

When the screen opened, it asked Apple for the two products, the yearly plan and the one-time purchase. That morning, the request could come back empty without counting as an error. The screen sat on "Loading prices…" with nothing to tell it to stop. The 16:46 change treats an empty answer as a failure: it says prices aren't available right now and offers to try again, and it asks again when the screen opens with nothing to show.

An hour later I found the half-way case. New products don't appear everywhere at once. One can be ready while the other isn't. The app was only asking again while it had nothing. If it had one product, it kept that one and never asked again, so the second option stayed hidden until the app was closed and reopened. At 17:52 it started asking again whenever it had fewer than two.

![What the purchase screen showed as products arrived]({img}/products.png "From the purchase code on July 9 before and after the two changes.")

Both are the same shape as the review problem. The code assumed the answer it got was the whole answer.

## Where it lives now

Two weeks later the purchase code moved into a new structure, and the rule came along unchanged: production only, first build lower than 3, the answer saved once it's yes. The comment above it now explains the review rejection in a few lines, so the next time I touch it I'll read why the store check is there before I'm tempted to tidy it away.

The promise on the web page was that people who paid keep everything. As far as the rule goes, they do. Whether any earlier buyer ever found Pro locked anyway is something the commits don't record.

[Not My Tempo]({app}) is on the App Store. The metronome and the voice control are free.
