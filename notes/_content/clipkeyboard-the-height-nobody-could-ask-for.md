---
title: Matching the system keyboard's height made mine worse
description: A keyboard on an iPhone isn't allowed to ask how tall the built-in one is. I found a way to measure it, matched it to the point, and squashed my own keys.
date: 2027-02-23
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
On an iPhone 15, the built-in keyboard takes up 336 points of a screen that is 852 points tall. Any app can find that out. It gets told every time the keyboard comes up. The one kind of program that can't find it out is another keyboard.

I make [ClipKeyboard]({app}), which is one of those. You save the things you type again and again, and they turn into keys you can press inside any app. When you switch to it from the built-in keyboard, the two should feel like they belong to the same phone. For a long time they didn't. Mine was a different height, and when it came up it visibly jumped.

It took me from the end of August to the middle of November to settle how tall it should be. The part I'm least proud of is the ten hours when I had the answer exactly right.

## A number from a bar that was gone

The height was a constant, 254. The comment next to it explained the sum: 200 for the main area, plus 54 for a bar at the bottom. The bar had been removed some time before. The comment on the very next function said so. Its 54 points had stayed behind in the number.

The jump had a cause of its own. I had asked for 254 politely, at a priority iOS is free to apply late. So iOS first stood the keyboard up at a height of its choosing, then noticed my request, and animated from one to the other. Every time the keyboard appeared, it showed a better height for a moment and then slid to mine.

There was already a line in the code marked as preventing this. I'd known about the symptom. I hadn't found the reason.

The second half was easy to fix: ask firmly, and the first layout is already the final one. The first half needed the real number, and a keyboard has nobody to ask.

## The ledger

A keyboard can't measure the built-in keyboard. The app it comes with can. The app is an ordinary app, and when you tap a text field in it, the built-in keyboard comes up and iOS reports its size.

So on August 30 I had the app write that size down in a small store that the app and the keyboard both read. I call it the ledger. It keeps one line per screen size and orientation, because the same phone has a very different keyboard lying on its side.

It refuses numbers it can't trust: the thin strip you get when a hardware keyboard is attached, an iPad's floating keyboard, anything under a fifth or over three fifths of the screen. I wrote the reason above that check. A wrong value in the ledger is worse than no value, because once it's in there, nothing replaces it.

For someone who hasn't opened the app yet there's nothing in the ledger, so the keyboard estimates from the height of the screen.

I couldn't see any of this working. The simulator wouldn't bring up a software keyboard that day, and the note at the bottom of the commit says so: not yet checked on a real phone.

## Eighty-five points I couldn't see

That night, on an iPhone 17 Pro with iOS 26, my keyboard stood 89 points taller than the built-in one. It was more wrong than before I'd started.

The cause was something iOS 26 does. Third-party keyboards used to draw their own globe key, the one that switches keyboards. Now the system draws a row with the globe and the microphone itself, underneath the keyboard's own view and outside it. A keyboard isn't told how tall that row is. The usual way to ask about such margins returns zero on every side.

So I measured it from the outside, using where Safari's address bar ended up. When I asked for 314.6 points, the whole keyboard came to 399.7. With no request at all, iOS gave my view 268 and the whole came to 353.0. The difference was 85 both times. It's a constant, added to whatever I ask for.

The ledger held the height of the whole built-in keyboard, and I had been asking for all of it as my own part. At 1:31 in the morning on August 31 I subtracted the 85. I measured again, and the gap was down from 89 points to 4.

## Ten hours of being exactly right

The next commit is from 11:25 the same morning. It opens with a quoted line: the keyboard has become too low, it's squashed.

![The three rules from two days in August, on three phones]({img}/rules.png "The three versions of the rule, copied into a script. The middle and right columns match the table I wrote down that morning.")

The line under it is the one I remember from this whole story. The arithmetic was right and the premise was wrong.

The built-in keyboard spends its whole height on keys. Mine doesn't. It puts a row of category tabs on top, and the snippets get what's left.

![ClipKeyboard's category row and keys]({img}/rows.png "From the app's keyboard preview.")

Give both keyboards the same total, and only mine loses a row of keys. And for the person holding the phone it was worse than a row, because the day before the keyboard had been 89 points too tall. They'd just watched all of that vanish.

![How four keyboards spend their height on the same phone]({img}/spend.png "An 852-point screen. The line marks the top of the built-in keyboard.")

So the rule changed its meaning. What the ledger gives me is no longer the height of my keyboard. It's the room the built-in keyboard gives its keys, and my keys get the same. The category row goes on top of that. My keyboard ends up taller than the system's by exactly that one row, and I decided that's correct, because it's drawing something the system keyboard doesn't have.

Two fences went round it: a floor, so six snippets are always visible on a small phone, and a ceiling at 55 percent of the screen, so the keyboard never covers what you're typing into.

The estimate was wrong in the same direction. I'd guessed 36 percent of the screen for people with an empty ledger. When I lined up real measurements from four iPhones, they ran from 37.1 to 41.3 percent. My guess was lower than every one of them, so those people had been getting a squashed keyboard from the first second. It's 39 percent now.

## Three heights and a dead slider

Two weeks later I stopped trying to pick one height for everybody. Settings got three choices. Same as system takes the category row out of the keys' share, so the total matches the built-in keyboard to the point and there's nothing to animate when you switch. Standard is the August 31 rule. Roomy adds one more row of keys.

The exact match that had squashed everyone came back as something you choose. Two reviews I'd had, one saying the keyboard was too big and one about a sudden change in size, were asking for the same thing.

While wiring it up I found that the old setting in that spot had never done its job. There was a slider called button height. Its value only fed the floor, and on any recent iPhone the floor never comes into play. You could drag it from one end to the other and the keyboard didn't move a single point.

## The keyboard that measured itself

In August, above the code that fills in the ledger, I'd left a warning. Never run this from inside the keyboard. It would measure itself, write that down as the system's height, and then build on its own answer.

At the end of October that's what was happening, by a route I hadn't thought of. The measuring runs in the app. But some people have no other keyboard switched on. When they tap a text field in my app, the keyboard that comes up is mine. The app measured it faithfully and wrote it in the ledger as the system keyboard. The next time, my keyboard took that figure and put its category row on top.

![The keyboard growing each time it appears, before and after the fix]({img}/ledger.gif "The ledger rule from before and after October 29, run six times on an 852-point screen.")

It grew by one row each time it appeared, until it hit the ceiling. This is why the keyboard had been taller for people without a second keyboard than for people with one. The 60 percent check from August didn't catch it, because a keyboard at 55 percent of the screen is a perfectly believable number.

Now the app doesn't write down a keyboard that is the height mine would be. And when it reads the ledger, it ignores anything over 45 percent of a portrait screen, which also repairs the ledgers that were already wrong.

## Forty-one, forty-six, forty-three

The same day I overcorrected. With the ceiling in mind, I lowered it from 55 percent to 41, the tallest the built-in keyboard gets. But the built-in keyboard is already at 39 to 41 percent on an iPhone, so my keyboard was now pinned to its ceiling all the time and the three choices had almost nothing left to choose between.

That lasted from 8:48 in the morning until 11:21 at night. The keys were too low. I put the ceiling back to 55 and added a floor at 46 percent.

![Floor and ceiling for the keyboard's share of the screen, by date]({img}/steps.png "Five versions of the fence in ten weeks.")

On November 1 the floor split by language, because by then the keyboard could also type, and at 46 percent an English layout on a Pro Max had more height than its four rows of letters could use. It's 43 percent for layouts with four rows, and 46 for layouts with five and for small phones. On November 11 the floor stopped applying to Same as system. The note for that change is one line: even the lowest setting was still tall.

So that choice does what its name says again. It took the whole autumn to get back to the height I had at 1:31 on a morning in August, and this time it's only for the people who ask for it.

[ClipKeyboard is on the App Store]({app}). The height setting opens on Standard, one row taller than the keyboard you already have.
