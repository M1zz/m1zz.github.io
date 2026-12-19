---
title: Who the app thought you were
description: An allowance app's first price came with two rules to protect families who were already using it. App Review saw the store pages, and the rules, from somewhere I hadn't pictured.
date: 2027-03-17
app: SukSuk Allowance
page: FamilyBank
store: 6790130891
tag: suksuk
image: https://m1zz.github.io/FamilyBank/img/en/og.jpg
---
The English subtitle of my allowance app used to start with "Learn". Since November 21 it starts with "Teach". It's one word in a line most people scroll past, and changing it took a rejection to make me see who that line was talking to.

The app is [SukSuk Allowance]({app}). A family invents its own money, the parents run the bank, and the children get paid, shop, save for interest and try out investing. On November 6 it got its first price. This is about the guesses I built into that price about who would be looking at it, and what App Review's side of the screen showed me.

## The plan, and the people it was meant to protect

The free version kept almost everything: the currency, allowance, the shop, weekly interest, three practice funds and the lessons. The limits were two children and ten things on the family's shop shelf. Plus removed the limits and let you invent your own investments. Pro added barcode payments, a setting that makes prices rise over time, and syncing between devices.

Two kinds of people were never supposed to meet any of this.

The first was children. The purchase screen only ever opens inside parent mode, behind the parents' PIN. On a child's phone, set up in child mode, it never appears at all.

The second was the families who were already there. They had set up a bank for free, and their children had balances in it. The app treats them as Pro for life, and it has two ways to recognise them. If the App Store says this Apple account first downloaded the app as one of the free builds, that's one. If the phone already had a family's bank on it the first time the new version opened, that's the other. Either one is enough.

The next morning I added a third rule, for the store itself. If a phone has never once managed to load the paid products, it doesn't apply any limit. A product that's late to be approved shouldn't leave a parent stuck at a third child with nothing to buy.

Each rule was a guess about who was holding the phone: a child, an old friend of the app, someone the store had let down. All three guesses were generous.

## What came back

The rejection cited two guidelines. One was 2.1(b), which means the reviewer couldn't find the in-app purchases. The other was 2.3.8, which is about what the store pages say.

The first reason had a plain answer. The build that went to review, build 6, was uploaded at 7:24 in the morning on November 6. The purchase screen went into the code at 10:36 that night. App Review had been sent a version of the app with ten things to buy and nowhere to buy them.

But when I went looking, I found a second way the same thing could happen, and this one was in one of the generous rules.

## A test phone with a family on it

App Review installs apps on its own phones. Those phones aren't fresh from the box. If one had been used to look at an earlier version, it might already have a family's bank on it. Install the new version over the top, and the app sees a phone that had a family before the price. That's my second rule. The reviewer becomes a loyal old customer and gets Pro for life. And somebody who owns everything doesn't see a single purchase button.

I don't know if that's what happened to the reviewer. Build 6 had no purchase screen, so it can't have been the reason that time. But the right build on the wrong phone would have failed in exactly the same way, and I would have had no idea why.

I copied the rule from the app as it was before November 21, and as it is now, and ran both on six kinds of phone.

![Six kinds of phone, and whether each one counts as an existing family under the old rule and the new one]({img}/families.png "Both versions of the rule copied out of the app. Only the last row changes.")

The fix is narrow. On test phones, both TestFlight and review, neither sign counts any more. Real families on the App Store are recognised exactly as before. If the app can't read its receipt at all, it still sides with the family. Only the phone that is plainly a test phone loses the welcome.

The rule was written for a parent who'd been using the app since summer. It had never occurred to me that the person most likely to trigger it on the first day was a stranger checking whether there was anything to buy.

## Who the name was talking to

The second reason took longer to fix, because it was in 24 languages.

Fourteen of the store names had a word for children in them. In English the app was called "SukSuk Allowance: Kids Money". In German it ended with "Kinder", in Portuguese "Para crianças", in Finnish "Lapset". Several of the twelve subtitles that changed spoke straight to the child, the way a textbook does. Learn saving and investing. Aprende a ahorrar.

![Six of the store names before and after November 21]({img}/names.png "From the store text file in the app's repository. The last row is the small line on top of a search result picture.")

The fix in the commit is what I took the rejection to mean: words aimed at children had to go from the names, the subtitles and the pictures. Children use this app, but the person who downloads it, sets it up, holds the PIN and pays for it is a parent. Everything about the price had been built around that, and the name said the opposite.

So the names became about the family and the home. "Kids Money" became "Family Bank". "Kinder" became "Familie". The subtitles turned around to face the parent.

![The store subtitle in four languages turning from learn to teach]({img}/subtitle.gif "Before and after in four of the twelve subtitles that changed. The word that changed is the verb.")

That's the "Teach" from the first line. The rest of the sentence stayed the same. In English, Spanish, Portuguese and Vietnamese, the only word that moved was the verb, from the one you say to a child to the one you say to a parent.

The small headlines on the search result pictures followed in 20 languages. In Dutch the line that had said "pocket money for children" now said "pocket money at home".

## The icon

The same morning the icon changed too.

![The old icon with a won sign on a coin, and the new one with a line going up]({img}/icons.png "Both taken from the app's history. The new one was drawn on November 21.")

The commit names two things it removed, the won sign and the leaves that were cut off at the edge, and one thing it would not add, with the guideline number next to it: no child and no character. The coin and the sprout stayed. What's on the coin now is a line going up.

## What the guesses missed

All three of my rules were about who the person holding the phone was likely to be. None of them pictured the one person who was guaranteed to hold it before anybody else: someone on a test phone, checking whether the app does what its store page says.

From there the app looked like this. A name that said it was for children. A subtitle that told a child to learn. And, if the build had been the right one, a phone that had been welcomed as an old friend and never shown a price.

The build that went back to review on November 21 was build 7. It had the purchase screen. It had the narrower rule for test phones. Its pages talked to parents.

The parts that are free haven't changed since the price arrived: the family currency, allowance, the shop, weekly interest, three practice funds and every lesson, for two children and ten things on the shelf. [SukSuk Allowance is on the App Store]({app}), and the purchase screen is still only behind the parents' PIN.
