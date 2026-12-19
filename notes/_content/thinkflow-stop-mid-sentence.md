---
title: The note app that wouldn't let you leave
description: I locked the way out of my app until you wrote one unfinished sentence. The lock only worked once, and what replaced it looks like a social feed.
date: 2027-01-16
app: ThinkFlow
page: ThinkFlow
store: 6779270691
tag: thinkflow
image: https://m1zz.github.io/ThinkFlow/img/en/og.jpg
---
From June to November, if you wrote something in my app and then tried to close the page, there was no close button. There was a small orange lock and a line of text: leave a bridge sentence before closing. The Done button stayed grey until you did.

I meant it kindly. I make [ThinkFlow]({app}), a notes app for thoughts that take several days. Its one idea is borrowed from Hemingway, who is said to have stopped writing while he still knew what came next, so that he could start again easily the following day. In the app, that becomes a single unfinished sentence. You leave it when you go, and it's the first thing you see when you come back.

The sentence is the whole trick, so I made it compulsory. This is about what happened to that rule.

## Two questions at the door

The first version is from February 21, and it was politer. When you finished writing, it asked for two things. One box said "I got this far". The other said "what to think about next".

Under them was a small grey link: later.

Both boxes sound useful. But the first one is asking you to sum up what you have just written, at the moment you wanted to stop. And the app has that already. It's the last thing on the page.

![The two boxes from February, and which one the app could answer by itself]({img}/questions.png "The February boxes, redrawn. The labels are translated from the Korean original.")

So on the evening of June 2, I deleted the first box. Where the summary used to be, the app now showed your latest thought, word for word. The second box stayed, because nobody but you can fill it in. It also got a better name. It stopped asking for a topic and asked for a sentence you'd broken off in the middle.

Later that evening the card got one more line. If you had marked one of your notes as a key point, the card showed that too. So when you returned there were three things in a fixed order: the sentence you broke off, the main point so far, and the last thing you wrote. Three is about as much as I'd want to read before starting again.

## The lock

In the same change I took away the grey link. If you had typed anything, the close button disappeared. You could go on to the next step, and there the lock was waiting.

My notes from June are firm about it. To close the page you must break off a sentence, they say, and they call it the core ritual. You don't stop because you're stuck. You stop while there's still something left to write, and that's what pulls you back in.

![The app as it was before November 15: the card you came back to, and the locked way out]({img}/before.png "Real screens from the last version before the redesign, with sample notes.")

I still believe the idea. The trouble with the lock is something you can read in the code, and I'd written it myself on the same evening.

When you reached the locked page, the box wasn't empty. The app had put your previous sentence in it, so you could see it and edit it. And the lock only checked one thing, which was whether the box had any text in it.

The first time you used a thread, the lock held. From the second time on, the box was already full, so Done was ready to press as soon as the page appeared.

![The same three visits under the June rule and today's rule]({img}/lock.gif "Both rules copied into a small script and given the same three visits.")

Look at what's left behind on the second visit. You came back, read your sentence, carried the thought further, and pressed Done. The app then offered you the same sentence again next time, as if you hadn't moved. The thing that was supposed to pull you forward pointed at a place you had already passed.

A rule that forces people to do something can't tell whether they did it. This one could only tell that a box had letters in it, and I was the one putting the letters there.

## A sentence you type into

On November 15 the lock went. The cards it had been guarding went with it.

The small change underneath is the one I'd keep if I had to throw the rest away. Until then, your broken-off sentence sat on the card like a notice, and below it was an empty box for new writing. You read the one, then started from nothing in the other.

Now the sentence is in the box. You open the page, and the cursor is in the same field as what you wrote yesterday, under a label that says you left off here. You don't answer the sentence. You finish it.

That settled the other problem as well. Once you've carried on from it, the sentence has become part of a thought, and it goes into the thread with the rest. So the box for the next one starts out empty, and you can leave it empty. If you only looked and typed nothing, the app doesn't count the sentence as written, and it's still there tomorrow.

## Why it looks like a feed

By then the card had four parts stacked up: your first thought, the key point, the latest thought, and the sentence at the bottom. In the old design each had its own tinted box, with a heading and a little icon. The button below them was as loud as they were.

Four short pieces of text by one person, in the order they came, with the last one cut off. There's already a way to draw that, and everybody knows how to read it. It's a thread on a social network.

So I drew it that way. A small round face on the left, a line running down to the next post, and the name "Me" on all of them. The empty field on top says "What's the thought?". You can reply to a single post, and the reply is indented under it. Things you paste in from somewhere else carry the name of where they came from, so they read like a reply from another person in a conversation that's otherwise all you.

![ThinkFlow's default screens today]({img}/now.png "The default screens now, with sample notes. On the right, the cursor is already in yesterday's sentence.")

The release note called it a feed only you see. There's nobody to follow, and it still works without an account. The notes stay on your device unless you send them somewhere.

## Looking isn't writing

A feed raises a question the cards had let me ignore. What goes on top?

Until November the order came from your last visit. That seems natural until you use it to look something up. Open an idea from last week, read it, go back, and now that idea is in the big card that says continue from here. The thing you were in the middle of has been pushed down by something you only glanced at.

![The same three threads sorted by last visit and by last writing]({img}/order.png "The old and the new sorting rule on the same made-up threads.")

Now only writing moves a thread up. It's the same lesson as the lock, I think. The app kept treating a trace of you, an opened page or a full box, as proof that you'd done some thinking.

## What I gave up

Without the lock, you can walk out leaving nothing behind, and then there's no orange line waiting for you. The app shows your last thought, and you start from there. The habit the app was built around is now up to you.

And the feed may not be the last word. In December I drew another home screen, with one big card on top and a single button, because a feed shows you everything and you came back for one thing. It's in the settings as a preview, switched off. In it, grey stands for yesterday and orange for today, and orange is only for the sentence and the main button.

You can keep up to five threads in [ThinkFlow for free]({app}), with the sentence and the feed included. The page where you leave the sentence still gives the same advice as in June, about stopping while you have more to say. It just doesn't hold the door anymore.
