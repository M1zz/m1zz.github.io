---
title: You logged lunch. Your friend's phone said you hadn't.
description: In a meal diary shared with friends, an empty space says something about a person. Mine was saying it whenever an upload failed.
date: 2026-12-27
updated: 2026-12-30
app: Sekki
page: RoutineCamera
store: 6755164924
tag: sekki
image: https://m1zz.github.io/RoutineCamera/img/en/og.jpg
---
"Leeo hasn't logged any food today." Under that line there's a button that says Nudge. Press it and the app sends Leeo a little poke about the meal he hasn't recorded.

Now suppose Leeo did record it. He took the photo at 12:40, in a restaurant with no signal, and it's sitting in his own diary looking perfectly normal. The photo never left his phone. Nothing on either screen says so.

I make [Sekki]({app}), a food diary made of photos. Sekki is Korean for three meals. You take a picture before you eat and the day fills itself in. You can also connect with friends, look at each other's meals and cheer each other on. While the diary was only for you, a blank was just a blank. Once friends could see it, a blank meant you hadn't done something, and my app was very free with blanks.

![One lunch photo that fails to send, seen on a friend's phone under the old rule and the new one]({img}/nudge.gif "A drawing, using the app's real wording and its old and new sending rules. The food is sample data.")

## Midnight lunches

The first problems I fixed were the ones you could see.

In July I rebuilt sharing so that it ran on iCloud. Until the end of August, every meal on a friend's screen had been eaten at 12:00 AM. The app was sending along the time of the upload, which was already the wrong thing to send, and the phone on the other end didn't read it. It printed the date of the meal as if it were a time, and a date with no time is midnight.

The photos were cut as well. The card was a fixed height, and the picture was enlarged to fill it, so the top and bottom went missing.

![The same meal card before and after August 31]({img}/crop.png "Rebuilt from the sizes in the code, with a sample photo. A square picture lost about two fifths of itself.")

On August 31 the photos got their own shape back, and the time became the moment you actually took the picture. For older entries, where the real time had never been sent, the card now leaves the time off. I prefer that to midnight.

Those were wrong answers, and a wrong answer at least looks odd. Nobody eats bibimbap at midnight every single day. A missing meal doesn't look odd at all.

## Sent, or so it thought

When you save a meal, Sekki puts that day on a short list of things to send. Five seconds later it sends them.

The old code crossed everything off the list first and then tried to send. If the sending failed, it wrote a line in a log that nobody using the app would ever see, and went on to announce that the upload was complete. The list only lived in memory, too, so closing the app at the wrong moment had the same effect.

There was an even quieter version. If the app hadn't yet confirmed which iCloud account you were using, the sending step simply returned without doing anything. The part that had called it took that as success.

The reading side made the same mistake from the other direction. If your friend's phone couldn't load your meals, it filled those days in as empty. So a bad connection on either phone came out as the same sentence, the one about you not having logged anything.

## One bug was covering for another

I fixed all that on October 19. What surprised me was how long it could have stayed hidden, and the reason was a different bug, fixed less than a day before.

In August I'd changed how the app decides what to send. Before that, it sent the last three days every time, so if you corrected an older meal your friends never saw the change. The new version made a fingerprint of each day, a number worked out from its meals, notes and photos. If a day's number was different from the one saved last time, that day had changed and needed sending.

The tool I used to make those numbers deliberately gives different results each time an app starts. It's documented, and it's a good thing for what it was built for. For a number you want to save and compare tomorrow, it's useless. After every restart, every day looked changed. On a real phone with 44 days of meals, the first new photo sent all 44 again.

That's a terrible waste. It also meant that a photo that had failed on Monday was swept up with everything else the next time you restarted the app and logged something. The waste was hiding the loss.

![Four versions of the sending rule, run on the same lost photo]({img}/retry.png "I rewrote the four versions as a small script and ran them on the same situations. The third one existed only for a few hours.")

Look at the third column. In the early hours of October 19 I made the fingerprints stay the same between restarts, and the waste went away. With only that fix in place, a photo that failed was gone from your friends' view for good, unless you happened to change something else on that same day. The second fix went in that night, and the next release came after both of them.

Now the list is kept on the phone, and a day that fails goes back on it. Opening the app is enough to try again. And when your friend's phone can't load your meals, it says it couldn't load them and offers to retry.

## Blanks that should have been there

The same evening I went through the rest of what happens between two people, and some of it was the opposite problem. Things that ought to have been gone were still there.

Delete one meal out of three and your friends went on seeing it, because the app sent the two that were left and never mentioned the third.

Removing a friend was stranger. In Sekki, a friendship is two notes, one written by each person, and you can only touch your own. To remove someone, the app deleted your note. Theirs was still there, still saying "friend". My app looked at a note from them with no answer from you, and drew the only conclusion it knew.

![What my phone shows when I remove a friend, before and after]({img}/unfriend.png "The app's rule for reading the two notes. An orange box is what I got for removing someone.")

You'd remove a person, and the next time the screen refreshed, they'd be asking to be your friend. So now your note isn't deleted. It's changed to say no. Having no answer and having said no look alike when you read the code quickly, and they couldn't be further apart if you're the one who said it.

That day's work also added the things that should have been there as soon as people could see each other's photos and write under them: blocking, reporting, and an invitation you can send to somebody who doesn't have the app yet.

## It still said it, sometimes

When I checked every claim in this article against the code, the sentence from the top turned out not to be completely fixed. The first version of the article ended by admitting that. Version 2026.52.3 fixes it, so here is what was left.

![The friend screen when loading failed, before the fix, with two messages that disagree]({img}/still.png "Drawn from the code before the fix. The two messages were decided separately, and only one of them knew that loading had failed.")

If your friend opened your page and nothing loaded, the middle of the screen admitted it. But the line above it was decided on its own. It only checked whether it had any of today's meals, and it had none. So the two sat on one screen, the first saying you hadn't logged anything, with a Nudge button, and the second saying the app had no idea. Now the first line appears only when your day has really been loaded and there's nothing in it.

Another one took longer to show. To save data, a friend's phone keeps what it has already seen. Days more than three days old were kept as they were, including days that were empty, because I'd assumed the past doesn't change. But a photo that arrives late changes the past. Now, when your friend looks back at an empty day, their phone asks about it again, up to once a day, until the day is more than a month old.

The last one was on the sending side. The list was kept on the phone by then, but a day was still crossed off just before it was sent, so if the app was closed halfway through, that day could be lost. Now a day comes off the list only once it's known to have arrived.

All three were the same habit as the first bug. Whenever the code wasn't sure, it wrote down whatever answer was handiest.

![Sekki today, with a day's meals and one meal opened]({img}/app.png "Today's app with sample meals.")

[Sekki]({app}) is on the App Store, and logging meals and sharing them with friends are free. If a friend nudges you about a lunch you've already logged, please don't be cross with them. The photo may not have left your phone yet. Open the app when you have a signal and it'll go.
