---
title: Three wrong diagnoses, and why every crash looked the same
description: For almost a year, the crash reports my app sent me all stopped at the same place, the start. Here's how I misread three problems before I noticed that.
date: 2027-03-30
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
For almost a year, every crash report my app sent home was exactly 4,000 characters long. Not about 4,000. Exactly. And every one of them ended in the same place, which was the very beginning of the app, the part that's identical whether it crashes or not.

I make [ClipKeyboard]({app}). You save the things you're tired of typing, like an address, a greeting or an account number, and they become keys on a keyboard that works inside every other app. This is about five weeks at the end of the summer when the app froze a few times on people's phones, and I got the cause wrong three times in a row. Each time I was sure of something I hadn't actually checked.

![The five weeks, from the commit log]({img}/days.png)

## A freeze I closed too early

On August 23 at 6:58 in the evening, a report came in from version 5.0.1. The app had frozen for 1.28 seconds.

A freeze report is a list of samples. While the app is stuck, the phone looks at what it's doing about a hundred times a second and writes it down. This one went down a single path the whole time. That usually means one call sitting in one place and waiting, not lots of things each being a bit slow.

To read it properly you need the app's symbols, the file that turns addresses into the names of functions. I looked through my saved builds, saw that the latest was 4.4.8, and concluded I didn't have the ones for 5.0.1. The report also stopped short before its deepest part. So the next morning I wrote: cause not confirmed.

Then I removed the thing that fit the shape anyway. When the app comes to the front, it checks what you've just copied so it can offer to save it. That check ran on the main thread, the one that also draws the screen. Reading the clipboard looks like reading a value, but it's really a conversation with another process. If Universal Clipboard is on and you've just copied something on your Mac, it waits for the Mac. On August 24 at 11:38 every automatic clipboard read moved off the main thread.

The next evening I found the 5.0.1 build. It had been in the archive folder all along, made 21 minutes before the freeze. I'd looked for the newest build in the wrong place and stopped. With the symbols attached, the freeze sat exactly where the code that runs as a screen appears gets drained from the main queue. That's where the clipboard check was. The guess I'd written off as unconfirmed was right.

So the first wrong diagnosis wasn't about the cause. It was "this can't be known", written by someone who hadn't finished looking. The document now has a line for whoever comes next: search every archive folder, by date.

## The obvious suspect

On August 29 a different kind of report started coming in from 5.0.4. iOS had force-quit the app. When an app doesn't finish drawing a screen in time, or doesn't leave when it's asked to, iOS stops waiting and ends it.

These reports also say how much processor time the app used before it was ended. Here it was nearly all of the time it had been given, 9.7 seconds out of 10 in one report. The app wasn't stuck waiting. It was working flat out.

What in 5.0.4 could work that hard? There was exactly one candidate. That version had added a short video you could share, showing the time the app had saved you. It was 102 frames of 1080 by 1920, and every frame was drawn on the main thread, as soon as the share sheet opened.

I fixed that. The drawing moved off the main thread, and closing the sheet now cancels it. In the simulator, the longest the main thread stood still went from 484 milliseconds to 60. I also wrote, in the same commit, that this wasn't confirmed. Even before the fix, the simulator never came anywhere near ten seconds. My guess was that a real phone's faster video encoder removed the little pauses that saved the simulator. I couldn't test that guess.

I'd been careful to say so. I still wrote the document as if it were the cause.

## The one report that matched

Two hours later, I had a report from a phone running an iOS version whose symbols happened to be on my Mac, and they matched exactly. For the first time I could read the system's side of the stack by name.

It didn't say video. It said focus.

![The focus loop before and after the fix]({img}/loop.gif "What the stack showed, in plain words. Before, each step was called from inside the one above it.")

There's a text field in the app that I built myself, with highlighting for the blanks in a template. When SwiftUI redrew it, my code checked whether the field should have the cursor, and if so, it put the cursor there right away. Putting the cursor in a field sounds like setting a value. It's not. It sends a notice up through the views, and the field answers by saying editing has started. My code answered that by setting "focused" to true, which is a change of state, in the middle of a redraw. SwiftUI responds to a change of state by redrawing. Which brings you back to the top.

The fix was to wait one beat. The cursor moves after the redraw has finished, and if "focused" already has the value it's about to be given, nothing writes it again. The tests for it don't check the value. They check when it changes. I put the old code back and ran them, and two of the four failed.

Then I went back to the video document and added a note at the very top: this diagnosis missed. I didn't delete it. It stays as a record of what happens when you treat circumstances as a cause. The video fix was still a good fix. It just wasn't the fix for this.

## Why I couldn't see my own code

That left a question I should have asked at the start. Why did I need a lucky iOS version to see anything? Why did none of these reports show my own code?

The app collects its own crash and freeze reports, using Apple's framework for it, and sends them to storage I can read. Before sending, the code packed each stack into text and cut it at 4,000 characters.

The trouble was the shape of the text. The stack came as nested data with indentation, so every frame sat inside the one before it and was indented further. Each frame cost more characters than the last. And the name of the library each frame belonged to was written after its nested frames. Once the text went into the first frame's children, it never came back out to write a name.

I rebuilt the cut to see it for myself, with a made-up 39-frame stack in the same format.

![What was left of a stack after the cut]({img}/cut.png "A re-creation with a made-up stack. The real reports came out the same: 13 frames and no library names.")

Thirteen frames survive, and not one library name. The thirteen are the loader, main and the run loop, the bit every app has in common. The deep end, where the app actually stopped, was always what got cut. Grouping crashes by what was left made almost every crash its own group. I couldn't ask which crash happened most, because none of them looked related.

On August 30 the app started sending one short line per frame, numbered from the place it died. If the text gets too long, it drops frames from the root end, not the end that matters. The tests type their sample data out by hand, because building it from a dictionary would shuffle the order of the keys, and the order of the keys was the whole accident.

The reports already collected couldn't be repaired. They had to be thrown away.

## Upside down

A month later, on September 29, every freeze report the app had sent since that fix had the same title. All of them named the app's main function as the culprit.

The new code had made a belief about which end of the stack was the root. It thought the root was on the outside and flipped the list to put the deepest frame first. In fact the deepest frame was already on the outside. The code had flipped a correct list upside down. Then whatever picked the culprit took the first frame of mine from the top, and that was always main.

![The same stack, as sent before and after September 29]({img}/order.png)

The tests had passed the whole time. I'd written their sample data with the same belief as the code, so they agreed with each other and both were wrong.

The fix stopped believing anything about it. It looks at the frames. If the system loader is at the front, the list is upside down, so it flips it. The tests now include both shapes.

## Three ways of being sure

Looking back, none of the three was a hard bug. Each was me being sure of something in the wrong direction. "This can't be known", when it could. "This is the cause", when it was only the most likely thing in the room. "This end is the root", in code and tests that agreed because I wrote both.

What changed is mostly how I write things down. The write-up of the focus loop has two separate parts, one for what's confirmed and one for what's only circumstantial. The checklist at the bottom has a question that would have saved me a month: do any of the frames show up in reports from different iOS versions? If they do, those are the app. If none do, the app's frames were never in the report. And the stack-reading code no longer trusts my idea of the format at all. It looks at what's in front of it every time.

In November a readable stack pointed somewhere I'd never have looked: the app and the keyboard both waiting on a shared settings file, because a trial timer was being written to it every time a screen was drawn. It's written once an hour now.

[ClipKeyboard is on the App Store]({app}). If it ever freezes on you, the report it sends now ends where it stopped, not where it started.
