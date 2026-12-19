---
title: We never measured the time you saved
description: My keyboard app told people how much time it had saved them. I rewrote the sum five times in four days before admitting it was a guess, and moved it off the top line.
date: 2027-04-03
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
Save your bank account number in my app and press it once. Until August 20, the app said you had just saved a few seconds. Save a greeting of the same length, press that, and you'd saved exactly as many. As far as the app could tell, not having to remember where your account number is and not having to type "thanks so much" were the same favour.

I make [ClipKeyboard]({app}), a keyboard for the things you type over and over. You save an address, an email, a tax number, and from then on each one is a key. The app keeps a record of how often you press them, and next to that it shows a second figure: the time you saved.

That second figure is what this is about. In four days in August I rebuilt the sum behind it five times, and the last change was to stop treating it as the headline.

![Six saved values under five versions of the formula]({img}/formulas.png "Orange marks the places where two different things got the same answer.")

## One line of arithmetic

The first formula was one line: the number of characters, divided by four, minus one. Four characters a second was my careful guess at how fast people type on a phone.

It only counted typing. And typing is the smallest part of what this app spares you. When somebody asks for your account number, the twenty digits take a few seconds. What takes the time is opening the banking app, getting past its lock, finding the account, copying it and coming back. My note from August 20 says the old formula counted the app's most useful case as its smallest.

So that evening I split one press into three parts. There's the time to go and get the value: nothing if it's in your head, 8 seconds if it's in another app, 20 if that app is locked, 30 if it's printed on something in a drawer. There's the time to type it, slower for digits than for words. And there's a few seconds of checking for values where one wrong digit is a problem. One second comes off the total for opening the keyboard and pressing the key, or a one-letter snippet would count as a gain.

Two rules went in with it. Every number was an assumption, so the screen had to show the assumptions, piece by piece, so you could look and think "that's generous". And where I had to be wrong, I'd be wrong on the low side.

## Too low is also wrong

That second rule lasted three days.

On August 22 I noticed the pieces didn't cover what happens after you've found the value. You press and hold, drag the handles, copy, switch back, paste. I added 8 seconds for that and moved the fetching times up from the short end of my range. The same day I found that the breakdown screen, the one meant to justify the total, printed every line under a minute as "0 min".

On the afternoon of the 23rd I went further. The note at the top of that commit says an inflated number isn't the only kind of lie. A number that's far too low hides what the app does.

My example was a GitHub token, the long random string developers paste in to prove who they are. It's 40 characters with nothing in it the app could recognise, so it was counted as plain text: 12 seconds of typing. Nobody types one. They open GitHub, dig through settings, make or find the token, copy it and come back.

I couldn't see that from inside the app. So I added a floor: any press saves at least 30 seconds, on the reasoning that if you bothered to save something, you didn't want to deal with it each time. An hour later I raised the floor to two minutes.

![The afternoon of August 23, commit by commit]({img}/afternoon.png "Six commits in under two hours. The grey ones come up further down.")

## What two minutes did

Raising the floor exposed things that were more wrong than the sum.

The first was about old records. The app wrote down the seconds at the moment of each press, using whatever formula it had that day. So a press from last week kept last week's price. Worse, the all-time total had always been worked out fresh. The same single press could be 9 seconds on this week's receipt and 30 on the all-time one. Two figures for one event on one screen means at least one of them is false.

The second was a hole. The app sorts values into kinds, and the kind decides the fetching time. But the kind was only filled in when a value arrived from the clipboard or the share sheet. If you opened the app and typed your account number in yourself, it had no kind at all, and the formula read "no kind" as "a bit of text from your head". Hand-typed account numbers, card numbers and passport numbers had been counted as greetings all along. I had split the world into five kinds and left most snippets outside them.

The third was something I'd promised myself. I had a test that said an account number must save more than twice what a greeting does. With a two-minute floor under everything, that would need the bank app to cost over four minutes, and I couldn't defend that number. I changed the test to check the order, not the ratio.

And under the new floor, almost everything came out the same. An email is two minutes. An address is two minutes. So is the token. Only values from a locked app or a physical document rise above it. I put a line on the breakdown screen saying the floor isn't measured, it's a minimum I chose, because by then that line was most of the total.

## The thing that didn't happen

Twenty-five minutes after the two-minute floor, I wrote the commit this article is named after.

"Time saved" is how long something would have taken that never took place. The world in which you did it by hand didn't exist, so I never timed it. All I had ever really counted was the number of presses. And the screen showed my guess in the biggest type and the one fact as a footnote.

![The receipt's total before and after]({img}/receipt.png "The count moved to the top. The time stayed, with the word estimate next to it.")

So the receipt's total changed from "27 minutes" to "32 times". The time is still printed, smaller, labelled as what it would have taken by hand, with "(estimate)" after it. I didn't remove it. A person feels something at "27 minutes" that they don't at "32 times". But the sizes now say which one I'd swear to, and a line at the bottom spells it out: the count is a real count, the time is an estimate.

![Five formulas, one count]({img}/press.gif "The estimates from each version of the formula for the same five presses. The count never changed.")

There turned out to be one place where the guess could be replaced with a measurement. When you create a snippet, you type its value into my editor. That's you, typing that kind of text, on that phone. So the app now times it, quietly and only on the device. It throws out anything pasted, ignores the pauses where you stopped to think, and uses your own speed in place of my four characters a second once it has seen enough.

## Showing it off

The reason I cared so much about this number is that I wanted people to show it to their friends.

On August 20, the same night as the three-part formula, I added a short vertical video for stories: the number rolling up from zero and holding at the end. On the 23rd, in the middle of that afternoon, I added a button that sent it straight to Instagram. It was gone 85 minutes later. It needed an ID from Facebook I didn't have, and it tied my code to another company's rules for the sake of one button.

The video stayed, and after 6:10 its caption changed. "Time saved by not retyping" became "If you'd done this by hand", with the real count beside it at the same size. A picture that travels to strangers is the worst place to dress a guess up as a fact.

Four days later I tried to make the time easier to picture, by turning it into things: kilometres run, songs, cups of coffee. The first version had lower limits and no upper ones.

![The same 141 hours as ramen, and then as marathons]({img}/ramen.png "Before and after each kind of comparison got an upper limit.")

For someone who'd used the app for a long time it offered 1,218 packs of instant noodles. That reads as a joke, and it makes the small honest line underneath harder to believe too. Now each comparison has a ceiling, with larger units above it to take over.

## What the tests hold

The floor is still two minutes today, and the receipt still leads with the count. I'd guess the two minutes will move again.

What I'd point to is the tests. Most of them don't mention a number of seconds at all. They check that a value you have to go and fetch is worth more than plain text of the same length, that the lines of the breakdown add up to the total, and that typing digits is never counted as faster than typing words. Those I can stand behind. The seconds are my best guess, and the app says so now.

[ClipKeyboard is on the App Store]({app}). On the receipt it prints, the biggest number is the one it counted.
