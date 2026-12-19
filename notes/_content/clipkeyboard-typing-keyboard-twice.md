---
title: I built a typing keyboard twice, and lost it once without deciding to
description: My keyboard app could type letters for one month, then quietly couldn't for almost five. Nobody chose that. Bringing it back taught me how much is hidden in a single underlined letter.
date: 2027-04-11
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
On June 2 a tidy-up commit deleted 638 lines from my keyboard app, and its reason was perfectly true. Nothing used them. They were the typing keyboard, the part that let you write ordinary words, and nothing used them because four days earlier another commit had taken away the only button that opened it.

I make [ClipKeyboard]({app}), a keyboard for things you type over and over, like your address, an account number or a reply you keep sending. You save them in the app and they show up as keys. iPhones let you switch between keyboards with the globe key, so for a long time the idea was that you'd type with the built-in keyboard and flip to mine when you needed a snippet. This is about the two times I tried to make that flip unnecessary, and the stretch in between when the app lost the feature and nobody had decided it should.

## A keyboard inside the keyboard

On April 27 the keyboard got a second tab. One tab held your snippets. The other held a full set of letters: English, two-set Korean (the standard computer layout), and Cheonjiin, the Korean ten-key layout a lot of people grew up using on phones. In Cheonjiin there are only three vowel keys, a vertical stroke, a dot and a horizontal stroke, and you build every vowel out of them. Consonants share keys, and tapping the same key again moves through them. Key sizes copied Apple's keyboard, 42 points tall with 6 points between keys.

The next day the keyboard started opening on the typing tab by default.

Then the basics showed up missing, one by one.

![Cheonjiin taps run through the code before and after April 29]({img}/cheonjiin.png "I ran the app's own test runner against both versions of the code for this post.")

On April 29 Cheonjiin couldn't type "wa", one of the most common syllables in Korean. The table of stroke combinations was missing four compound vowels, so a word as simple as "neowa", you and, came out as a jumble. The test runner I wrote that day, which still lives in the project, had 37 cases. When I ran it again for this post against the code from just before the fix, five of them failed.

On April 30 I found that the number layer had no delete key. You could type a phone number and not remove a digit. The symbols layer was in the code too, with all its brackets and currency signs, but there was no key to reach it.

On May 25 there was a complaint that the keyboard stuttered and stuck when you typed fast. Every key press, in 45 different places, created a brand-new object to make the phone vibrate, and that start-up cost piled up when you typed quickly. I made three and reused them.

That's an ordinary month for a new feature. Things were getting fixed.

## How it disappeared

On May 29 I reworked the row of tabs at the top of the keyboard so you could pick an icon for each category. The commit message lists four things: the new icon setting, a link to it, keeping the categories in sync with the app, and removing an old tip.

The change itself also removed the tab that switched between snippets and typing. Along with it went the default, which since April 28 had been the typing tab. The message doesn't mention it.

Four days later, on June 2, a cleanup went through the keyboard looking for dead code. It found a typing keyboard view that was created nowhere, which was true, and deleted it, 638 lines. It kept a small piece that other code still referred to.

Neither commit did anything wrong by its own description. One reworked a tab bar. The other removed code that nothing called. Together they took away the thing the keyboard had been opening on for a month. The design note I wrote when it came back puts it in one sentence: it wasn't a decision anyone made on purpose. For the months in between, anyone who wanted to type a normal sentence had to switch to another keyboard.

![From April to November, with the stretch without typing marked]({img}/timeline.png "Dates from commits. 142 days between the tab disappearing and the keyboard coming back.")

The parts that build Korean syllables were never deleted. They lived in their own files with their own tests, so they sat in the project all summer, working and connected to no keys.

## Coming back as a real keyboard

On October 18 the typing keyboard returned, and this time it was meant to replace the built-in one, not sit next to it.

It came back with 23 languages, each laid out the way that country's iPhone keyboard is. German gets QWERTZ, French gets AZERTY, Russian gets its own Cyrillic rows, Turkish has its own layout, and Thai and Zhuyin take four rows. Under the keys sit different ways of turning presses into text: straight through for most alphabets, syllable building for Korean, Telex for Vietnamese, romaji to kana for Japanese, pinyin and Zhuyin for Chinese. A keyboard on iPhone can't draw outside its own rectangle, so the extra letters you get from a long press, and the choices for Chinese, appear in a strip across the top. The keyboard remembers whether you were on snippets or typing last time.

Two days later I fixed something I would never have noticed on my own. The letters looked thinner and paler than Apple's.

![The same letters at the two sizes the code produced]({img}/letter-size.png "Measured in the simulator against screenshots of the built-in keyboard.")

I'd set the letter size as a share of the key height, and taken the share from Apple's keys, which are 42.3 points tall. My keyboard panel was a little lower, so my keys were about 40.5 points, and the same share gave letters of 21 points instead of 22. To be sure, I drew the same letters at three weights and sizes from 21 to 23.5 points and compared each one with screenshots of the built-in keyboard, matching width, height and how much ink each letter used. Regular at 21 matched my old keys to the pixel, which told me the method worked. Apple's were closest to regular at 22. The weight was the same. The size was one point off. Now letters are 22 points whenever the key is at least 38 points tall.

## The underline

On October 27 Cheonjiin stopped depending on timing. Before, a consonant key cycled only if you tapped it again quickly, so slow typists ended up with two letters instead of one. Now a different key, or the arrow key, is what ends a cycle, and there's no time limit at all. The same day the keyboard started showing the syllable you're building with an underline, the way Apple's keyboard does, so you can see what's still changing.

Someone using it had reported that I underlined the whole word, while the built-in keyboard underlines only the syllable that can still change. Less than an hour after the underline went in, I narrowed it to that one syllable. The underline then caused bugs for three days.

- Two dots in a row in Cheonjiin are half of a vowel. I'd been showing them with an old Korean character that the system treats as part of a syllable, so it fused with the letter before it. Deleting it could take the previous syllable along, or bring back a letter you'd already removed.
- Typing fast, the keyboard asked the text field what was in front of the cursor and got an answer from a key or two earlier. It decided you had moved the cursor and started a new syllable, so one character that needed several taps got split in two. It now waits until your hand has paused for 0.3 seconds before checking.
- Typing "ani", the word for no, left only "ni". To commit a finished syllable, the keyboard released the underline, and the next underlined letter arrived before the release had finished and wrote over it.

![Typing a two-syllable word before and after the October 28 fix]({img}/ani.gif "A drawing of the order of events in the commit, not a recording.")

On October 29 there was one more. If you closed the keyboard, or sent a message and the field emptied, the text field committed the underlined syllable itself. The keyboard was still holding the same syllable and typed it again on your next key, so "annyeong" picked up a second "nyeong".

None of these happen without an underline. Showing which letter is still changing means the keyboard and the text field both think they own that letter, and every way they disagree turns into a typo. The built-in keyboard handles that so well that you never think about it.

The tests changed along the way. In April they were 37 hand-written cases. By October 28 they typed every one of the 11,172 possible Korean syllables on both Korean layouts, plus words with double final consonants and a thousand rounds of random typing and deleting. In November another set started hammering all 23 languages with random keys to see what breaks.

## What I can see now

Looking back at the gap, what stands out is how ordinary each step was. Reworking a tab bar is routine. Deleting code that nothing calls is good practice. The only signal that something people used had gone was a line missing from a commit message, and missing lines are hard to notice.

The keyboard you get today opens on whichever panel you used last. It types in the languages you choose under Settings, then Keyboard, then Input languages, starting with your own language plus English. It still doesn't autocorrect or suggest words. That's on the list of planned features you can read inside the app.

If you've been switching to another keyboard just to write the sentence around your snippet, you may not need to anymore. [ClipKeyboard is on the App Store]({app}).
