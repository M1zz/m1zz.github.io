---
title: Six ways to mark a key in 43 minutes, and then none
description: One evening I changed what my keyboard draws on a key six times. The marks spread to the app, disagreed with it, and ended up behind a switch that is off.
date: 2027-02-04
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
At 10:22 on the night of May 25, the keys on my keyboard had little letters and symbols in their corners. At 10:42 they had nothing. At 10:56 they had coloured borders. At 11:02 the borders were dashed and dotted, and each key had a tiny shape in its corner. At 11:05 the shapes were gone again.

That's one evening. The question behind it took until July to settle, and the answer I settled on was to show nothing unless you ask.

I make [ClipKeyboard]({app}), a keyboard for the things you type again and again. You save your address, your bank account number or a stock reply once, and from then on each one is a key. You press it and the text goes into whatever app you're in.

## Four kinds of key in one small rectangle

Most keys just type their text. Three kinds do something more, and you'd want to know before you press.

- A **template** has blanks. Press it and the app asks you for the customer's name or the date before it types.
- A **combo** holds several values in order. The first press types the first one, the next press the second.
- A **secure** key is locked. It asks for a PIN first.

All four have to fit in a key about as tall as a fingertip, two keys to a row, with a title that might be "Morning check in". The space for anything else is a corner, or an edge, or nothing.

![The same four keys drawn under each rule from May 25 and today's default]({img}/marks.gif "I drew these keys myself, following the rule each commit describes. The last frame is what you see today.")

## One evening, nine commits

Here is that evening as the commit log has it.

![Commit times on May 25 between 22:20 and 23:08]({img}/evening.png "Every commit that changed a key's marks or the row above the keys. Times are when each was committed.")

Each of those commits opens with the word "Feedback" and one sentence about what was wrong with the version before. Reading them in order is like watching someone push furniture around a small room.

At 10:28 the heart for favourites and the padlock for secure keys became letters, so all three kinds wore the same style of badge: T in purple, C in orange, S in grey. The reason given was room. A letter in a square took less space than a symbol, and the space was wanted for the title.

At 10:37 the letters went too. Each key kept one small symbol in its top corner for its category, and the title was allowed to use two lines. Anything else about a key, the commit says, can be seen by holding it down.

At 10:42 the corner symbol went. The commit puts the change in one line: "the key shows only its title". It also removed a split key I'd built for snippets with a template attached, which had a plain half and a "+ Template" half.

Running alongside all of this was a fight for height. The keyboard is short, and every point spent on anything but keys is a point of keys you can't see.

![Points of height used by a row of keys and by the category row, before and after]({img}/rows.png "Values from the code that evening. The category row ended up folding away entirely at 22:48.")

At 10:31 the row of category buttons above the keys went from 28 points to 22. At 10:48 it folded away behind a button, and the keys themselves went from 56 points to 44. People who had already set their own height kept it.

## Fourteen minutes of nothing

So at 10:48 the keyboard was the cleanest it had ever been: titles on plain keys, nothing else. It lasted until 10:56, and the commit that ended it says exactly what was missing. "There are no symbols or badges in the key, so you can't tell a template, a combo and a secure key apart."

The answer that time was the edge of the key. A template got a purple border, a combo an orange one, a secure key grey. Purple, orange and grey were the colours the T, C and S badges had used half an hour earlier, and the commit says so: someone who had learned the letters could read the borders straight away.

The same commit brought back the split I'd removed at 10:42, in a different shape. A snippet with a template attached now appeared as two keys side by side, the plain one and the one with a purple border. You could see both choices without a "+" button.

At 11:02 the next problem arrived in the same tone. Colour alone isn't enough for someone who doesn't see those colours apart. So the borders got patterns as well: solid for a template, dashed for a combo, dotted for a secure key. Each key also got a 6-point shape in its corner, a circle, a diamond or a square.

At 11:05 the shapes went. The dashes stayed.

## The app was telling a different story

The keyboard isn't the only place your snippets appear. The app shows them as large cards, and the app had its own ideas.

![What colour, symbol and border meant on each date, in the keyboard and in the app]({img}/meanings.png "From the commits. For six days the same combo was orange in one place and blue in the other.")

On the cards, colour filled the whole card, and it meant the kind. Templates were purple and combos were blue. In the keyboard, as of that Monday night, combos were orange. So a combo you saved was a blue card in the app and an orange outline in your keyboard, and nothing told you those were the same thing.

On May 31 I turned the cards around. Colour now meant the category you'd put a snippet in, and the kind moved to a small icon in the top left, with the category's own symbol in the top right. Just after midnight on June 2 I had to move the template icon again, because sitting next to the category symbol it was being read as part of the category. Nine minutes later the cards got the keyboard's borders: purple solid, orange dashed, grey dotted. The code comment above them said they were "exactly the same" as the keyboard's.

They were the same because someone had copied them by hand, and they stayed the same only as long as nobody edited one copy without the other. On August 5 I put the rules in one file that both the app and the keyboard read, and wrote down why at the top: with two copies, changing one side makes them drift apart without a sound.

## Switched off, then switched off again

On June 9 the marks got a switch in settings, and the switch was off for new people. It wasn't off for everyone, though. Two things could turn it on without you touching it.

The first was an older setting for category symbols. When the new switch arrived, anyone who had explicitly switched that older one on was carried over, so their keys kept their marks. The second was the iPhone's own Differentiate Without Color option. If you had that on, the marks were always shown, whatever my switch said.

There was also one mark that ignored the switch completely. The padlock on secure keys was drawn on every one of them, on every keyboard, all the time.

On July 14 I went the other way. The padlock moved behind the switch. Plain key borders moved behind it too, so by default a key was its background and a soft shadow. And the carry-over from the old setting, the commit says, had been bringing symbols back for some people, so the app switched the marks off once for everybody. Turn them on in settings, the note says, if you want them.

The Differentiate Without Color exception survived that day by name. Two days later, inside a much larger redesign, it was taken out everywhere. That commit gives no reason. Since then the marks follow my switch and nothing else.

## What survived

The colours didn't. In November someone reported that they'd changed the keyboard's colour to blue and the borders on some keys stayed a pinkish purple. They were template borders, and the purple had been fixed in the code since that night in May. Now a template's border is whatever colour you picked for the keyboard. The kind is told by the line: solid, dashed or dotted. The 11:02 idea for people who don't see colour well turned out to be the part that could carry the meaning alone.

Here is the keyboard as it ships, with the switch at its default.

![The keyboard today, with plain keys and a combo showing its step counter]({img}/now.png "The keyboard from the App Store screenshots. Only the combo shows anything, and that's a counter, not a mark.")

It looks a lot like 10:42 on May 25. The one thing on these keys apart from a title is the combo's arrow and "1/3", which tells you which value the next press will type. That isn't a badge saying what kind of key it is. It's the key telling you where it is in its list.

There's one screen where I decided the kinds must show whatever the switch says. When you bring in a pile of snippets at once, the app shows a preview of the keys they'll become, and a combo there always shows how many steps it has. The comment in the code explains it in one line: on that screen, telling snippets from combos is the reason the screen exists.

Everywhere else, I let the title do the talking. If you'd rather see the lines, the switch is in [ClipKeyboard's]({app}) settings, and the dashed ones are still the combos.
