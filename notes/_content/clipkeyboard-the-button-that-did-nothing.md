---
title: The Control Center button that did nothing, four fixes long
description: I added a Quick Note button to the iPhone's Control Center. Pressing it did nothing, with no error. Three fixes each repaired something real, and none of them was the reason.
date: 2027-02-08
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
Swipe down from the corner of an iPhone and you get Control Center: the torch, the timer, the volume. Since iOS 18, apps can put their own buttons in there too. On June 18 I added one. It said Quick Note and had a little notepad on it. You could add it, and you could press it.

Pressing it did nothing. There was no error, no message, no app opening. The press just disappeared.

I make [ClipKeyboard]({app}), a keyboard for the things you type again and again. The button took nineteen days and four commits to work, and the first three were each a good fix for a different problem.

![A drawing of the button being pressed before and after the fix]({img}/tap.gif "A drawing, not a screen recording. On the left, the press goes nowhere. On the right, the app opens its note sheet.")

## What the button was for

The idea came with a feature I added that afternoon, Quick Note. You see something you'll want to keep, a booking code or an address someone has just read out, and you jot it down fast. It goes into an inbox inside the app. Later you decide whether it becomes a proper snippet with its own key on the keyboard, or gets thrown away.

Something like that is only useful if it's quicker than opening the app and finding the right screen. So the same commit added three ways in that skip the app's home screen: the Share menu, Siri and Shortcuts (which also covers the Action button), and the Control Center button.

The button's whole job was to open ClipKeyboard and put you in front of an empty note.

## Fix one: the app opens but goes nowhere

At 2:38 the next morning I committed the first fix. The commit describes the button as "app opens, then moves to the inbox, no response". In other words, I thought the app was opening and the second half, moving to the right screen, was failing.

So the button stopped trying to move anything. Instead it left a small flag in storage that the button and the app share. When the app becomes active, it checks for the flag and, if it's there, shows the note sheet. I also changed the button's name from "ClipKeyboard Inbox" to "Quick Note", and swapped its icon from a tray to a notepad with a plus.

The flag idea was sound, and it's still in the app today. It didn't make the button work.

## Fix two, eighteen minutes later: the app doesn't open

At 2:56 there was another commit, and the diagnosis had flipped. Now the symptom was "the app doesn't open at all when you tap the control". The old switch that says "open the app when this runs" just wasn't working from Control Center.

So I swapped that for a link. The app already had its own web-style address, the one its home screen widget used to open it, and that path was known to work. The button would now hand iOS the link clipkeyboard://quicknote, and the app would see the word "quicknote" and open the note sheet.

The commit ends by saying the routing was checked in the simulator and the system handed the link to the app correctly. That was true, and it didn't matter. Eighteen days later, one of the notes I wrote after the real fix says plainly that Control Center in the simulator can't be trusted, and controls have to be checked on a real phone. On a real phone, this version did something new and strange. The app appeared for a moment and then closed again.

## Fix three, July 5: the message arrives too early

Two weeks on I came back to it with a third explanation. When the app isn't running at all, the link wakes it up, and the app sends itself an internal message saying "show the note sheet". But the list screen that listens for that message isn't set up yet, so the message goes out to nobody.

That was a real race, and I fixed it by doing both things at once. The button sets the flag from fix one and the app also sends the message, so whichever way the app starts, something is waiting for the screen when it's ready. The same commit found the same race in the Siri and Shortcuts action that opens the inbox, and fixed that too.

It still wasn't why the button did nothing.

## The two real reasons, July 7

At 2:01 in the morning on July 7 the commit message starts with "two root causes", and both are things I couldn't have reached by fixing the app's routing, because neither one ever let the app's routing run.

![The approaches tried on a real iPhone and what each one did]({img}/tries.png "From the troubleshooting table I wrote that night. The bold line is the one that works.")

The trick that cracked it was a test button that didn't open anything. I made a simple on-off toggle and put it in Control Center. Toggles run quietly in the background, and this one worked. So the button's action could run. What failed was every version that asked to bring the app to the front.

The first reason is a change in iOS. The old "open the app when this runs" switch was marked out of date in the iOS 26 tools, with a note asking for a new setting instead. A button built with the new tools that only used the old switch was, in effect, a background button that didn't know it was supposed to open anything.

The second reason is the one I'd have never guessed. An action that brings an app to the front doesn't run in the small separate program that draws widgets and Control Center buttons. It runs inside the app itself. My action only existed in the widget's program.

![Diagram of a tap going through iOS to the app, which didn't have the action]({img}/process.png "Simplified. Before July 7 the app had no copy of the action, so iOS had nowhere to run it.")

Think of it like a building with two front desks. The button lived at one desk. iOS took the request to the other desk, the one that handles "open the app", and that desk had never heard of it. It didn't complain. It just did nothing. The notes I wrote that night say exactly that: with the action only in the widget, the system can't find anywhere to run it, and the tap is silently ignored.

So the same action now lives in both places, under the same name, with a comment at the top of each file telling whoever edits one to edit the other.

There was a third thing in the way, not a cause but a trap. iOS remembers each Control Center button by an ID string. While I was changing the action underneath it, the button people had already added kept pointing at the old version and died quietly. The fix is to give the button a new ID, and that is why the name in the code ends in v4. In the commit history it jumps straight from the original name to v4. The two in between were tries that never made it into a commit. Anyone who had the old button had to remove it and add it again.

The same night also gave the feature two more doors that don't depend on Control Center at all: a Quick Note widget for the lock screen and one for the home screen. Tapping a widget opens the app through a plain link, and in that night's table that path is marked as always working.

## What the three fixes had in common

Looking at the four commits side by side, none of the early ones was careless.

![The four fixes over nineteen days, what each assumed and what happened]({img}/fixes.png "Results are matched to the same approach in the July 7 test table.")

Each one found a real weakness in how the app handles being opened from outside: a screen change that wasn't reliable, a link that was safer than a switch, a message that could arrive before anyone was listening. All three of those fixes are still in the code, and they're why the note sheet appears reliably now that the app actually gets opened.

What they had in common was where they looked. Every one of them assumed the app was being reached and asked what happened next. The press never got that far. I was fixing the second half of a journey that was failing at the first step, and with no error anywhere, nothing told me which half I was in.

## The rule it left behind

The next Control Center button I built, in August, copies a saved value to the clipboard without opening the app at all. Its file starts with a warning not to make it a "bring the app to the front" action, because the moment it opens the app, it has no reason to exist. And it says not to put a copy in the app, because unlike Quick Note, it never runs there.

Its ID ends in v1. The comment above it says to raise that number whenever the action changes, because a dead registration has already caused one "you press it and nothing happens" accident in this app, and points at the Quick Note button as the reason. The button I added in October, which puts whatever you've just copied into the keyboard's Recent row, has the same v1, and the same note.

Quick Note is still in [ClipKeyboard]({app}), in Control Center and on the lock screen. If you added the button before July and it still does nothing for you, remove it and add it again. That's the one thing I can't do for you.
