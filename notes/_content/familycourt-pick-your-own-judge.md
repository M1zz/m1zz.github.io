---
title: Court is in session, at dinner
description: A family quarrel becomes a trial with a script, a timer and a gavel. The person with the grievance gets to pick the judge.
date: 2027-01-12
app: Family Court
page: FamilyCourt
store: 6790131247
tag: familycourt
image: https://m1zz.github.io/FamilyCourt/img/en/og.jpg
---
In a real court, the person bringing the case doesn't get to choose the judge. It would be a scandal. In the court I made for families, it's the first thing they do.

You type a title, such as "My sister won't give me the remote". You say who you are and who it's about. Then you pick the judge from whoever is left. Nobody has to approve it. The case has a number, and it's waiting for everybody to sit down.

The app is [Family Court]({app}). It turns a quarrel at home into a short trial, with parts to play, a script to read and a wooden gavel to bang. I want to explain the odd rule about the judge, because most of the app follows from it, and then what I had to change so that the people it was for could read their own lines.

![Eight steps of a civil trial, with the person who has the floor lit up]({img}/floor.gif "The eight steps of a civil case and the app's real timers, sped up. The drawing is mine.")

## Nobody runs this court

The obvious way to build this is to put a parent in charge. Mom or Dad sets up the court, receives the complaints, hands out the parts and says when it starts.

The note that came with the first version, on July 12, rules that out before it explains anything else: there's no fixed master. The parts belong to a case, not to a person. Whoever files it decides who else is in it.

That way somebody small can start a trial without asking anyone bigger. A child can bring a case against a parent. A parent can bring one against a child. If it's about a broken house rule, it's a criminal case, and whoever saw it happen becomes the prosecutor and has to say which rule.

It works only because of one limit. The judge can't be either of the two people in the case. As soon as you've named them, the app takes both off the list.

![Every possible case in a family of four, and who could judge it]({img}/judge.png "The app's rule, run on every pair in a made-up family of four.")

Look along the bottom row. If Dad has a case against Mom, the judge is one of the children. Nothing in the app was written to make that happen. It's what's left when you take two people away from four.

With three people there's only one person left, so the choice makes itself. With two you can't hold a trial at all, and the app says so: you need a judge.

## A script for not interrupting

When everyone has sat down, the app shows one step at a time. At the top is the name of the person who should be speaking. Below it is what they might say.

The judge opens by reading out the name of the court, the case number and the title, and tells everyone to sit up nicely. The plaintiff gets two minutes to say what happened, how it felt and what they want. Then the defendant gets two minutes, under a rule printed on the screen: listen to the end, don't cut in. They ask each other questions. Somebody speaks up for the defendant. Both get a last word. The judge closes their eyes for ten seconds and thinks, and then the gavel comes down.

All that ceremony is there to carry something very plain. One person talks and the others wait.

The timer does part of the work. When I added up the minutes for this article, I noticed how they fall.

![Minutes on the trial timer for each side]({img}/minutes.png "Added up from the timers in the script. In a criminal case the prosecutor also reads the charge and asks for a penalty, and those two steps have no timer.")

The person being accused has the most time on the clock, in both kinds of trial. Their defender is part of that. Before the trial starts, the defendant can choose someone to help them, from whoever isn't already in the case. If there's nobody, the script has them speak for themselves. It also gives them a way to begin: there was a reason for this.

## Words too big for the room

The first version had one set of words, and they were the proper ones. Plaintiff. Defendant. Indictment. Some had a short explanation in brackets.

Around twelve hours later, that same evening, they came in three sizes. On the simplest setting, for children around kindergarten age, the judge is a referee and the plaintiff is the upset one. On the top setting it's a presiding judge and a closing statement, as in a real courtroom.

![The same roles and verdicts at three word levels]({img}/words.png "Wording taken from the app. The trial underneath is the same one.")

It sounds like a job for search and replace. In Korean it isn't, because the little word that follows a noun changes with the noun's last sound. "The judge" takes one ending and "the referee" takes another. Swap the noun and leave the ending alone, and every sentence in the script has a small mistake in it, read out loud by a child who is learning to read. So the app looks at the last letter of each word and picks the ending that fits.

The result of a trial isn't stored in any of the three. It's saved once, in a standard form, and translated when it's shown. If the family moves up a level, the old verdicts move with them.

The name of the app shrank in the same way. It began as Our Family Court. On July 16 it became Bang Bang! Gavel Kids, and before that day was over it changed again, to what someone says right before they'd need a court. In Korean the app is now called 'Eogulhaeyo'. It means "it's not fair".

## What a sentence is for

A court has to end somewhere, and that evening I also had to decide what the judge could hand out.

When you bring a criminal case, the form asks what penalty you want. The example in the box is no games for a week. That's what an angry prosecutor would write, so it's a fair example. But the judge sees a different list.

![Six kinds of penalty in the order the app suggests them]({img}/penalties.png "The order used in the app, with one example from each group.")

There are six groups, and they're in order of how much a child is likely to learn from them. Putting right what you broke is at the top, because it's connected to what you did. Then comes looking after the other person's feelings. One of the suggestions is to propose a new house rule based on what happened, which means someone who lost a case can end up writing the law.

Taking away games and TV is last. The note beside it says to keep it short, and to use it only when nothing else will do.

In a civil case, the judge can also decide that nobody won. Both give a little, and the verdict is that they make up. And if a promise or a penalty was set, the case isn't over when the judge has spoken. It sits there with a switch next to it until somebody has done it and flips the switch. The fifth rule in the law book every family starts with is that when a trial is over, whatever the result, you hug and make up.

## The bang that came late

The gavel is the toy in the middle of this. It's a low knock, three times, and the app makes the sound itself from a falling tone.

For months, banging it could make the app freeze for a moment. Before playing the sound, it asked the phone for the speaker and then stood still until it got an answer. Usually that's quick. If another app was using the sound, or someone had just unplugged their headphones, it wasn't, and the whole screen waited. It happened when the timer ran out as well, so the two moments when everyone was looking at the phone were the two when it could stick.

On November 27 I moved the sound out of the way. The phone buzzes in your hand at once, the screen carries on, and the knock arrives when the speaker is ready.

I also found a line I'd written for the judge, in the last step, right after the ten seconds of silence. It said: when you're ready, press Next. The button there had never been called that. It says you're going to give the verdict. Since December 7 the script tells the judge to do what a judge would do, which is to bang the gavel three times.

![Filing a case, opening the trial and keeping the promise]({img}/app.png "Family Court today, with a made-up family.")

## Sitting down

On November 14 I laid the app out again for the iPad, and the note on that change says what it's for: an iPad in the middle of the dinner table, so that everybody can hold the trial together. A phone belongs to somebody. Something lying flat between the plates is easier to share.

Trials, verdicts, promises and all three sets of words are [free in Family Court]({app}), for a family of up to six and a law book with up to twelve rules. The records stay on your device.

You'll need three people and something that isn't fair. The judge is already sitting at the table, and may not know it yet.
