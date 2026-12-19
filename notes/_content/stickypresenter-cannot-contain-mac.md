---
title: Three builds lost to the word Mac
description: My iPhone remote controls a timer on a Mac. In two days Apple's servers quietly refused three versions of it in a row, over one Siri phrase.
date: 2027-02-12
app: StickyPresenter
page: StickyPresenter
store: 6778457299
tag: stickypresenter
image: https://m1zz.github.io/StickyPresenter/img/en/01-sticky-notes.jpg
---
"Start a Mac timer with Remote Controller." It's a perfectly accurate thing to say to Siri. Remote Controller is my iPhone app, a remote for a timer that runs on a Mac, and that sentence starts the timer.

By the night of October 28, that sentence had cost me three versions of the app. Each one uploaded without complaint, went into Apple's processing, and never came out the other side. Between the first and the third, the only things I changed were the version number and the heading of the release notes.

[StickyPresenter]({app}) is a Mac app for people who give talks. It floats notes and a countdown above your slides, and a separate iPhone app lets you start, pause and adjust the timer from across the room. This is about the part of making an app that no user ever sees: the numbers and short strings that the store reads before any person does, and how often those were where a release died.

## Numbers only go up

The first lessons were about numbers, and I had to learn one of them three times.

Every app has two numbers. The version is the one you see in the store, like 1.0.5. The build number is a counter for each upload. I assumed that a new version would start its own count. On August 19 I uploaded the Mac app's 1.0.5 as build 1, and the store refused it.

> This bundle is invalid. The value for key CFBundleVersion [1] in the Info.plist file must contain a higher version than that of the previously uploaded version [6].

For a Mac app, the build number is one counter for the app's whole life. It never goes back, whatever happens to the version. 1.0.4 had been build 6, so 1.0.5 became 7. I wrote the rule into the project file and my to-do list so I wouldn't do it again.

On August 25 I did it again, in a smarter way. I worked out the next number from my own copy of the code, which was behind. The previous version, 1.0.6, had already gone up as build 8, but my copy hadn't caught up with that, so I picked 8. The store answered with the same sentence and a different number in the brackets. The lesson that time was to fetch the latest code before counting.

Then I uploaded 1.0.8 as build 1. Same answer, with a 9 in the brackets.

![The Mac app's build numbers, with the three refused attempts]({img}/builds.png "Each orange mark is an upload the store turned away before anyone looked at it.")

Part of the reason I kept slipping is that the iPhone remote follows a different rule. On iOS, a new version is allowed to start counting from 1 again. The remote's 1.0.8 really was build 1, and that was fine. Two apps in one project, with opposite rules about the same number. The note at the top of the file that holds the remote's numbers now says, in so many words, not to copy the Mac app's rule and not to try to keep the two in step.

## A device I didn't mean to support

The day after the first refusal, the remote was refused for a different kind of reason.

> ... you need to include all of the Portrait, PortraitUpsideDown, LandscapeLeft, LandscapeRight orientations to support iPad multitasking.

I hadn't set out to make an iPad app. The project said the remote ran on iPhone and iPad, and an iPad app has to work in every orientation. A remote you hold in one hand is upright by nature, and every line of text on its screens was written for a phone. So I made it iPhone only. iPads can still install it and run it the way they run any iPhone app.

All of these were annoying, and none were mysterious. The store said what it didn't like, quoted the number, and stopped at the door. October was different.

## October 28

Here's the remote's evening, as the record has it.

![The remote's uploads and release notes over two days]({img}/day.png "Times from the commits. Builds 4, 5 and 6 never reached review.")

On the evening of October 27 I uploaded version 1.0.9 as build 4. It was a big one for the remote: 24 languages, and a much better explanation of what to do when it can't find your Mac.

It never reached anyone. The next evening, at 19:16, I moved its release notes to a new heading, so that the same text would go out with whatever came next. Four minutes later build 5 went up, as 1.0.10. At 20:30 I changed the heading again to match that number. At 22:17 I changed it once more, because 1.0.10 hadn't reached anyone either. At 22:30, build 6, as 1.0.11.

![The same release notes under four headings]({img}/notes.gif "The real file. The text never changed, only the number above it.")

The notes are the clearest record of that day. Every version of the text is the same four lines, about languages and connecting, and they kept being promised to a number that didn't arrive.

## One word

At 23:32 I took one phrase out of the app, in all 24 languages.

The commit is a single sentence long. It says that "Start a Mac timer with …" was rejected in every language with the words "cannot contain mac", and that this was what had made builds 4, 5 and 6 fail in processing. The only phrase left for Siri is "Start a timer with Remote Controller".

![The two lines that stopped an upload]({img}/lines.png "From the commits of October 28 and November 9. The word Mac is still in the second line.")

The phrase had gone in on October 17, when I added Siri shortcuts to the remote. Build 4 was the first upload with it inside. So the remote couldn't ship for as long as that sentence existed. It had been translated into every language the app speaks, and it was refused in every one of them.

Build 7 went up twenty minutes after the fix. After that, the release notes stopped moving.

## Again, eleven days later

On November 5 the remote gained an Apple Watch app. Your wrist taps you five minutes and one minute before the end, and you can start or pause the timer from the watch. One of its Siri actions came with a description: it "starts or pauses the timer on your Mac through the iPhone remote".

On November 9, build 10 of the remote ran into the same error code. This time it was the word iPhone. The fix landed eight minutes after the commit for build 10. I had learned where to look.

Here's the part I don't fully understand. The new description still says "your Mac". The commit notes that a description mentioning Mac had already gone through on the iPhone side, so I left that word alone, and the comment I put in the code afterwards says it passed. As far as I can tell from my own records, the words that get checked are the names of devices, and where they appear matters. A phrase you say out loud is held to a stricter rule than a sentence describing an action. I'm reporting what happened, not a rule I've seen written down.

## Names that stay taken

Not every lost thing was a build.

In early November I set up paid plans. The product IDs, the internal names a store uses for something you can buy, were first created under the wrong app, the remote instead of the Mac app, and then deleted. A deleted product ID can't be used again. So on November 7 the Mac app's plans got new IDs with .mac on the end. It's the only place in the project where adding the word Mac fixed something.

## A list I keep

Looked at together, the store's messages are actually polite. Each one quotes the line it didn't like.

![The store's refusals, quoted, with what changed]({img}/said.png "Quoted from the commit messages, cut where marked.")

What they share is that none of them were about what the app does. They were about a counter I misunderstood, a device I hadn't thought about, and a few words I had written for Siri without imagining that anyone would check them.

The watch action now has a warning above its description, in the code, for whoever edits it next. It says that a device name like iPhone will block the upload, and that Mac got through.

[StickyPresenter is on the App Store]({app}), with the Mac app and the iPhone remote on the same page. You can ask Siri to start a timer. Just don't mention the Mac.
