---
title: Fifteen phones and no internet
description: Ten iPhones playing my party game kept 31 radio links alive between them. To fit fifteen in the room, I had to stop everyone talking to everyone.
date: 2027-01-22
app: Moonlit Arcade
page: MoonlitOrder
store: 6790137862
tag: moonlit-arcade
image: https://m1zz.github.io/MoonlitOrder/img/en/og.jpg
---
Put ten iPhones in a room and join them up for one game. The fewest links you can do it with is nine, one from each guest to whoever is hosting. The first version of my party game used 31.

Nobody could see that. There's a list of names on the screen with a green dot beside each one, and behind it all those phones were holding on to each other for no reason that had anything to do with the game.

The app is [Moonlit Arcade]({app}). It has four party games for people who are in the same place: two about finding out who's lying, one about finding the person who never got the secret word, and one where somebody draws and the rest guess. Everybody uses their own iPhone. The phones find each other over Wi-Fi or Bluetooth, so it works with no internet at all. The games I'd planned stopped at ten players. Five days after the first commit I raised that to fifteen, and the number was the smallest part of the work.

## One phone knows everything

In a game like this, the phones have to agree. If yours thinks the vote passed and mine thinks it failed, the evening's over.

So only one of them is allowed to think. The person who opens the room is the host, and the host's phone runs the rules. Yours sends up what you did, such as a vote or a guess. The host's phone decides what it means, and sends back the whole state of the game.

It sends the whole thing every time, not just what changed. That sounds wasteful, and it's the reason the app copes with bad connections. If a message goes missing, the next one carries everything the lost one did. If your phone drops out for a minute, it doesn't have to work out what it missed.

Drawn on paper, this is a star. Host in the middle, guests around the edge, one line each. I described it as a star in my own notes on July 12.

## The star that was really a web

Apple provides the part that lets iPhones talk to each other directly, and it works in groups. A group holds eight phones, counting yours. For a ninth and tenth player, my host simply opened a second group.

My tidy star left out what happens inside one. The phones in a group don't only connect to the host. Each one keeps a link to every other phone in it. My messages travelled in a star, but the radios underneath were keeping up a web.

A web grows much faster than a guest list. Eight phones in a group means 28 links. Add the second group of three and you're at 31 for ten people. Keep going to fifteen the same way and it's 56.

![Links between phones: ten on the first version, fifteen on the first version, fifteen on the new one]({img}/links.png "Each line is a link the phones keep alive. I moved the grouping rules of both versions into a small script and counted. The host is gold.")

The notes from the first version say that things may get shaky past eight players. By July 17 the comment at the top of the networking file was blunter. With six or more phones in a single group, it says, the load on the radio makes everything unstable very quickly. Six isn't a crowd. Moonlit Order, the biggest of the four games, won't even start with fewer than five.

## Let the guests hold the door

The new rule is that the host takes five guests and then stops answering.

When you join after that, you're let in by one of the guests. Their phone has been quietly announcing the same room, and it passes your messages up to the host and the host's messages down to you. A guest's phone can do this for two others. If those fill up, the people who came in last can let in two more each.

In the list of rooms you still see one room with one name. You don't know whose phone you came in through, and neither do they.

![Links needed for three to fifteen players under both rules]({img}/growth.png "Counted from the same script. Up to six players the two rules are identical.")

Fifteen phones joined this way need at most 28 links. That's fewer than ten needed before. No group is ever bigger than six.

It made one thing more delicate. In a hidden-role game, the host has to tell each person a secret, and now that secret may pass through somebody else's phone. So private messages travel in an envelope with a player's name on it. A phone in the middle that gets one looks at the name. If it isn't for its owner, the envelope goes down the right branch, and nothing appears on the screen. Your friend helped to deliver the news that you're the assassin, and has no idea.

## What fifteen does to a game

A player limit looks like a network number, but the games have opinions about it too.

In Moonlit Order, a few players are secretly Shadows. The others pick small teams to send on missions, and a Shadow on the team can play a fail card and sink it. With ten people there are four Shadows. Leave it at four with fifteen people in the room and they disappear into the crowd, so from thirteen players up there are five, which keeps them at about a third of the table.

Teams had to grow as well, up to seven people. But pick seven people out of fifteen at random and 98 times in 100 there's a Shadow among them. If one fail card were enough, the last mission would be lost before anyone sat down. From eleven players on, the last two rounds only fail if two people play the card.

![Shadows and team sizes for five to fifteen players]({img}/rules.png "The table the app uses now. The first version stopped at ten.")

None of that is clever. It's just that "up to fifteen" on a store page is a promise about the rules as much as the radio.

## When the person in the middle leaves

With a star, a guest who leaves takes one person out of the game. With a tree, they might be carrying two more.

This needed more rules than joining did. When a phone in the middle goes, everybody behind it is marked as disconnected and their seats are kept. Each phone has an ID that it saved the first time the app ran, and the seat belongs to that ID. The stranded phones then look for anyone announcing the same room. It doesn't matter who. The host is the first choice, and any guest with space will do. The next message brings the whole game with it, so they carry on with the same role and the same score.

![A phone in the middle leaves and the two behind it find other ways in]({img}/leave.gif "A drawing of the app's rules, not a recording. The five in the upper row are also linked to each other, which I've left out.")

There's a trap in there. When a guest's phone loses someone, it reports that to the host. But the lost player may be quick, and may already be back by another route when the report lands. Believe it and you'd throw out somebody who's sitting there playing. So the host checks who the report came from. If the player no longer comes in through that phone, the news is old and gets ignored.

If everything fails for a minute, the app stops trying and takes you to the first screen. It remembers the room, and there's a card there to walk back in.

## Hanging up too fast

So the app knew what to do when a connection was lost. What it did badly was the plainest thing, which is closing one on purpose.

In November I had five crash reports from version 1.0.2. They came from two phones in the same game, a few minutes apart. All five were about connections being closed. Some happened as the app was clearing up after a message that said "this person has disconnected". Others happened deep in the system's own networking code.

The cause was an order of events. When you left a room, my code told the connection to hang up and threw it away in the same breath. But hanging up isn't instant. The system keeps sending word for a moment afterwards, along the lines of "that person is gone now", addressed to the thing I'd just thrown away. Whether the app survived came down to timing.

![The same late message, before and after the fix]({img}/hangup.png "The distances are for illustration. The two seconds are real.")

And because of the tree, closing connections wasn't a rare event at the end of the night. A phone does it every time it looks for a new way in, both for its own link and for the phones behind it.

Since November 27, there is one piece of code that ends a connection, and everything goes through it. It first stops listening. Then it hangs up. Then it keeps hold of the dead connection for two seconds, doing nothing with it, so that any late message has somewhere to land. After that it lets go.

When I went back to the reports on December 6, there hadn't been one from any later version. That's encouraging, though not proof, since a few versions went out before the fix and they were quiet too.

## The same brain at a distance

On December 7 the room got a second door. If the host is signed in to Game Center, a six-digit code appears in the waiting room, and someone who couldn't come can type it in from wherever they are. That route does need the internet. It doesn't need the tree, because Apple's servers sit in between.

The rules of the games didn't change by a line. There's still one phone that decides and sends out everything it knows, and it doesn't care whether the answer comes from the sofa or another city.

![Moonlit Arcade: a secret role, a vote and the drawing game]({img}/app.png "Today's app, in the practice mode where bots fill the other seats.")

Joining any game in [Moonlit Arcade]({app}) is free, and so is hosting Liar Game and Moonlit Studio. The two hidden-role games need one person with Pro, the host. If you have to leave early, the two people behind you may blink out for a moment. They know how to get back in.
