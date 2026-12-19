---
title: My practice account number read like a scam
description: For twelve days, the first thing my keyboard app asked a new user to do was copy a bank account number and send it. Someone told me how that looked.
date: 2027-02-13
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
For twelve days this autumn, the first thing my app was built to ask of a new user was to copy a bank account number and send it to someone.

It was a practice run. The number was made up, the chat was fake and nothing left the phone. None of that was on the screen. What was on the screen was a big button that said Account Number, and above it a line that said: "We saved an account number you might use often."

I make [ClipKeyboard]({app}). You save the things you're tired of typing, like an address, a greeting or an account number, and they become keys on a keyboard that works inside every other app. This is about the examples the app shows you, and the labels it puts on what you copy, and how two of them ended up looking like the start of a scam.

![The first copy step of the practice, in three versions]({img}/practice.gif "Drawn from the app's own wording. The account number was there from October 25 to the evening of November 6.")

## A number that belongs to nobody

An account number has always been the example I reach for. It's the thing people send most often and type least willingly, and one wrong digit sends money to a stranger. If a keyboard of saved snippets is good for anything, it's good for that.

So I had already thought hard about fake account numbers once. One of the app's starter templates is for people who get paid from abroad: pay this amount to this person, IBAN, SWIFT code, reference. In August I started filling in some of the blanks in the starter templates, so they'd work the moment you saw them. This one gets amounts like USD 500 and a reference like INV-001.

It does not fill in the IBAN, the SWIFT code or the name of the person being paid. The note I left in the code on August 22 gives the reason. If the app puts a sample IBAN there, you might take it for your own and paste it into an invoice. Then the money goes to someone else. So those blanks stay empty, and you can type into them straight from the keyboard.

![The sample transfer template with its filled and empty blanks]({img}/seeds.png "Amounts and references are the same for everyone. Bank details are always somebody's.")

That rule guarded against one mistake: you thinking a fake number was yours. Two months later I made the opposite one.

## Twelve days of practice

On October 25 I rebuilt what happens the first time you open the app. Instead of a tour, you got a white screen with one button on it. You tap it and it copies. You paste it into a message field. You press send and a bubble appears. Then you press the button again, and this time it goes straight into the field without the clipboard. The difference between those two moments is the whole app.

The button was an account number. In English it said Chase 110-123-456789. The animation before it showed a note that said "Pay to this account" and a chat message that said "Can you send me your account number?" And when you finished, the example stayed in your list, so you'd have one snippet to start from.

Then someone wrote to me. Read in order, the screens said: we saved an account number you might use often, now paste it, now send it. To them it looked like the app had found their account number and wanted them to send it somewhere. That's phishing.

They were right, and I hadn't seen it, because I knew the number was made up. I'd typed it.

## Fixing the words, then fixing the example

My first fix came on the morning of November 6, at 8:30. I changed the words. The copy step now said "A made-up account number, just for practice." The send step, which had told you which arrow to press, now said "It's just practice. Nothing is sent anywhere."

That evening at 9:53 I replaced the example altogether.

The commit says the trouble was the scene itself. Someone asks for an account number, and you answer with an account number. As I read it now, that's the shape of the message people are warned about, and a small grey line explaining that it's fake doesn't change the shape. The big bold button still said Account Number.

So I looked for something people really do send when someone asks, and that nobody minds being asked for. A delivery address for a present. The message became "Where should I send it?" The snippet became Delivery address, 12 Gift Street. Each language got a made-up street in its own country's style. In German it's Geschenkstraße 12. In French it's 12 rue du Cadeau. In Japanese it's a town called Present.

The next day I changed the order. The practice chat now starts with the other person's message arriving first: "I want to send you a gift! What's your address?" Your part is answering it. Before, you were sending a number into an empty chat, which is a strange thing to do. Now you're replying to a friend, which is the most ordinary thing a phone is for.

Looking back, the August rule and the November fix are about the same question: whose number is this? In August I worried you'd think the app's number was yours. In October I didn't notice you might think the app had found yours. Both mistakes come from a number that belongs to nobody being put in front of you as if it belonged to someone.

## The card that said "My"

The second time happened somewhere else in the app, and it took a one-star review.

When you copy something and then open ClipKeyboard, a card appears in the first slot of your list. It shows what you copied and offers to save it in one tap. Since June 2 it also guesses a title from what kind of thing it is. An email address becomes My Email. A phone number becomes My Phone Number. You don't have to name it.

In November someone opened the app after copying a number. iOS asked whether to allow the paste. Then the card appeared with a banknote icon, the whole number in large type, and the title My Account Number. The review called it a scam.

The guess behind that title was weak, and the code knew it. Anything that's 10 to 14 digits counts as an account number, with a confidence of 0.6 out of 1.

That rule has a history. In May the app was calling real account numbers phone numbers, because the phone check came first and took any 10 to 15 digits. On May 7 I split the phone check in two. Numbers that clearly look like phone numbers, with a plus sign or a Korean mobile prefix, go first. Then the account check. Then any long number that's left is a phone. That fixed the account numbers. It also meant that every long run of digits without a plus sign was now an account number. A US phone number written without +1, an order number, a tracking code. The card called all of them yours.

![The same six things, run through the rules before and after]({img}/rules.png "Run through a copy of the app's own rules. All the numbers here are made up.")

## Eight letters

Earlier that month, another label had gone wrong. The word "pokermon" showed up in the recent list as four dots and its last four letters, the way the app shows card numbers.

The app had decided it was a SWIFT code, the eight or eleven character code that identifies a bank. The check was only about shape. Turn the text into capitals, see whether it's eight letters and digits in the right places. Nearly any eight-letter word passes that. "Password" passes. "Homework" passes.

The November 12 fix looks at two more things. A real SWIFT code is written in capitals, and words people type usually aren't. And its fifth and sixth letters are the country the bank is in, so they have to be a real country code. "pokermon" is now just a word.

## What the card says now

On November 25 I changed what the card is allowed to claim. The rule that guesses the kind of thing you copied is the same as before. The card just uses its guesses more carefully.

If the guess is about money or identity, like an account, a card, an IBAN or a passport number, and the confidence is below 0.7, the card doesn't use it. It calls the thing Text and shows it as text. If the app is sure, the card uses the name but drops the "My", because an account number you've just copied is quite often someone else's. You're paying them. And it shows only the last four digits, the same way the keyboard and the recent list already did.

![The card before and after the fix]({img}/card.png)

There's a cost. A real Korean account number that you copy now shows up as Text, because the rule can't tell it from an order number with any confidence. You can still save it and name it yourself. I'd rather the app say less than claim something about your money that it can't back up.

![Seven dates where an account number showed up in the app's decisions]({img}/timeline.png "From May to November, most of the changes were about who a number belongs to.")

## The practice today

If you install the app now, a message arrives from a friend who wants to send you a present. You tap the button, paste, send, and your reply with 12 Gift Street appears under their message. Then you tap again, and it goes in without the clipboard at all.

When you're done, Delivery address is the one snippet in your list. It isn't anybody's address. You can delete it, or change it to yours, which is what it's there for. [ClipKeyboard is on the App Store]({app}) if you'd like to try the practice with nobody's money in it.
