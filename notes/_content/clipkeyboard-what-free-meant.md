---
title: What "free" meant, seven times in eight months
description: I kept moving the free limit of my keyboard app up and down. It took until the end of September to see that I had been counting the wrong thing all along.
date: 2027-04-27
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
For two days in April, the free version of my keyboard app did not include the keyboard. You could save five things to type later. To press them from a keyboard, which is the only reason to save them, you had to pay. The keyboard came up as a padlock and a button that led to the purchase screen.

I make [ClipKeyboard]({app}). You save the things you're tired of typing, like an address, a greeting or an account number, and they become keys on a keyboard that works inside every other app. I call those saved things snippets.

![ClipKeyboard's keyboard and the list of snippets]({img}/app.png "Each key on the left is one of the cards on the right.")

On February 21 I added a one-time Pro purchase, and from that day I needed a sentence that began "without paying, you can". I rewrote that sentence seven times before the middle of October.

![The seven versions of the free rule, by date]({img}/seven.png "Seven rows, eight months.")

## Ten, then five, then no keyboard

The first version was a list of ceilings. A person who hadn't paid could keep ten snippets, two combos (a combo is a few snippets pressed in a row) and the last twenty things they had copied.

On the morning of April 22 I cut ten to five and two to one. Five minutes later, in the next commit, I put the keyboard itself on the paid side. People who had already paid, and people who already had snippets saved, were let through. Everybody new would see the padlock.

I can see how I got there. A table that compares free and paid needs rows, and "keyboard" makes a strong row. But the app is a keyboard. Everything else in it exists to put keys on that keyboard. A free version without it is a form you fill in and can't send.

On April 24 I took the lock off. A free user got the first five snippets on the keyboard, and a banner if there were more waiting. The commit lists what changed and doesn't say why, so I won't invent a reason here. It lasted two days, and that says enough.

## Ten again, minus four

On May 1 the numbers went back up: ten snippets, three combos, fifty clipboard items. Themes became free, so did the first five snippets with a picture, and a seven-day trial of everything appeared. The note I left in the code gives the reason: to give people time to find out whether the app was worth anything to them.

Then, on May 31, I made the first launch friendlier. A new install would start with four sample snippets already in place, so the first screen could show what the app does before you'd typed anything.

I didn't connect those two decisions for three months.

The limit counted snippets. The samples were snippets. So a person who had made nothing started at four out of ten. The real free allowance was six, and four of the five extra slots I had added in May "to give people time" were filled by my own examples before anyone arrived.

![A new user's ten slots before and after August 28]({img}/slots.gif "The save check from before and after, run one save at a time.")

It was worse on the keyboard. The keyboard cut the list from the front, and the samples sat at the front. Your own snippets were the ones pushed off the end.

I fixed it on August 28. The samples are told apart by their identity, not by their text, so editing a sample into something of yours doesn't cost you a slot, and deleting one doesn't win you a slot either. Five different places in the app counted toward the limit: the check when you save, the number in settings, a nudge in the list, the banner on the keyboard and a discount offer. I made all five count the same way, because one app shouldn't give two answers.

The comment I wrote above the new counting code is the plainest thing I have on the subject. If the samples count, the app is paying for its own advertising out of the user's pocket.

## Selling the wall in smaller pieces

While that mistake was still sitting there, I spent August making the wall easier to buy your way over.

On August 14 I set up a half-price offer with two chances to see it: once in the week after installing, and once when you were one slot away from the limit. I wrote the two messages differently. To someone who hasn't used anything yet, "you'll be blocked after ten" is a threat, not information.

A couple of hours later, past midnight, I added a small purchase that gave five more slots and nothing else. Going through the code before adding it, I found something waiting for me. The part of the app that handles purchases assumed, unless told otherwise, that everything I sell is a proof of Pro. The moment the small product went on the list, paying a few dollars for five slots would have unlocked lifetime Pro, and there's no way to take that back from someone who has it. I pinned the rule to the lifetime products by hand, and added the small one sixteen minutes later.

A month on, the small purchase had its own problem. It could be bought once. The path I'd described to myself as "add a little at a time" ended at fifteen slots, and a person who had just paid for five now found the lifetime price harder to accept. So on September 16 I rebuilt it as a pack you could buy three times, with a lower lifetime price for people who had bought packs. I also dropped the install-week discount that day. A discount before someone has seen what the app does mostly tells them the full price wasn't the real price.

By then there was a ladder: ten free, three packs, a reduced upgrade, a discount at the edge. Every rung of it was measured in the same unit, the number of things you've saved.

## Counting the other thing

On September 30 I threw the unit out.

The trouble with "ten are free" is where it puts the wall. It stands in front of someone who has saved ten things. I don't know if that person uses them. They may have typed in ten things on the first evening and never switched the keyboard on. Meanwhile somebody who saved their address, their email and one greeting, and presses them every day, never comes near it.

So the new rule counts presses. Until you've inserted something a hundred times, everything in the app is open, with no limit on anything. The count goes up each time a snippet goes into a text field, by whatever route. It never goes down, so deleting and making again doesn't reset it. And when the update arrived, everyone who already had the app started from zero.

![Three kinds of user under three versions of the rule]({img}/people.png "The old rules stopped the collector. The new one asks the person who uses it every day.")

The second half of the rule matters more to me. At a hundred, if you don't pay, nothing you made is taken away. Every snippet stays on the keyboard. The old limits come back only when you try to make a new one.

I wrote the reason into the design note that day. This keyboard is used inside other people's apps, in the middle of writing to someone. If a key that worked yesterday doesn't work today, nobody reads that as a payment notice. They think the app broke.

![Where the question comes, before and after September 30]({img}/wall.png "The app shows a card at 50 and 80, and asks at 100.")

There are three moments along the way and no more: a card at fifty that shows what you've used, one at eighty that says what stays the same afterwards, and at a hundred a receipt of your own use with the prices under it. A notice that's always on screen turns into wallpaper, and then the app starts to feel like an ad.

## The ladder comes down

On October 16 the purchase screen changed once more. It now shows two paid plans side by side. Plus lifts the limits on how many things you can make. Pro adds iCloud backup, a biometric lock for snippets you'd like hidden, and sync between devices, which is still marked as beta.

The slot packs came off that screen the same day, a month after I'd rebuilt them. People who bought them keep what they bought, and the code still honours it. Nobody new is offered a ladder, because there's no longer a wall for it to lean on.

Here's the sentence as it stands today. Without paying, you can use everything until you've inserted a hundred times. After that you keep every snippet you have, and you can make new ones up to ten snippets, three templates, three combos (the app calls them stacks now) and five with pictures, and the app remembers the last fifty things you copied.

The number in that sentence is the part I trust least. The design note calls a hundred "a starting point, not an answer", and I built it so I can move it without shipping an update. So the count of rewrites may not stay at seven. If you'd like to see where the hundred lands for you, [ClipKeyboard is on the App Store]({app}).
