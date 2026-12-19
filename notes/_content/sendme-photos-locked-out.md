---
title: The photos arrived, and nobody could open them
description: A guest's screen said Done. The host's screen said None. Both were telling the truth about a photo locked with a key I'd already thrown away.
date: 2027-01-28
app: SendMe
page: moa
store: 6815054026
tag: sendme
image: https://m1zz.github.io/moa/img/en/og.jpg
---
Here are two phones, a few minutes apart. The guest's phone says "Done (sent through iCloud)", with a green tick. The host opens the album, the app checks iCloud, and the line for photos sent from afar says "None".

The photo is there. It's sitting in iCloud, whole and undamaged, and the host's phone has just looked straight at it. It can't open it, and it never will.

I make [SendMe]({app}), an app for collecting the photos everyone else took. You make an album and show a QR code. Your guests point their iPhones at it, pick their photos and send them, in full quality and with the time each one was taken. The important part is that a guest doesn't install anything. That one condition shapes nearly everything else in the app, and it's how the key went missing.

## Everything has to fit in the square

A guest without the app gets an App Clip. It's a small piece of the app that iOS fetches when you scan the code, and that goes away again later. It knows nothing about you. It has no account, no list of friends, and no memory of the last party. It isn't allowed to look around the room for the host's phone either, which a full app can do.

So whatever it needs to know has to be in the QR code.

![What the QR code carries]({img}/inside.png "Apart from the name of the event, none of this is meant for people to read.")

The first three days of the project, in September, were mostly about where the photos should go after that. On day one I had a small server of my own in the middle. On day two I removed it, and let the guest's phone send straight to the host's phone over the same Wi-Fi. It's quick, it costs nothing, and the photos don't stop anywhere on the way.

It also needs both phones on one network, and the host's screen open. People go home. Screens get closed. So on day three I added a second route. If the direct one fails, the App Clip leaves the photo in iCloud, and the host's app picks it up later.

That place in iCloud is a shared one, so nothing goes in unlocked. The App Clip locks each photo first, with the key from the QR code. Only somebody who has that code can open it. It looked neat. The guest already had the key in their hand, and so did the host.

## A key with a short life

Here's the sentence that was on the host's screen, under the code:

> Photos arrive only while this screen is on. It won't turn off by itself. The QR code changes each time you reopen the screen.

It had been that way since the direct route was the only route. Each time the host opened the album, the app made a new key. For sending straight from phone to phone that's harmless. Closing the screen ends the sending anyway, and if somebody turns up with an old code they're told to scan again, with the new one right there in front of them.

Then I gave the same key a second job. It now had to open things that had been locked earlier, perhaps hours ago, by a phone that had left the building.

Think about when the second route is used at all. One case is a guest on a different network while the host's screen is still open. That worked. The other is that the host has closed the screen. That's the one I'd written down as a reason for building it, and it's exactly the one where the key is gone.

![A guest sends after the host has closed the screen]({img}/two-keys.gif "A drawing of the old rule, in the order things happen. The photo itself is never damaged.")

The second route worked best when you hardly needed it.

## Nobody was told

Losing the key was one mistake. Keeping quiet about it was another.

The guest's phone had done its work. The photo had been locked, sent and accepted, so "Done" was fair. It even added that the photos would reach Photos when the host opened the app.

On the host's side, the app fetched the list and tried its key on each item. If an item didn't open, the app skipped it and moved on. It didn't count it as a failure, though the screen had a way of showing how many had failed. After skipping everything, the list had nothing in it, and the word for that is "None".

I'd even written a message for this. "Couldn't unlock this photo. The QR code may belong to a different event." It was in the app, and it had been translated. No path in the code led to the screen it was supposed to be on.

To be sure I was reading all this correctly, I took the few lines that make a key, lock a photo and open it, and ran them outside the app. Three openings of the album, three codes, and one photo locked with each.

![Which photos can be opened, under the old rule and the new one]({img}/keys.png "The actual result of running the app's locking code under both rules.")

Under the old rule a photo opens during the same visit in which its code was shown. One visit later it's shut for good.

## One key for the whole event

On November 21 I changed it. The key is made once, when the album is made, and saved with it. The code you showed at seven o'clock is the code you show at midnight, and a link you sent last week still works.

The host's phone also tries to come back on the same port, so an older code can still find it directly on the same Wi-Fi. If the port has been taken in the meantime the code changes a little, but the key in it doesn't.

And since locked photos could now wait safely, the host no longer had to sit there with the screen open. The app collects them when it's opened, and now and then while it's closed, whenever iOS decides to wake it, and then tells you. That isn't instant. I don't get to choose when.

The calendar was kind. The app first came out on the App Store on November 30, nine days after this fix. The mistake had been in it for two months by then.

## Opening it with no code at all

There was an earlier problem with the same root, and that one was found by somebody else.

In the autumn Apple's reviewers turned the app down, because they'd met an error after scanning. Looking for it, I found that an App Clip can be opened with no event in its link. There's a default link, and one Apple uses for demonstrations, and neither knows anything about your party. When that happened mine said it couldn't open, and that this wasn't a valid invite link. It also said so only in Korean.

![What the App Clip says when its link has no event]({img}/no-event.png "Redrawn from the text in the code, shortened. The old screen existed only in Korean, so its English here is my translation.")

It was accurate, and there was nothing you could do with it. Somebody who has just opened a thing they never installed has no settings to look in and no back button that helps. The only useful step is to scan the host's code, so now the screen tells them that, in three lines. There's no error any more, because from where they're standing nothing has gone wrong yet.

## What a lasting key costs

A code that always works also works for people you didn't mean to have it. If someone passes the link on, the next person can send to your album too.

By the end of November I'd decided to lean on this. SendMe is now a shared album, and whoever has the link is a member. There's no list of people to add one by one. But it meant that photos couldn't go straight into your own library any more, as they used to. Since December 5 they wait in a tray until you've looked at them. You mark the ones you don't want, and the rest go into Photos in one go.

![SendMe now: what a guest sees and the host's album]({img}/app.png "Today's app with sample photos and names.")

Some limits are still there. A guest has to keep the screen on until everything's sent. Through iCloud, a single file can't be bigger than 60 MB, so long videos need the same Wi-Fi. And the app still passes silently over anything it can't unlock. With one key per album there shouldn't be any. The September version made no room for them either, so it ought to say something.

Next time you're at a party, [make an album in SendMe]({app}), which is free, and let a few people scan the code. Then close the app and go and have some cake. Until November, that was the wrong thing to do.
