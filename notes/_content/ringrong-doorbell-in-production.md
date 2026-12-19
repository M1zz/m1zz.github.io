---
title: The doorbell that only rang on my desk
description: Every ring worked while I was building it. In the copy people download, every single one was refused, and the screen blamed their internet.
date: 2027-01-10
app: RingRong
page: FindMe
store: 6758373947
tag: ringrong
image: https://m1zz.github.io/FindMe/img/en/og.jpg
---
When you press a doorbell and nobody comes, you assume nobody's home. You wait a bit, maybe press it again, and go. It doesn't cross your mind that the bell is broken, and the person inside has no idea you were there.

A broken doorbell is about the quietest failure there is. Nobody on either side has anything to report.

I make [RingRong]({app}), a doorbell you print. You put a QR code on your door, your office or your lab. A visitor points an iPhone at it, a small screen opens without installing anything, and they press the button. Your phone goes ding-dong wherever you are, and you can send back "I'm coming out" or "Free in 30 minutes".

At the start of December I rebuilt the whole app around that button. On December 4 I wrote a commit saying that in the App Store version, every ring was failing.

## Two servers with the same name

A ring has to pass through a server to get from the visitor's phone to yours. I use Apple's, which is called CloudKit, and it comes in two copies. One is for development, where I can make a mess. The other is production, which is the real one.

The app picks between them by itself. A build I run from my own computer talks to the development server. The build you get from the App Store talks to production. It's a good arrangement, and it means the copy I press all day and the copy you press have never spoken to the same server.

The server doesn't accept rings from just anyone, either. Each request has to show an ID that the server has on its list. Mine was on the development list. It had never been added to the production list, and the two servers give out different IDs anyway. My app had one ID written in it, and it showed that one to both.

![The same ring sent by the development build and by the App Store build]({img}/two-servers.gif "A diagram of the rule before December 4. The only difference between the two rows is which server is asked.")

So on my desk: accepted, ding-dong. From the App Store: 401, which is the web's way of saying "I don't know you". It wasn't some of the rings, or the ones on bad Wi-Fi. It was all of them.

![Which build showed which ID to which server, before and after the fix]({img}/ids.png "The fix was to register with the real server and have each build show the ID that belongs there.")

The fix was one registration and a few lines of code. It has a comment above it now, which says what happens if you send the development ID to production.

## It wasn't new

This looks like a slip from a week of rebuilding. But when I went back through the history for this article, the mismatch was there on February 8.

That was the day I changed how rings are sent. Before that, the visitor's side had a way of getting in that needed more from the visitor, and I wanted somebody with no iCloud sign-in to be able to ring. The new method did that. The same commit introduced the switch between the two servers, with a single ID for both of them.

The December rebuild changed nearly everything a person can see, and carried that line along untouched.

## What the visitor was told

If every ring fails, somebody should notice. So I looked at what each version of the app actually said when a ring didn't go through.

![What three versions of the app told a visitor in three situations]({img}/messages.png "Read from the code of each version. The wording is shortened.")

The first version, from January, is the worst. It let the owner know as soon as a visitor opened the page, and then showed a banner saying the message had been sent. It showed the banner when the message went. It showed the banner when there was no internet, and when the server said no. The code knew about the failure, because it wrote a line about it in a log that only a developer would ever see. Then it carried on and told the visitor it was done.

February's version fixed that. If sending failed, it said that sending failed.

December's version tried to be more helpful. It said: couldn't ring, check your connection and try again. For most failures that's good advice. For this one it sent a person standing at a door to look at their Wi-Fi, which was fine, and to press a button again that could never work. A vague message would have been closer to the truth.

That sentence is still in the app today. The refusal it was wrong about has gone, but the app still has one message for every kind of failure.

## What the owner was told

The owner's side was calmer. Too calm.

The rebuilt app has a card on the main screen that says "Your doorbell is on". It isn't a decoration. It checks that notifications are allowed, that you're signed in to iCloud, and that your phone has asked the server to pass on your rings. If any of them is missing it tells you which.

All three are about your ability to hear the bell. None of them is about whether anybody can press it. The visitor's button uses a different way into the server than your phone does, and the card never looks there.

There was also a test button in the settings. It sent you a ring by exactly the route a visitor's would take, so it was the right idea. In a copy from the App Store it would have failed and shown the truth, more or less: "Couldn't send. Check your network connection." On my desk it passed.

It had a second weakness as well. When the server accepted the ring, the button said it had been sent and the notification would come shortly. It didn't wait to see. If nothing came, the only one who could know was you, sitting there, deciding how long "shortly" is.

## Waiting for the sound

On December 10 I rewrote that button.

It starts by going through the three things on the card, and repairs the one it can. Then it sends the ring by the visitor's route. Then it waits, up to 20 seconds, for that particular ring to come back to the phone in your hand. Only then does it say that it worked.

![How far each check looked along the path of a ring]({img}/check.png "The card was never wrong about what it checked. It just stopped halfway.")

There are four ways for it to end now, and each has its own words. Something on your side isn't ready. It couldn't be sent. It was sent but nothing arrived in 20 seconds, so look at Focus and your notification settings. Or the notification arrived, and a ring from your door will sound just like it.

The test ring used to be labelled as a test, too. Now it carries the name of your own doorbell and looks exactly like the real thing. A test that looks different from the real thing has already told you it took a different path somewhere.

Looking at arrivals made me look at how they arrive. Along with each ring I'd been asking the system to wake the app in the background so it could write the visit down. Requests like that can be sent at a lower priority, which means late, or without a sound. For a doorbell, late is the same as never. So the rings don't carry that request any more. If you're not looking at the app, the visit is written down the next time you open it.

## The part I can't press from here

On December 16 the app went through a long run of checks on a real iPhone. Making a doorbell worked, and so did the test ring, which came back to the phone as it should.

The report still ends with a list of things it couldn't do, and the first one is this. Take a second iPhone that doesn't have the app. Scan the code on the door. Press the button. See if the first phone rings.

That's the whole product in four short steps, and it's the one thing a run on a single phone can't prove. It needs two phones, a person, and a copy of the app that came from the same place as yours.

![RingRong now: the button a visitor presses and the owner's list]({img}/app.png "Today's app, with sample names. The green card is the one from the story.")

"It works" is a sentence with a word missing. It works here. The February version worked here, and it stayed that way for almost ten months.

[RingRong is free]({app}). When you've stuck the code on your door, go to the settings and run the check once. After that, borrow a friend's phone and ring your own bell.
