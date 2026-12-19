---
title: I guessed three times. The screen recording knew.
description: One afternoon I chased a flash in my app's list by reading code and fixing what I thought it must be. A sixty-frame recording found the real cause in two steps.
date: 2027-03-22
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
Thirteen frames of video is 0.217 seconds. In my code there was a line that said 0.22. It took me most of a day to put those two numbers next to each other.

I make [ClipKeyboard]({app}), a keyboard for the things you type over and over. The snippets you save live in a list in the app, sorted into categories, and back in August you moved between categories by swiping sideways, one page per category. The complaint kept coming back: when you swipe, the cards flash.

This is the story of August 30, the day I fixed that. Between 8:42 in the morning and 8:50 at night I committed change after change to that one screen. Three of them were guesses, and one had nothing to do with the problem at all.

## The window I built that morning

The day didn't start with the flash. It started with a freeze.

That morning I measured the list on a phone with 505 snippets saved. Editing a snippet froze the screen for 722.86 milliseconds. The measurement showed something odd. No single part of the screen was being redrawn too often. There were just too many parts. At that moment there were 2,799 glass effects alive, the frosted see-through look iOS gives to buttons and panels, because every category page was built in full, whether you could see it or not.

So I built a window. The app would build only the page you were on and the ones on either side. The freeze dropped to 235 milliseconds and the glass count to 7.

![The freeze and the glass count with all pages built and with only neighbours]({img}/hang.png "Both figures are from that morning's measurement on a real phone.")

At 15:44 I made the window smarter. Building a new neighbour page while your finger is still sliding makes the slide stutter, so the window now waited 400 milliseconds after you swiped before moving. I wrote in the commit that I couldn't measure how much it helped.

Then the afternoon went to the flash.

## Three guesses

**17:17, the glass.** My first idea was the glass on the cards. Glass works out its colour by reading what's behind it, live. While pages are being built and torn down there's briefly nothing behind it to read, and glass that can't read its background shows up wrong for a frame or two. A comment in the code already described this happening to the cards in another situation, between 0.27 and 0.67 seconds of grey. I'd softened it then instead of removing it. This time I removed it. Cards became a single solid colour.

The flash stayed.

**18:12, everything else on the cards.** The next commit begins with the reason. People kept seeing odd drawing in the list, and each card had a stack of layers on it: a 3D edge so it looked like a key you could press down, a shadow, a coloured border by type, and a layer of small animated scenes that wasn't even switched on. I took all of it off. 232 lines out, 2 in.

The flash stayed.

**18:25, the window.** Since the cards were now plain and it still happened, I decided it was the pages. And there was a real problem with the pages, one I'd made at 15:44.

![The page window falling behind a quick second swipe]({img}/window.gif "The rule from the code: the window is the page in the middle and one each side, and the middle catches up 400 ms after a swipe.")

Swipe once and the page you land on is already built. Swipe again within 400 milliseconds and you land on a page the window hasn't reached yet. You see it empty while you drag, and the content pops in when you let go. Swipe steadily and it happens on every second swipe, which is why it looked like every time. I widened the window to two pages each side.

The flash stayed.

All three were real changes, and two of them fixed real problems. But each one started with me reading code and deciding what had to be causing it. Not one started with looking at the flash.

## The recording

At 19:58 I finally did the obvious thing. I went through a screen recording, 60 frames a second, one frame at a time, reading the colour of a patch of empty background under the title.

![Colours measured from the recording, frame by frame]({img}/frames.png "The top row is the background under the title. The bottom row is a card.")

The first thing it showed was the whole screen changing colour. Each category tinted the background very faintly with its own colour, and switching categories faded that tint over 0.38 seconds. The page itself finished moving in about 0.25 seconds. So for about a third of a second you had the new category's title and cards on top of the old category's background, and then the background swept across. In frame 77 the title belonged to one category and the cards were blue, while the floor was still green from the one before.

That would look like a flash. I removed the tint. Each category is already identified by the colour of its cards, so the background didn't need to say it again.

Sixteen minutes later the same recording showed the second thing, and this one was the flash people meant.

## Thirteen frames

After the page had stopped, the cards faded and came back. From frame 105 to frame 117 they got lighter, peaked, and returned. The background behind them didn't change at all in those frames, so it wasn't a colour change. The cards themselves were going partly see-through. Working backwards from the colours, they dropped to about 78% opacity and back.

Thirteen frames at 60 per second is 0.217 seconds.

The function that runs when you change category had this in it:

> withAnimation(.easeInOut(duration: 0.22))

When you tap a category in the tab bar, you want that. The app moves the page for you and animates it. When you swipe, your finger has already moved the page. The swipe then tells the same function to change the category, and the function animated the change again, on a page that had already arrived. The system faded the old state into the new one, and since they were the same page, what you saw was the cards blinking.

The fix was a flag: animate when the tab bar asks, don't when a swipe asks. Twenty-four lines added, three removed.

The commit message has a list of everything I'd tried that day, with what each one turned out to be. It ends with a sentence I'd put on the wall if I had one. The earlier changes were narrowed down by reading code and deciding what it must be. This one was found by measuring a recording. I should have looked at the recording first.

## One more, and then less

There was one more thing that evening. After you landed on a page there was a small lurch, like a heartbeat. I traced it to the window again. Because it moved 400 milliseconds late, it built the next neighbour after you'd stopped, when the screen was still and any hitch shows. At 20:23 I changed the window to move straight away and to build only the first screenful of off-screen pages.

At 20:44 I reverted that. The next commit lists why: pages built partway came out misaligned by about a page and a half.

![Every change on August 30, coloured by what it turned out to be]({img}/day.png "Times are from the commits. Blue is the window, grey a different real problem, pink unrelated, green the flash.")

Then came a question I should have asked myself. Swiping between pages comes free with the system. Why was I building it?

I wasn't, as it turned out. I'd never built the swipe. The system's paging view did the sliding. What I'd built that morning was the window next to it, the rule for which pages to build and when. Nearly everything that had gone wrong since lunch came from that rule: the blank page, the lurch, the misaligned pages. All three were me trying to decide when to build things.

And the reason for the window was gone. It existed because 2,799 glass effects had frozen the screen for 722 milliseconds. By 20:50 there was no glass left on the cards at all. So I removed the window, its rule, the delayed task and its tests, 181 lines out and 17 in, and let the system do what it does.

I left a note in the code for the next time it gets heavy. Don't bring the window back. Use a scrolling view that only builds what's on screen by design, so nobody has to decide when.

## What stayed

The cards stayed plain. The decoration commit was the one that had nothing to do with the flash, and I wrote at the time that it could simply be reverted if the cards felt too bare. I haven't.

The habit stayed too. Eleven days later I cleaned up a set of small jumps when the app opens and when you swipe, and the commit starts by saying I caught them one by one from simulator recordings. Three days after that, a report came in that the gap between the title and the first card rattled, with a screen recording attached. I measured the gap in every frame. It went 10, 6, 5, 6, 8, 15 pixels while the app was supposed to be sitting still. After the fix the same recording method showed 5, and it stayed 5.

The sideways swiping itself is gone now. In November people told me they got lost paging through categories, and the list changed shape again. That's a different day.

[ClipKeyboard is on the App Store]({app}). If you see something move that shouldn't, a screen recording is the most useful thing you can send me.
