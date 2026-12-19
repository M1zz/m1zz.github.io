---
title: Two bars are enough
description: One look through a shaky camera isn't enough to read sheet music. Here's how two bars, read many times and one note at a time, made it work.
date: 2027-01-24
app: StaffSinger
page: StaffSinger
store: 6779262832
tag: staffsinger
image: https://m1zz.github.io/StaffSinger/img/en/og.jpg
---
You're looking at a line of music you've never heard. You know where the notes sit. You can even name them, slowly, with a finger on the page. What you can't do is hear it, and there's no piano in the room.

[StaffSinger]({app}) is my iPhone and iPad app for that moment. You put the notes in and it plays them, so you can sing along. Since its first day, June 7, 2026, it has held exactly two bars. You can't scroll to a third one, because it isn't there.

![The StaffSinger screen with two bars of music above a piano keyboard]({img}/app.png "The whole score. Two bars, and a keyboard to fill them.")

Two bars sounds like a limit someone forgot to lift. This is the story of how it ended up holding the whole camera feature together.

## Copying is the boring part

In the first version you pressed the staff, dragged up or down until you heard the right note, and let go. It's a nice way to write one note. It's a slow way to write twelve when the printed page is right there beside your phone.

A commit from September says it plainly: having the score in front of you and still copying it note by note is the biggest friction. By then I'd been at that problem since the second day.

My first answer didn't read anything. You took a photo, cropped it to two bars, and it floated over the app as a see-through guide while you copied by hand. The next day I added a button that tried to read the notes from the photo. It knew three things: a filled head was a quarter note, an open head with a stem was a half note, and an open head alone was a whole note. Eighth notes weren't on the list. When it finished, the app told you the result was experimental and asked you to fix it by hand.

I wanted to see how bad it really was. So for this article I took the June reader and the current one out of the repository, drew two bars of a tune you probably know, blurred them a little, and gave both the same picture.

![A blurred two-bar score with the June reading, one of twelve right, above the current reading, twelve of twelve right]({img}/readers.png "The same picture through both readers. I drew the score for this test. A phone photo would be messier.")

The June reader got seven note names and then ran out of room, because it had stretched the eighth notes into quarters and turned one quarter into a half. Only one of the twelve had both the right name and the right length. With a perfectly sharp copy of the picture it did worse: it called every head a half note, and four of those fill two bars.

It stayed that way for five months.

## One look is never enough

On the night of November 15 I rebuilt the reader. It now finds note heads by wearing the ink down until only the fat parts are left. It counts beams, so it knows eighths and sixteenths. It skips the lyrics under the staff, and a wrong length in one bar no longer pushes the next bar sideways.

That made it good on a still, clean picture. A phone in someone's hand is something else. It tilts, it blurs, and it throws a shadow on the page. To see what that does, I made a fake shaky hand: small tilts, blur, a shadow across the page, a bit of sideways smear. Over 2,400 frames, the current reader got all twelve notes right in about half of them.

So one photo is a coin toss. What saves it is that a camera can look again.

That same night the camera stopped waiting for the shutter. You hold the two bars inside a frame on the screen, and the app reads about five times a second. The commit compares it to a long exposure: one look is weak, and many looks pile up into a picture. If five of the last eight readings were the same from the first note to the last, the app believed them.

I can only do that because it's two bars. You can hold two bars still enough, at a size the reader likes. The frame even warns you when it sees more than two and asks you to come closer.

## One note at a time

The five-times rule lasted less than a day. It had one weak spot, and it was a bad one for a tool like this.

Say the camera sees eleven notes perfectly and can't make up its mind about the fourth. Once it's an F, then a G, then an F that's twice as long. Every full reading is now different from the one before it. Five matching ones never come, so the app keeps waiting, and it can't tell you why. Eleven good notes are held back by one.

By that evening I'd replaced the rule. Now the notes settle from the left, one by one. When three recent readings agree on the first note, that note turns blue on the page and you hear it. Then the app works on the second. If six tries go by and the readings still don't agree on a note, it marks that one red and moves along to the rest.

![Eight readings of the same two bars with one note changing every time. The old rule gives nothing, the new rule gives eleven notes and one red]({img}/rules.png "Both rules copied into a small script and fed the same made-up readings. Only the fourth note is unsteady.")

It's slower on an easy page. Twelve notes need at least twelve readings, because only one can settle at a time. I think that's a fair price, and the waiting feels different when the notes ring out one after another.

![Shaky frames of a score, with notes settling in blue one after another from the left]({img}/settle.gif "The current app's own code on 26 made-up shaky frames. Only 12 of them were read fully right, and all 12 notes still settle.")

## Pointing at the trouble

The red mark turned out to be the useful part, and half an hour later I'd built a screen around it. When the last note settles, the picture freezes with a name written by each note. The red ones are where the app gave up.

If a note looks wrong to you, tap it and it turns red too. Then you can ask the app to read only the red notes again, and the rest stay as they are. You can also start over, or put everything in as it is and fix it later.

That only works because there's so little to look at. On a full page, checking every head against its label is a chore most people would skip. On two bars you've finished before you've decided whether to bother.

## Hum the one that's wrong

Some notes will still be wrong once they're in the app. The reader doesn't know rests, chords, or a sharp printed in front of a note. So the last step is a person fixing one note, and I'd worked on that two weeks before the camera got good.

You pick the note, then press a key on the small piano. Or you hold a button and hum. The app listens on the phone itself, writes over the note you picked, and moves to the next one.

Humming had one catch. A printed melody often sits higher than the voice in the room. If you hum a low A to fix a note up in the staff, writing down exactly what you sang would drop the note two octaves, far below the lines.

![A row of piano keys: a hummed A2, a wrong note G4, and the corrected note written as A4]({img}/octave.png "The rule from the app, with a low voice. The wrong note tells it which A you mean.")

So the app takes only the name from your voice. The octave comes from the score: it picks the A closest to the note you're fixing. If the reader missed by a step or two, its mistake is still a good hint about where the right answer lives.

That's the same idea as the red notes, seen from the other side. The machine's bad guess still carries something useful, as long as the piece is small enough for a person to look at it and say which part is bad.

## Still two bars

I've added clefs, rests, triplets and a second voice since June. The staff never got longer. I'd want a much better reader before I tried a whole page, and I'd need an answer for how you'd check it.

In the meantime, two bars is a decent amount of music to learn at once. You hear them, you sing them, and then you move the frame along. [StaffSinger]({app}) is free to write and listen with, and you can try the camera a few times before paying for it.
