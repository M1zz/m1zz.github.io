---
title: The send key I added, deleted and put back in nine days
description: My keyboard can only type a line break. Whether that sends a message is up to the app you're in. One small key built on that fact has moved twelve times.
date: 2027-03-03
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
"The send button is gone again."

That report reached me on September 17. It was correct. I had deleted the key the night before, at 10:59 pm, and the version built from that exact commit was 5.1.3. The same key had only existed since September 8. Somebody had asked for it, I'd built it, I'd spent an evening making it more honest, and then I'd removed it in one commit that I was rather pleased with.

The app is [ClipKeyboard]({app}), a keyboard whose keys are your own phrases. You tap "Away" or "Tax ID" and the saved text goes into whatever you're writing. It sits alongside the normal keyboard, and you switch between them with the globe key.

This is the story of one key in its top row, and why it has now stood in twelve different arrangements.

![The right end of the top row, twelve times]({img}/row.gif "Twelve arrangements between September 8 and October 22.")

## What my key can do

The first request was short. Someone wrote that they'd put the phrase in quickly and then couldn't find the send button.

Of course they couldn't. My keyboard had phrases on it and no Return key. After inserting a reply you had to press the globe, wait for the system keyboard, and press Send there. The time the phrase had saved was spent leaving.

So on September 8 I added the key. And here is the part I didn't know before I built keyboards: a keyboard can't send anything. There is no way for it to tell the app "the user pressed Return". All I can do is insert a line break, the same character you'd get in a note. Most chat apps see that character arrive and treat it as Send. Some don't, and in those you just get a new line.

The app does tell the keyboard one thing, which is what it would like the key to be called: Send, Search, Go, Done, Next, or nothing in particular.

![One line break, four names]({img}/names.png "The key's name comes from the app. What my keyboard inserts is always the same character.")

So I made a rule on day one, and it's still in the code as a comment. We don't name the key. If the app says Send, the key says Send. If the app says nothing, the key is a plain arrow. If I wrote "Send" on it myself, the word would be a lie in every app where the line break doesn't send.

## One evening of making it honest

On the evening of September 16 I went back to it, because the keyboard in my settings preview and the one in other apps looked different. In other apps the send, delete and clear keys only appeared once you'd typed something. In the preview they always stood. One condition in the code split them.

At 10:10 I made them always stand. If a key pops in when text appears, the row jumps, and you can't know beforehand that sending is possible.

That created a new problem at once. In an empty Safari search field there was now a bright key that said Search and did nothing when pressed. A key with a name looks like it will do what the name says. So at 10:38 I greyed it out for empty fields. I didn't have to invent the rule for when. Apps tell the keyboard whether Return should be disabled while the field is empty, and the system keyboard greys its own key on the same signal.

Then someone asked why the key was an arrow inside my app and "Search" outside it. Inside the app there's a practice field where you try the keyboard. The real keyboard draws what the host app tells it, and my practice field wasn't telling it anything. At 10:50 I made it declare Send. I also made the key really send there, because a key labelled Send that only breaks the line would break my own rule on my own screen.

That's three commits in forty minutes, each one more careful than the one before.

## The clean delete

At 10:59 I deleted the key.

The note on that commit starts with two short sentences: a request, and "whatever it's called, it isn't needed". Then it argues the case well. The key had been hard to describe from the start. It might send, search or just break the line, depending on the app. So I'd asked the host for a name, coloured the key when it had one, locked it on empty fields, and added a footnote in settings warning that it works in some apps and not others. All of that existed because one key couldn't do its job for certain.

"Remove it and all of it goes away together," I wrote, and listed six things.

![Six things removed, and restored a day later]({img}/six.png "The list from the commit that deleted the key. The next day's commit brought every line of it back.")

I added that the row now made more sense, with only keys for inserting and fixing, and that Send lives on the system keyboard anyway.

That last sentence is the first user's complaint, word for word, presented as a reason. I had come full circle in eight days and not noticed, because the code got so much simpler.

The report came the next day. At 11:55 pm on September 17 I reverted the commit whole, and wrote the sentence I should have started with: it was a key some people don't need and some people can't do without. It came back with a switch in settings, on by default. Version 5.1.4 carried it.

## Then where to put it

Bringing it back didn't settle anything. It only changed the question from whether to where.

The top row holds category tabs on the left and control keys on the right, and the right side had been getting crowded. On September 22 I folded the control keys away behind a single X, so the first tap opened them and nothing got deleted by accident. Two days later I changed the X to three dots, because an X reads as "close" and this one made more keys appear.

Now Send was one extra tap away. On September 27 I pulled it out to stand alone at the far right, always visible. Ninety-one minutes later I put it back. One key sticking out past a folded row looked like a mistake.

In October the same thing happened with the delete key. Somebody asked for it to be always visible, I brought it out on the 16th, and on the 20th I put it back in, because the row then had the same key in two places. I left a comment in the code recording both visits, so that the next request gets weighed against the last one.

![The twelve arrangements in one table]({img}/twelve.png "Each row is a commit. The outlined Send in the last one is optional.")

Then on October 22 a message arrived in Chinese: don't put the send button in a second-level menu. For someone who inserts a phrase and sends it straight away, the three dots are an extra tap every single time.

They were right, and so was the version of me who thought a lone key looked wrong. This time I didn't pick. The default stays folded. There's now a second switch, "Always show Send key", which stands the key outside the drawer for people who want it there.

![The top row as it is now]({img}/drawer.png "The default today. Send is behind the three dots unless you switch it to stay outside.")

## Two switches

So one key has two switches. I usually count that as a failure. A setting is often a decision I didn't make, handed to the user.

I don't think it is here, and the reason is that first limit. If my key could send, it would belong on the row for everyone and I'd defend its place. It can't. Whether it's worth the space depends on which apps you write in and whether you send the moment you insert. I don't know those things, and the person holding the phone does.

What I'd take back is the confidence of the delete. The argument in that commit was good, and it was about my code. The six things on the list were all mine to maintain. The person who couldn't find the send button wasn't on the list at all.

If you want to see where the key stands for you, [ClipKeyboard is free to try]({app}). The switches are under Keyboard layout in settings.
