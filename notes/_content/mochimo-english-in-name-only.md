---
title: An English app in name only
description: I gave my journaling app an English name and English release notes. Inside, every word was still Korean, and there was nothing to translate.
date: 2027-02-05
app: Mochimo
page: Rebound-Journal
store: 6450388408
tag: mochimo
image: https://m1zz.github.io/Rebound-Journal/img/en/og.jpg
---
At six minutes past four on July 29, I made the name under my app's icon change with the phone's language. Twenty-six minutes later I had finished writing its release notes in English. Anyone who read those notes, set their phone to English and tapped the icon would have found that the name was the only English word in the app.

The app is [Mochimo]({app}), a journal you keep by talking with a small character. It asks how something went, you answer, and it remembers. Back in July it was called ZinggumDol, a Korean word for a stepping stone, and the character was a pebble. This is about how long it took to get from an English name to an app that speaks English, and why the gap couldn't be closed by translating.

## The name was the easy part

The name took one commit. An iPhone app has two names tucked inside it, and I set both, because some system screens use the second one and would have gone on showing the old name. The widget is a separate bundle that doesn't inherit anything from the app, so it got its own copy.

Then I wrote the English release notes. I didn't translate the Korean ones. I wrote them again, because phrases like "what you touched and what went quiet" need explaining once they leave Korean.

While I was doing that, I caught myself avoiding something. The Korean notes mention screens by name. In the English notes I described what each screen does and left the names out. The commit says why: an English reader would see those names in Korean on the screen, so an English name in the notes would be a name they couldn't find.

I added a line to the release checklist that afternoon. Opening an English listing tells people the app supports English, and right now only the name does. Then I left it there for six weeks.

## Two pictures in the screenshot folder

On the night of September 9, I merged the rebuilt app into the old one. The old screens, things like settings and the passcode, had picked up English half an hour earlier. The rebuilt part, which is the whole conversation, had not.

Fifteen minutes after the merge I took the Korean store screenshots, six of them. Then I ran the app with the language forced to English to take the English set, and saved two pictures in the English folder. The note beside them says they are not screenshots. They are evidence.

![The home screen entirely in Korean and a settings screen half in Korean, half in English]({img}/evidence.png "The two pictures I filed on September 10, pulled back out of the project's history. Both were taken with the app's language set to English.")

The home screen is Korean from top to bottom. The settings screen is stranger. Its top half, which came from the rebuild, is Korean. Its bottom half, which came from the old app, says "Set passcode" and "Daily reminders".

## There was nothing to translate

Apple's tools collect every piece of text in an app into a catalogue, with one row per sentence, and a translator fills in the other columns. My pebble's lines weren't in the catalogue. There were no rows for them.

That's because the pebble didn't have sentences. It had parts. When it reminds you of something you wrote, it takes a time ("a few days ago"), the name of your goal, a few of your own words, and glues them into a line. And Korean needs one more part in the middle, a particle that marks the goal as the thing being talked about. It has two forms. If the goal's name ends in a consonant it's "eul", and if it ends in a vowel it's "reul". The app can't know in advance what you'll call your goal, so a small function looks at the last letter and chooses.

![The same sentence built for three goals in Korean, then in English]({img}/particle.png "The app's particle rule, copied into a small script and run on three goal names. The English lines come from the catalogue as it is today.")

A sentence that gets assembled like that only exists while the app is running. The catalogue never sees it. And even if it had, an English sentence doesn't go in the same order.

![The four pieces snapping into a Korean sentence, then rearranging for English]({img}/assemble.gif "The Korean line is glued left to right. The English one puts your words before the goal and has no use for the fourth piece.")

So the work wasn't translation yet. First the app had to stop building Korean sentences when it wasn't speaking Korean.

## Forty-two minutes

The second commit that night landed forty-two minutes after the evidence. It changed three places where sentences get assembled.

The particle function now returns nothing at all outside Korean. The comment I left there says that a stray particle in an English sentence reads as a broken sentence, and it does.

The pebble has two voices in Korean, a polite one and a casual one, and every line was written twice by hand. English has no such split. So outside Korean the app always takes the polite line, uses it as the key to look up a translation, and hides the setting that lets you choose.

The third change was deciding what "speaking Korean" means. The obvious test is the phone's language, and it's the wrong one. A phone set to French, running an app with no French, shows the app in its home language, which here is Korean. If I'd dropped the particles for that person, I'd have broken their Korean. So the app asks which language it actually loaded.

![Commit times for the night of September 9]({img}/night.png "From the commit log. The orange dot is the evidence going in, the green one is it coming out.")

After that there was finally something to translate. Seventy-four lines with blanks in them went into the catalogue as templates. Another 106 plain lines are looked up while the app runs, where Apple's tools can't see them, so I registered those by hand. By the end there were 559 rows, each with Korean and English, and the English was written in the pebble's voice: it doesn't hurry you, and it never says "fail".

I deleted the two evidence pictures and put six real screenshots in their place.

## What it still did in Korean

That was not the end of it, and each leftover was a little harder to see than the one before.

On September 27 I found the edit screen still showing Korean labels, and the Close button at the end of a conversation. Those were ordinary misses. The other thing I found that day was not. You can answer the pebble out loud, and a language model on the phone tidies what you said into a sentence or two. Its instructions asked for natural Korean. So you could speak English to an English app and get your own answer handed back in Korean. The instructions now say to keep the language the person spoke, and not to translate.

The same day I noticed the English name under the icon had gone back to an older name of the app. I'd set it in July, and somewhere along the way it had come undone.

A day later, Xcode rewrote the catalogue and marked some of my newest lines as stale, meaning unused. They were the hand-registered kind, looked up at run time, so from where Xcode stands nothing uses them. One click on "remove unused" would have deleted the translations. Nothing would have crashed. When a row is missing, the app falls back to the Korean it was keyed by, so the pebble would simply have said a few of its lines in Korean again. Lines like that are now marked as kept by hand. Today 248 of the catalogue's 636 rows carry that mark.

## Leave it for now

On October 22 the app went from two languages to twenty-four in a day. Three weeks later I read the English again, properly, and it wasn't good.

Korean has a verb, "namgida", that means to leave something behind, and it's the everyday word for writing a note or a comment. The English I'd written in September had carried it across as "leave" again and again.

![Seven English strings before and after November 14]({img}/words.png "Taken from that day's change to the catalogue. The left column is what the app said until then.")

"I'll leave it for now" is what the pebble offered you as a way to say not today. It's grammatical, and it sounds like nobody. So is "left 3 days ago" for a note you wrote on Monday. None of this had looked wrong to me, because I was reading the English with the Korean sentence still in my head.

The other languages had the same problem, since they'd been translated from the same source. Twenty-five minutes after the English commit came one that changed 1,839 strings across 21 languages. It fixed the "leave" translations, answer buttons that didn't say what they did, and at least one plain error: the button that stops your dictation had been translated, in German, French and Japanese, as the button that stops something being read aloud.

## One corner, flipped twice

Arabic arrived on November 22, and with it the first screen that runs right to left. The speech bubbles have one sharp corner, pointing at whoever is speaking. In Arabic the character moves to the right-hand side, so I wrote code to move the sharp corner with it.

![Three speech bubbles showing the corner on the right, the left, and the right again]({img}/bubble.png "What the two commits did, eleven minutes apart.")

Then I looked at the screen. The corner was on the wrong side. The system already mirrors a clipped shape in a right-to-left layout, so my flip and its flip cancelled out. The fix, eleven minutes later, was to delete what I'd added. It's the same mistake as the particle in a way. I'd assumed that handling a language was my job in every spot, and here the right amount of handling was none.

## Twenty-five

The catalogue has 25 languages in it now. The pebble has become a mochi-shaped animal and the app has changed its name again, which is another story.

![The same conversation screen in English, Korean and Arabic]({img}/now.png "The current store screenshots. The Arabic one is mirrored, friend and all.")

The screens have English names now, so release notes can mention them and you can find them. The function that picks between "eul" and "reul" is still in the code. It runs for Korean, where it's needed, and in the other twenty-four languages it hands back an empty string and stays out of the sentence.

[Mochimo is free to download]({app}), with room for three goals before you need Pro.
