---
title: Two apps, one database, and every shared file copied by hand
description: For four months my Mac app and my iPhone app lived in separate repositories and read the same iCloud data. They kept the code that read it in step by copying files across. Then I moved them into one.
date: 2027-03-31
app: Rainbow of Desire
page: ScheduleDensity
store: 6755280882
tag: rainbow-of-desire
image: https://m1zz.github.io/ScheduleDensity/img/en/og.jpg
---
Both repositories begin the same way. Their first commit is called "initial commit after splitting the project", and the two were made on July 23 at 00:49, one second apart. From then on, one held the iPhone app and the other held the Mac app.

I make [Rainbow of Desire]({app}), an iPhone app that draws how full your weeks are, with a to-do list beside it. Its Mac version reads and writes the same records in the same iCloud database. A to-do written on the Mac is a to-do on the phone. That only works if both apps agree, down to the letter, on what a to-do is.

For four months they agreed by copy. When a shared file changed in one repository, I copied it into the other. On November 18 I brought the Mac repository into the iPhone one, with its whole history, and folded the copies into one folder. This is what the copying cost before that, and what the merge found.

## Seventeen minutes apart

The first written warning is in an iPhone commit on August 25. Its last lines list what's left to do, and one of them says four shared files have now drifted from the Mac repository.

Three days later the drift went both ways in the same evening. At 21:10 on August 28 the Mac app caught up with the iPhone app. Each step of a to-do had a "start condition", like "ready now" or "needs a decision", and the iPhone had renamed them and changed how they were judged. The Mac commit copied the names and the logic across, and says why: "both apps use the same CloudKit data, and they were calling the same thing by different names and giving different answers to the same question."

At 21:27, seventeen minutes later, the iPhone commit removed the start conditions from the detail screen entirely. People opened that screen to split a to-do and set its dates, and the chips were in the way.

The next morning the Mac followed again and took its own condition menu out. The commit records what it found: the step row still held a menu with nothing inside it and nothing on its label, an empty shell where the menu had been.

![Two repositories, one evening]({img}/twins.gif "August 28 and 29, with the times from each repository's commits. Each side was catching up with a version the other had already left.")

Neither app was broken. Each was correct against a version of the other that had stopped existing.

## The day the copies cost something

On August 30 the Mac copied the iPhone's newest way of judging steps and wrote the rule down: the logic and its storage are shared, so they're duplicated with the same content, and if only one side changes, the two apps say different things about the same step.

Two days later, on September 1, the price of that rule showed up. I was finding out why the two apps couldn't pass a single to-do between them, and on the way I found that the iPhone's copy of the models was 27 fields behind the Mac's. Same store, same records, different shapes. The iPhone saved to-dos all the time, and every save could quietly drop the fields it didn't know about.

That commit ends with a warning and a plan: "As long as the two repositories copy the models by hand, they will drift again. Move them into a shared package."

I didn't, not for another two and a half months. New fields kept being added twice. On September 19, for example, the iPhone added a field it had no screen for yet, because the Mac had started writing it and "the same field has to exist on both sides with the same name and type".

## Two apps in the store, too

The split wasn't only in the code. In the App Store they were two different apps, with two different bundle identifiers, so they had two separate sets of things to buy.

On October 17 I wrote down the six plans, three per app, with the same names and prices on both. To make a purchase in one app count in the other, each app wrote a small mark into the shared iCloud database. The same morning I turned on Family Sharing for all six. The change went into both repositories as two commits with the same message, made in the same second.

On November 11 the Mac app moved onto the iPhone app's store record. It now uses the iPhone's product IDs, so one purchase covers both. It still reads the marks the old Mac app left, so anyone who bought there stays unlocked.

## Bringing the history over

On November 18 at 13:53 the Mac repository came into the iPhone one, under a `macOS/` folder, with its history: 212 commits and 560 files. The commit message says the code hasn't been touched yet.

At 15:42 both apps became targets in one Xcode project. From 16:18 to 21:29 eight commits each took a group of files that existed twice, kept one, and moved it to a `Shared/` folder that both targets compile.

![Eight commits on November 18]({img}/shared.png "Lines removed and added by each commit that folded two copies into one. Counted from the commits.")

Together they removed 4,759 lines and added 1,121. By the end of the evening `Shared/` held 23 files.

## What "the same file" meant

I had believed most of these files were the same. The first commit of the eight, for files both apps carried, lists how the eight files it took actually compared. Three were the same. Two differed only in their comments. One had an icon only the Mac had. Two had different logging.

The bigger files held real differences, and the commits list them:

![Differences found while folding the copies together]({img}/differences.png "Each row is from a November 18 commit. The kept side is the one the merged file follows now.")

The word matcher that guesses whether a step is a five-minute job was the clearest case. The Mac version matched English words as whole words. The iPhone version matched inside words, so "some" could be found in "handsome". The Mac version knew Chinese and Japanese words for sleep when it spotted a sleep routine, and the iPhone version didn't. The Mac read the steps of an "any order" group in a different order from the iPhone, so the same to-do, from the same record, had a different next step depending on which device you looked at.

None of them came with a crash or an error message. They were the slow kind of difference: two people, both of them me, making reasonable changes to two copies.

## The crash that wasn't the merge

The same night, the iPhone app crashed as soon as it opened.

At 21:41 I had updated a package of shared code I use across my apps, and wrote the release notes. The new version of that package had a check that built a table of the app's languages, one entry per language. It got the list from the app bundle. The iPhone app's settings file still named two languages, Korean and English, by hand, and the app's 24 language folders named them again. Korean appeared twice in the list, the table refused a duplicate key, and the app stopped.

![Where the second Korean came from]({img}/crash.png "Two sources for the same list. One had been written by hand and never taken out.")

The fix at 22:30 removed five lines from the settings file. The language folders now say which languages the app has. At 23:05 the package itself stopped crashing on a repeated language.

Nothing about the crash came from the eight commits that afternoon. It came from a list written by hand, which did no harm until new code read it alongside the folders.

## One folder

The warning on September 1 asked for a shared package. What I ended up with is simpler. There's no package and no version to bump. There's a folder that two targets compile, and a change to a file there is a change for both apps in the same commit.

Since then the Mac and iPhone ship from one repository, with one set of release notes. The kind of commit that said "align with iOS" has nothing left to align.

[Rainbow of Desire is on the App Store]({app}), on iPhone and Mac. A to-do you write on one is the same record on the other, read by the same code.
