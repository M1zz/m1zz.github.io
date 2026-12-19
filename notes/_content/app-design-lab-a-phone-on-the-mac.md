---
title: An iPhone inside a Mac window
description: My app teaches iPhone screen design by letting you use broken iPhone screens. On the Mac those screens stretched to fit the window, and every lesson about thumbs stopped making sense.
date: 2027-02-14
app: App Design Lab
page: HigGym/app
store: 6808132576
tag: app-design-lab
image: https://m1zz.github.io/HigGym/app/img/en/og.jpg
---
Lesson 2 in my app is about a delete button. It sits in the bottom bar of a notes app, right where your thumb rests, and that's the problem the lesson wants you to notice: the easiest thing to tap is the one you can't take back.

On November 14 I took screenshots of the same lesson on a Mac. The notes app stretched across a window 2,880 pixels wide, and the delete button floated in the middle of an empty strip at the bottom. There was no thumb, and no bottom of a phone for it to rest at. The lesson was still there, word for word, and it no longer had anything to point at.

[App Design Lab]({app}) teaches interface design by handing you small apps that break one rule on purpose. You use the screen first, notice what feels wrong, and only then read why. That only works if the screen feels like the thing it's pretending to be, and almost all of them pretend to be an iPhone.

![Lesson 2 on the Mac, before and after the change]({img}/stretch.png "Real screenshots of the Mac app. The top one is from November 14, the bottom one from November 22.")

## iPhone only, on purpose

This wasn't the first time the app's shape had got in the way of a device.

On September 3, I was trying to upload a build and the upload check kept failing. The commit from that day explains what was going on. The app had declared that it supported iPad. An iPad app has to support all four orientations, because of split screen and the other ways an iPad shares its display. Every lab in the app recreates an iPhone held upright.

So I didn't open up the orientations. I took iPad out. From September 3 the app was iPhone only, and the commit says why in one line: every exercise in this workbook recreates iPhone chrome in portrait.

![Which devices the app declared, from August to December]({img}/devices.png "From the build settings in each commit.")

## Back in, both at once

On November 14 both came back, five hours apart.

The iPad came first, at 05:24. This time it took all four orientations, and on a wide iPad the app shows two panes side by side: the lesson or library on one side, your notes on the other. The lessons, labs and quizzes open over the whole screen.

The Mac followed at 10:21, with a commit titled "learn in front of the Mac, with Figma and Xcode open". It's the same app, built for the Mac with the same bundle ID, so one purchase covers both. On a wide Mac window it uses the same two panes as the iPad.

What I didn't think about in that commit was the size of a Mac window. An iPad screen is big, but it's a fixed size. A Mac window can be anything. You can drag it to fill a 27-inch display or squeeze it into a corner. And whatever size it was, the practice screens filled it.

A lesson about reach, about what your thumb can get to while you hold the phone in one hand, means nothing on a screen as wide as a desk.

## The upload, then the review

The Mac version hadn't actually reached the App Store yet. On November 20, just after midnight, I made build 14 to be its first upload. By 00:47 I was committing a fix, because the upload had been refused. The Mac App Store needs every app to say which category it belongs in, and mine didn't. I added "Education" and tried again.

Then App Review came back with a request for more information. It wanted a screen recording on a real Mac, a description of what the app is for, and how to reach the paid content. At 19:50 that evening I wrote the answer down in the repo, along with the steps for recording the video.

Twenty-eight minutes later came the change this piece is about.

## One iPhone, standing in the window

The commit at 20:18 says it plainly: Mac windows can grow as much as you like, and the example, lab and try-it screens lost the shape of an iPhone. On the Mac, those screens now stand in their own iPhone-sized window, with a bezel drawn around it.

![Resizing the Mac window, before and after]({img}/resize.gif "A drawing. The phone's size on the right follows the app's own rule for each window size.")

The size is fixed at 393 by 852 points, the screen of a 6.1 to 6.3 inch iPhone. If the Mac window is too small, the whole phone shrinks evenly. It never gets wider or taller on its own, and it never grows past real size.

"Real size" took a small correction of its own. A Mac running an iPad-style app draws everything at 77% of its size, so that the iPad layout fits a desktop screen. Left alone, the phone would come out smaller than a real iPhone. So the phone is allowed to grow by the opposite amount, back to the size of the device it's standing in for.

A comment in the code is careful to say that drawing a phone-shaped border isn't enough. The commit message lists what has to match a real iPhone: how wide the screen says it is, where the safe edges are, the island at the top and the home bar at the bottom.

![The measurements of the phone the Mac draws]({img}/frame.png "From the app's code. The pale bands are the areas a real iPhone keeps clear for the island and the home bar.")

Those matter more than the bezel. An app decides its layout partly by asking "am I on a narrow screen or a wide one?". A Mac window 393 points wide still answers "wide", so tab bars and sheets lay themselves out the way they would on a desktop. On the Mac, the screen inside the phone is now told it's narrow, the way an iPhone is, and it lays itself out like one.

The safe area works the same way. A real iPhone keeps its top 59 points clear for the Dynamic Island and its bottom 34 for the home bar, and apps avoid putting buttons there. If the phone on the Mac doesn't keep those clear too, a lesson about what fits at the bottom of the screen would be measuring the wrong thing.

The frame goes on the example stages, all three lab stages, the sample apps, the quiz's zoomed screens, and the try-it and comparison steps in every lesson. On an iPhone or an iPad, nothing changes. The code puts it like this: on those, the device is the screen.

## What it's for

The title of that November 14 commit says what the Mac version is for. Read plainly, it means having the lessons open next to the tools you design and build with, and checking a decision against a lesson without picking up your phone.

That only works if the phone in the window behaves like the one in your pocket. Two days after the frame, the Arabic version made the Mac do one more thing. Sheets and full-screen views on the Mac weren't inheriting right-to-left from the main window, so they had to be told directly. That's in the bottom screenshot at the top of this piece: a lesson in Arabic, with the phone standing upright in the middle of a wide window, the way it's meant to.

## The window is still yours

You can still make the Mac window any size you like. The library, notes and reading parts use the room. The parts you're meant to hold in your hand stay the size of a hand.

[App Design Lab]({app}) runs on iPhone, iPad and Mac, and the first three lessons are free. On a Mac, drag the window as wide as it'll go and open lesson 2. The phone stays the same size.
