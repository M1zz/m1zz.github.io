---
title: The code that checked the Wi-Fi was cutting it off
description: I added a step to make sure my app had really joined the network. It gave up after five seconds and undid connections that were working.
date: 2027-01-11
app: MyFi
page: WifiSnap
store: 6793472383
tag: myfi
image: https://m1zz.github.io/WifiSnap/img/en/og.jpg
---
You type the name of the café's Wi-Fi and its password, both correct. Your phone starts to join. The app you used is watching, to make sure it worked. After five seconds it hasn't seen proof, so it decides you must have got something wrong. It removes the network, your phone drops off, and a message says the Wi-Fi couldn't be found.

That was my app, for four days this summer, and the part that broke it was the part I had added to make it more careful.

I make [MyFi]({app}). You photograph the Wi-Fi sign on a wall, it reads the name and password, and it joins your phone to the network. It also turns a network you know into a QR code, so the next person doesn't have to type anything. Joining is the whole point of it, so it's an embarrassing place to have a bug. This is how I got there one reasonable step at a time.

## Yes doesn't mean yes

An iPhone app can't join a network by itself. It hands iOS a name and a password, iOS asks you for permission, and then iOS answers the app.

The first version, from July 20, took that answer at face value. If iOS came back without an error, the app said "connected" and moved on.

The trouble is what that answer covers. It means iOS has accepted the settings. It doesn't mean the phone is on the network. You can hand over the name of a network that doesn't exist, and you still get no error. The phone quietly does nothing.

For an app that reads names from photos, this is common ground. A camera misreads one letter, the app asks for a network nobody has, iOS raises no objection, and the app saves the wrong name as a success.

## So I added a check

On July 30 I fixed that. After iOS said yes, the app would ask a second question: which network is this phone on right now? If the name matched, good. If not, it waited a second and asked again, for five seconds.

When the time ran out, it cleaned up. A network that doesn't exist shouldn't sit in your settings forever, so the app deleted what it had just added and told you it couldn't find that Wi-Fi.

Read as a plan, it's hard to argue with. Made-up names stopped being saved as successes. I had also closed the other door, so nothing read from a photo was kept until a connection had really gone through.

What I hadn't thought about was the meaning of silence.

## Silence for five seconds

Joining a network takes a while. The phone has to find the router, agree on the password, and then get an address from it. That often takes more than five seconds. While it's going on, the question "which network are you on?" has no answer. iOS returns nothing.

My check treated nothing as no.

![The same connection under the old rule and the new one, side by side]({img}/race.gif "An illustration using the app's two real time limits. The connection is identical. Only the patience is different.")

So a slow but perfectly good connection went like this. iOS accepts the settings. The app asks, hears nothing, and asks again. At five seconds it gives up and deletes the settings, and deleting the settings is also what disconnects the phone. Then it blames the name you typed.

Of the two versions, this one was worse. The first one lied to you, but it left your Wi-Fi alone.

## Three answers where there had been two

The fix went in late on August 3. Part of it is dull: wait ten seconds, and ask a little more often.

The part that mattered was letting the check say a third thing. Until then it had two answers, joined and not joined, and everything uncertain was poured into the second one. Now there is also "I can't tell". When the app can't tell, it leaves your settings where they are.

That sounds like a corner case. It isn't, because of a rule on the iPhone. To read the name of the network you're on, an app needs permission to use your location. Plenty of people have good reasons to say no to that. Without it, my second question can't be answered at all, ever.

The July version had a shortcut for those people. It skipped the check and announced "connected" every time, so the old lie was still in there. The August version uses the one thing it's allowed to see, which is whether the phone has any working Wi-Fi. If there's none after ten seconds, it failed. If there is some, it might be the new network or the old one. So the app says what it knows: the connection is set up, and it would need location access to confirm it.

![Six situations and what each of the three versions said]({img}/answers.png "I rewrote the three versions of the rule as a small script and ran them on six situations. Green is a true answer.")

Look at the third row, because it isn't solved. If you've given location access and your router takes more than ten seconds, today's app still gives up and still removes the network. I moved the line to a better place. I didn't get rid of it.

## The right name, spelled wrong

With the check repaired, some joins still failed for an honest reason. The name was wrong, though nobody reading it would say so.

Network names care about capital letters. `SK_WiFiGIGA1A2B` and `SK_WIFIGIGA1A2B` look like the same sign to you, and they're two unrelated networks to a phone. Capitals are also what a camera gets wrong most often, since a lot of letters have the same shape in both sizes.

iOS won't give an app the list of networks nearby, so I couldn't look up the right spelling. What I could do was guess. Korean routers come with a few standard names, so I wrote a small list of how the brands really spell them. If the first try fails, the app tries once more with the brand's spelling. Only once, because each attempt brings up the system's permission box again.

![Two names from signs and the spellings the app tries next]({img}/spelling.png "Real output from the August code and today's code, using made-up names.")

The list itself was wrong in one place. I had written the word "giga" as GIGA for everyone. KT, one of the big carriers, broadcasts it as GiGA, while its signs often print GIGA. Give the August version a KT sign and it found nothing to correct, so it spent its only second try on an all-lowercase name. That got sorted out on November 3.

The same update admits what the app doesn't know. When a join fails, iOS won't say whether the name or the password was at fault. So the app shows you both: other spellings to tap, and letters in the password that may have been misread, such as a zero for an O.

## Cleaning up what was already clean

The August 3 fix brought its own copy of the mistake, and I needed a week to see it.

Text copied from elsewhere can carry things you can't see, like a space with no width. It can also carry lookalikes, such as curly quotes in place of straight ones. A name like that looks right on screen and fails without a word. So I had the app tidy every name and password before using it.

Then I worked on sharing your own hotspot. An iPhone's hotspot is usually called something like Leeo’s iPhone, and the apostrophe in it is the curly one. My tidying turned it into a straight one.

![The hotspot name before and after tidying, with the bytes a phone compares]({img}/apostrophe.png "The small boxes are what a phone compares. One character is enough to make it a different network.")

The QR code made from that name looked fine and pointed to a network that doesn't exist.

Passwords had it too. The note I'd left in the code said that only invisible characters were removed from passwords, because every other character counts. The code underneath did the full tidying anyway. If your password had a curly quote in it and you typed it exactly right, the app changed it and then failed for a reason nobody could have worked out.

Since August 10, only invisible characters are removed from anything you typed for a QR code, and from any password. If you typed it, the app assumes you meant it.

## A network your phone can never join

The hotspot turned up something else. Back in July I had decided that nothing gets saved until it has connected. It seemed a decent way to keep rubbish out.

But your phone can't join its own hotspot, because it is the hotspot. So the one network you're most likely to be asked for was the one the app could never make a QR code for. The same went for the place you've booked for next week, or a shop across town. You know the name and the password. You just aren't there.

On August 9 I added a way to make the code without connecting. The next day, hotspots got their own treatment. When the name looks like a phone, the big button is the one that makes a QR, and the connect button steps back, since pressing it could only fail. The app is guessing from the name there, so there's a switch to correct it.

![MyFi today: reading a sign, showing a QR code, and the saved list]({img}/app.png "Today's app, with sample networks. The hotspot in the list carries its own label.")

## What I look for now

Every one of these was a safeguard. The check, the tidying and the rule about saving were all there to protect you from a bad name or a bad password. And each of them, when it wasn't sure, acted as if you were the one who had it wrong.

There's a note at the top of that file now. It says that iOS accepting the settings doesn't mean the phone is connected, and that if the app is too quick to call an unclear result a failure, it will cut off a connection that was fine. Nothing about the five-second version looked wrong when you read it, so the warning has to be written down.

[MyFi is free to download]({app}), and reading a sign, joining and making a QR code cost nothing for your first 20 networks. If you try it on a slow router, count to ten.
