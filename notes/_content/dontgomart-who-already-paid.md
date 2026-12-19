---
title: Who already paid?
description: My app changed its price four times in three years. When I put paid plans back in, the hard part wasn't what to charge. It was working out who had already given me something.
date: 2027-04-06
app: DontGoMart
page: DontGoMart
store: 6450387984
tag: dontgomart
image: https://m1zz.github.io/DontGoMart/img/en/og.jpg
---
One product in my app has had three jobs. In 2023 it was a cup of coffee you could buy me. In February this year the same product, with the same ID, was the one-time purchase that unlocked everything. Today it's sold as lifetime Pro. Anyone who bought it at any point owns lifetime Pro now, without doing anything.

That last part wasn't luck. It was one of the first things I sorted out on the night of November 6, when DontGoMart got paid plans again.

I make [DontGoMart]({app}). Most big supermarkets in Korea close on set days each month, and the app tells you whether your store is open today. Between February and November it went from locked, to entirely free, to three plans. I'll keep the reasons out of this, because my records say what I changed and not why. This is about the question the change forced on me: who has already paid?

![What the app charged for, from 2023 to now]({img}/timeline.png "From the app's commits. The years before 2026 are squeezed.")

## Four prices

The coffee came first, in June 2023. You could buy it once.

On February 26 this year I put locks in. A free user could follow one store and had no reminders, and the coffee product became the purchase that opened it all. That lasted four months.

On June 25 I opened every lock. People who had bought the coffee got a supporter badge in settings, and the note in that commit says the badge, once given, is never taken back. In July I deleted the old locking code and added tips, which you could buy again and again and which unlocked nothing.

On October 31 I moved the tips to a new screen. One line in that commit matters for everything after it. It says the supporter mark stays switched on, so that people who tip now can be treated as Pro later. There were no paid plans then. It was a promise made in advance.

Then on November 6 came three plans: free, Plus and Pro, each with weekly, monthly, yearly and lifetime options.

## Drawing the line

Free keeps the whole reason the app exists. The closing days, today's answer, the calendar, reminders, the widget for the next closed day and the card you can share. You can also add two stores of your own with your own pattern of days, and three restaurants. Plus is for people who keep track of lots of places, so it removes those counts and adds the taller story-sized share card and video. Pro is for people who want to know without opening the app. It adds three more home screen widgets, lock screen widgets, and filling in a restaurant's days off from a map link or a screenshot.

![What the free version could do in February and in November]({img}/scope.png "Reminders, the part that actually stops a wasted trip, went from locked to free.")

Compare that with February. Back then reminders were locked, and a reminder is the one thing that can stop you getting in the car. In November they're free, and the locks moved to things you'd only want once the app is part of your week.

## Who has already paid?

With plans in place, someone opening the update would see a free plan with limits. For some people that would be plainly unfair. So before anything was locked, the app had to recognise three kinds of people and make each of them Pro.

The first is anyone who bought the coffee. That's the easiest, because Apple keeps a receipt for a one-off purchase forever, on every device you sign in to. I didn't make a new lifetime Pro product. I made the coffee into it. Owning it means owning Pro, whether you bought it in 2023 or last week.

The second is anyone who had the app while everything was free. Apple tells an app which build you first downloaded. The last build before the paid plans was build 8, and build numbers have never been higher than that before it. So if your first download was build 8 or lower, you're Pro. That includes people who arrived while the locks were on. They were here before the plans, and the line I drew was "before" and "after".

The third is anyone who tipped while it was free. Tips leave no lasting receipt, so the app had been keeping its own record on the phone and in iCloud since July. That's the mark the October commit promised to keep. If it's set, you're Pro.

A tip made after November 6 doesn't count. It still unlocks nothing, by design, and the old supporter mark doesn't grow any more.

![The app's rule, run on five people]({img}/who.gif "The order is the app's. A receipt settles it. Without one, it checks for an old tip, then the first build.")

## Not knowing yet

There's a gap in all this that's easy to miss. Right after an update, before you open the app, nothing has checked your receipts yet. Your widgets still draw, though. If they read "no plan on record" as "free", someone who bought lifetime Pro would update overnight and wake up to a locked widget on their home screen.

So the app keeps two different kinds of nothing apart. A plan written down as free means free. No plan written down means the app hasn't looked yet, and the Pro widgets stay open until it has. The note in that file says it plainly: lose that difference and people who already paid get locked out.

## The next morning

Two things went wrong in the first hours, and both were about the same question from the other side.

At 00:52 I had to change a product ID. The ID I'd written into the code for lifetime Plus had been deleted in App Store Connect, and once an ID is deleted there, it can't be used again. The code moved to a new ID that night.

At 05:14 I dealt with the opposite case. Paid products go through review on their own schedule. If the app went out before they were approved, or if a phone simply couldn't load them, a free user would hit the limit on their third store and see nothing they could buy. They'd be blocked from paying. So now a phone that has never once loaded the paid plans isn't limited at all. Once it has loaded them, it remembers, so being briefly offline later doesn't remove the limits.

Less than a minute later I fixed the words. The app's web pages in 23 languages still said every feature was free. They now say what's free and what isn't, and they also say that a tip doesn't unlock anything.

## What it adds up to

When I write it down, the rule turns out to be short. If you gave the app something while it was asking for nothing, money or simply your time, you keep everything. If the app can't tell yet, it acts as if you're one of those people.

![DontGoMart today: the answer, still free, and choosing stores]({img}/app.png "Today's app.")

I think it's the right way round. An app that tells you when a shop is shut runs on being trusted, and a person who opens it after an update to find their reminders gone, or their widget locked, has learned that it can't be.

[DontGoMart is free to download]({app}). The closing days and the reminders stay free, and so does everything you already had.
