---
title: The day "only on this iPhone" stopped being true
description: My worry app promised that what you write never leaves your phone. In November I moved it into your iCloud and changed one kind of document. Making the sentence true again took 157 files.
date: 2027-03-21
app: Worry Parking
page: WorryParking
store: 6813391278
tag: worryparking
image: https://m1zz.github.io/WorryParking/img/en/og.jpg
---
Set up a new iPhone, sign in, open Worry Parking, and the worries you parked on the old phone are waiting for you. Since the version that went out on November 23, that's what happens. Until December 18, the app's settings screen said: "Everything you write stays on this device."

Both things were in the same app for almost four weeks. This is how that happened, and what it took to make the words catch up.

I make [Worry Parking]({app}). When a worry keeps circling, you write it down and park it in a numbered space until a set time later in the day, your Worry Time. Then it comes back, you give it fifteen focused minutes, and you decide what to do with it. What you write there can be the thing you'd least like anyone else to read.

## A promise the app was built around

The app has said the same thing in several ways since its first days. The settings screen, from the first commit, said everything stays on this device and notifications never include your worry. The note after the trial in the first-run screens, added a day later, said your answers stay on this iPhone. The App Store description, written in October, said no account, no servers, no ads, no analytics.

The code was shaped around that promise, and some of it is written down. When I added Siri support on November 4, the commit says the app does not let the system index worries for Spotlight or suggestions, because the whole point of the app is to hide them until pickup time. You can still ask Siri to park something. It just doesn't become searchable.

The Apple Watch app came ten days later, for the worry that turns up just before sleep. You say it once to your wrist and put it down. The commit is explicit that the watch holds no text. It passes your words to the iPhone, which parks the worry and answers with the space number and the time it comes back. The complication on the watch face shows no worry either. And the reminder at Worry Time names only the space: "P3 is ready for pickup."

![A written worry travelling to the places it reaches and the places it doesn't]({img}/where.gif "The worry is an example. Each destination follows a commit or the current code.")

## Moving into your iCloud

Late on November 10 the records moved into iCloud. Each person's worries go into a private database inside their own iCloud account, which only they can read. The app now has its own container there, named in the code, so the records can't drift into anything else. If iCloud can't be opened on a phone, the app opens the same file on the device alone and loses nothing.

Twenty minutes after the container went in, past midnight on November 11, I updated the privacy policy in all 24 languages. The old line said worries and records are stored only on the user's device, and the operator can't access them and they aren't sent anywhere. The new one said they're stored on the device and, if you're signed in, in your own iCloud, private to you.

That was the whole update to the words. Twenty-four files, all of them privacy policies.

![Files touched on November 11 and on December 18]({img}/files.png "Counted from the two commits on each day.")

## The sentence lived elsewhere too

The privacy policy is the document a lawyer would point to. It isn't the one anybody reads. People read the line under the privacy section in Settings. They read the small note with a lock icon after they try parking a worry for the first time. They read the store description before they install. If they have a question, they read the support page, which answered "Can I move my history to a new iPhone?" with: "Everything is stored only on your iPhone, with no account or sync." It went on to say a backup restore would bring it along.

All of those still said "only". The support page was the most specific, and now the most wrong, because the honest answer had become simply yes.

![The same promise in three places, before and after]({img}/sentences.png "The settings and trial text are from the app's code. The store line is from the description in English and Korean.")

None of this changed what happened to anyone's worries. Nobody else could read them before, and nobody else can now. But a person deciding whether to write down the worst thing on their mind is reading those sentences to decide, and for four weeks two of them described an app that no longer existed.

## "No analytics"

The second mismatch was shorter and had a cleaner timeline.

At 1:09 in the morning on December 9 I added Apple's privacy manifest, the file where an app declares what it collects. The commit notes that usage statistics and diagnostics aren't listed, because there was no code turning them on. Eleven minutes later another commit turned them on. Once a day the app now sends an anonymous usage record, and crash diagnostics when something goes wrong. The manifest was updated in that same commit.

The privacy policy wasn't. It still said the app collects no personal information and that there is no server run by the operator. The store description still said no analytics. The build with it went out on December 10.

![What the app said and what the released version did, September to December]({img}/said-did.png "Release dates are from the app's deploy tags. The boxes mark when both were true at once.")

What the record holds is listed now in every language: the day the app was opened, its version, the kind of device, language and region, how many times it was launched, which step of the payment screen was reached, and error reports, tied to a random ID made on install. Nothing you write is on that list. It's kept in Apple's cloud database for the app, not on a server of my own. "Collects nothing" wasn't true, and neither was "no server run by the operator", so both lines came out.

## December 18

Two commits, three minutes apart, at 8:26 and 8:28 in the morning.

The first rewrote the sentence everywhere people meet it. The settings note now says what you write is saved on this device and in your own iCloud, where only you can read it. The note after the trial says the same about your answers. The store description in 25 languages, the README, the landing page and the support FAQ now say: no account, no ads, no tracking, and no one else can read what you write, not even the developer. The privacy summary gained the list of what the usage record contains.

The second fixed the privacy policy itself in 25 languages. It names the real purchases (weekly, monthly and yearly subscriptions, a lifetime purchase, gifts and tips) and says Apple handles payment and the app only checks whether you bought something. "We do not collect personal information" became: nothing that identifies you is collected, only the anonymous usage record. The line about having no server was deleted.

A hundred and fifty-seven files, against twenty-four in November.

"No analytics" became "no tracking" because the first was no longer true and the second still is. The app doesn't follow anyone across other apps or websites and has no ads to follow them for. "Only on your iPhone" became "your iPhone and your own iCloud" because that's where the words are.

The web pages and policy changed that morning. The two sentences inside the app change when the next update goes out.

## What the line under Settings says now

In November the commit that moved the records was labelled as a storage change, and the only words that followed it went into the privacy policy. What I'd missed is that "stays on this device" had never been only a technical claim. It was a reason to write in the app at all, and it had been repeated in every place someone might stop and wonder.

The new wording is longer, and it has to stay true in more places at once. Every one of them is listed in the commit now, which is the most useful thing November didn't leave behind.

[Worry Parking]({app}) is on the App Store. The notification still says only which space is ready.
