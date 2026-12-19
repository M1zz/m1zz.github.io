---
title: The notebook that almost synced to the wrong cloud
description: I gave my note-taking app one iCloud permission so it could send anonymous usage counts. The app's database took it as an invitation, and the next launch crashed.
date: 2027-03-08
app: LectureQ
page: LectureQ
store: 6794597095
tag: lectureq
image: https://m1zz.github.io/LectureQ/img/en/og.jpg
---
On October 16 I rewrote the privacy policy for my app. The old version said it collected nothing, sent nothing and never talked to a server. The new one said it would now send a few anonymous usage counts, and it listed what was left out: names, contact details, location, and anything you write. Lectures, questions, answers and notes would stay where they were.

That sentence was true about the code I meant to write. About nine and a half hours later I found out it wasn't quite true about the code I had written. Nothing had left anyone's Mac. But the next commit says that if one thing had gone differently, the whole notebook would have been uploaded to the container meant for those counts.

[LectureQ]({app}) is a notebook for questions you have during a lecture. You type the question when it comes up, the app remembers when, and later you write the answer next to it. It started as a Mac app in July and has run on iPhone and iPad since November. Everything in it is your own writing, which is why where it gets stored matters.

## One line in a permission list

Apps on Apple platforms ask for abilities through a list of permissions that ships with the app. To send usage counts through iCloud, LectureQ needed one new entry: permission to use an iCloud container, a storage space with a name. The container it got was the one that collects anonymous statistics. I added it, along with permission to use the network, at 17:14 on October 16.

It looked like a change to one corner of the app. The statistics code would use the container, and nothing else would know it was there.

Something else did know. The notebook itself lives in a database built with SwiftData, Apple's framework for saving an app's data. When you set up a SwiftData store you can say whether it should sync through iCloud. If you say nothing, the default is "automatic". Automatic means: if the app has an iCloud container in its permission list, use the first one and start syncing.

Until that afternoon the list was empty, so automatic meant nothing. After 17:14 the list had exactly one entry, and it was the statistics container.

![How one permission sent the notebook towards the wrong container, and the two fixes after it]({img}/path.gif "Three states of the same setting. Redrawn from the commits of October 16, October 17 and November 14.")

## Why it crashed instead

What saved the notes is that the database couldn't open at all.

Syncing through iCloud has rules for how data is shaped. Every saved value needs a default, so a record that arrives half-filled from another device still makes sense. LectureQ's notebook didn't follow those rules, because it had never been meant to sync. So when the store tried to start syncing, it refused to open. The error code was 134060.

What happened next was older than any of this. Back in July, in the very first version, I'd decided what the app should do if its database wouldn't open. My notes from then say: don't delete the file, stop the app, prevent data loss. The code was one line that ends the program on purpose, with a message in the developer log. The idea was that a crash is better than an app that quietly starts over with an empty notebook and writes over the one you had.

So the app crashed the moment it launched. The fix went in at 02:39 the next morning, and its message has this sentence in it: even if it had opened, the notebook would have gone up to the statistics container.

## Nine and a half hours

![A timeline from 17:14 on October 16 to 02:39 on October 17]({img}/hours.png "Commit times from the repository. The next build after this was made on October 23.")

The window was short. No build was made between the two commits. The next one was made on October 23, version 1.0.1, almost a week after the fix, so the broken version never reached the store.

That's luck as much as anything. If the notebook had happened to follow the sync rules, the store would have opened, there'd have been no crash, and the first sign of a problem would have been someone's lecture notes sitting in a container I use to count launches. The crash was the good outcome.

## Saying no out loud

The fix itself was one word. The store setting now says, in so many words, that it doesn't sync: none instead of automatic. The same went into the setting for the sample notebook I use for screenshots. The commit says the data stays on this Mac, the same as the privacy policy.

Eighteen seconds later a second commit added the app's first unit tests. There were thirteen of them, most about other things, like reading imported notes and working out times. One was about this. It builds the real store setting, the one the app uses, and checks two things: that it names no iCloud container, and that a lecture can be saved to it without an error. It runs inside the app, with the same permissions the app has, so it sees the same list the database sees. If anyone added a container and forgot the setting, it would fail before a build went out.

## Then I wanted it to sync

A month later the rule had to flip. On November 14 LectureQ became one app for Mac, iPhone and iPad, and the point was that a question you type on your Mac during a lecture is on your phone on the way home. That's iCloud syncing, the thing I had just switched off and tested for.

This time it was done on purpose. Every value in the notebook got a default, and links between records became optional, which are the rules that had made the store refuse to open in October. The app got its own container, named after the app, and the permission list now has two entries. The notebook's container is first.

So automatic would probably pick the right one now. I don't rely on that. The setting names the notebook's own container directly, and a comment above it says why: the other container is for anonymous statistics and feedback, and notes must not go there.

![The same test before and after November 14]({img}/tests.png "The test kept its body and changed what it expects.")

The test changed on the same night. It used to check that the store had no container. Now it checks that the container is exactly the app's own, and that it is not the statistics container. That second check is there because of October. If the order of the list changes, or someone takes the name out of the setting, the test will say so.

## What happens when it won't open

There was still the crash itself. In October it was the right thing in the wrong place. It protected a file nobody had broken, by closing the app in front of the person using it, with a message only I'd ever read.

On November 2 that changed too.

![What the app does when its notebook won't open, before and after November 2]({img}/fail.png "The first message is translated from Korean. The alert is redrawn from the app's text, not a screenshot.")

Now, if the notebook can't be opened, the app still doesn't touch the file. It opens an empty notebook in memory for this run only, and it tells you so. The alert says your saved records haven't been deleted, that anything you add now won't be saved, and that you should close the app and open it again. It's in every language the app speaks.

That's less dramatic than a crash, and more honest. The file is as safe as before. The difference is that you know what's going on, and you aren't left with an app that disappears when you open it.

## Writing the defaults down

The permission was added for my statistics code, and it changed what a different piece of code did, without that code being touched. The database had no line of mine calling iCloud. It read the permission list and acted on it.

So now the settings that matter are written out in full, even where the default is what I want. The notebook names its container. The sample notebook says it doesn't sync. And a test checks the answer, so the next time I add a line to that list, I'm not relying on remembering this.

[LectureQ is on the App Store]({app}) for Mac, iPhone and iPad. The first ten lectures are free, and so is syncing them between your devices, through your own iCloud and the app's own container.
