---
title: Count feet, not fingers
description: I wanted a number that says how often you've really been somewhere. The honest way to count it turned out to be the way nobody would use.
date: 2027-04-15
app: Buktu Buktu
page: FootprintDiary
store: 6789952970
tag: buktubuktu
image: https://m1zz.github.io/FootprintDiary/img/en/og.jpg
---
"You're 340 m from here." That line sat under a greyed-out button in my app from August 24. The button was for saying you'd been back to a place, and you could only press it while you were standing there. If you were on your sofa, scrolling through your favourite cafés, the app would tell you how far away each of them was and decline to count anything.

I make [Buktu Buktu]({app}), an iPhone app with a blank map that fills in where you walk. You can also press a stamp onto the map to mark a place: a bakery, a bench, a cat that's always on the same wall. This is about one small number next to each stamp, the number of times you've been there, and about who gets to say so.

I've answered that three ways since August. You say it. The app works it out and asks you. The app just says it. The third one is a trial that isn't the default, and I'll come to it at the end.

![Three rules for who records a visit]({img}/rules.png "The three answers, with the dates they were written.")

## Why the number needed guarding

A stamp marks the first time you found a place. But the places that end up mattering are the ones you keep going back to, and on August 24 I added a way to record that. Each stamp got a list of return visits with their dates. I kept the dates and not just a count, because "I went last week too" is more useful later than "twelve times", and a date is the only way to notice a place you've stopped going to.

Then I had to decide when a visit could be added. My note from that night is blunt about it. If you can add one from home by flicking through the list, the number stops counting footsteps and starts counting fingers.

So the button only worked within 100 metres of the stamp, and once a day. A hundred metres, because a phone's position jumps around by tens of metres between buildings, and anything tighter would lock the button while you were standing inside the shop. Once a day, because someone sitting in their regular café could otherwise press it five times, and the number would mean presses.

A locked button with no explanation looks broken, so the reason was always written under it. That's where the 340 metres came from. The other one was "You've already logged today."

## The day you actually went

Eight days later I wrote down what was wrong with it. The note starts by saying the rule is right. Then it says that on the day you really went somewhere, you didn't open the app, so nothing was left.

You go to the bakery to buy bread. You don't go there to open a map app and press a button. The rule asked for a small ceremony at exactly the moment people are busy with the thing they came for, so an honest count mostly stayed where it was.

The fix couldn't be to let people add visits from the sofa. That was the fingers problem again. But the app had something I hadn't used. It already knew where you'd been.

## Where there are no dots

Buktu Buktu records your position only while you're walking. So when you stop somewhere, it shows up in the record as a gap. There's a dot at the door when you go in, a dot at the door when you come out, and forty minutes between them.

On September 1 the app started reading those gaps. It takes one point, and follows the record for as long as it stays within 80 metres of it. If that lasts 12 minutes or more, it's a place you stopped at.

![A made-up morning and which stops each threshold would list]({img}/stops.png "A morning I made up, run through the app's rule and through two thresholds it could have had.")

Both numbers are a trade. Eighty metres is tighter than the 100 used for stamps, because here the job is to separate one place from the next. Any wider, and two shops on the same alley become one stop. Twelve minutes is there because of what's on either side of it. Count shorter stops and every red light and shop window gets a line, the day runs to twenty lines, and you can't see where you went. Ask for half an hour and the post office and the corner shop drop out, and the day is just home and work.

I should say that these came from reasoning and not from a month of walking. My note that same afternoon says 80 metres and 12 minutes still had to be measured again on a phone with real steps in it.

## The office above the café

Now the app could see that you'd spent forty minutes within reach of a stamp. The next step looks obvious, which is to add the visit for you.

I didn't, and the reason is one sentence in the note: you might have been sitting in the office above the café. A phone can tell which building you were in, roughly. It can't tell which floor, or which door. And a number that has piled up wrong is worse than no number.

So the app points and the person answers. There's a screen that lists where you stopped today, in order, with the walking in between. Where a stop is near one of your stamps, it asks whether you went. If you say yes, the visit is saved at the time you were there, not the time you answered. If you say no, it remembers that it asked and leaves you alone until tomorrow. It stores the asking, not the answer, because the place you didn't go into yesterday may be the place you go into today.

The feet do the counting now, and the finger only confirms.

## Stamps for places I hadn't been

Three days later the same question came back from a different direction.

You can stamp a place by pressing and holding anywhere on the map. Two different things were getting mixed up in those stamps: places you'd been, and places you'd never set foot in but wanted to go. Both left the same red stamp. On a map whose whole claim is "drawn with my own feet", that made a mess. You couldn't tell how far you'd actually got.

So on September 4 a stamp became one of two kinds, and the app decides which at the moment you press. If the spot is on ground you've walked, it's a place you've been. If it isn't, it's a place to go, drawn as a dashed outline with nothing inside.

![A walk lighting up squares of ground, and two stamps judged by them]({img}/ground.gif "The app's grid, with its real square size for Seoul, on a walk I made up.")

"Ground you've walked" is a grid of 60-metre squares. Every point you've walked, and every place you've stopped, lights its own square and the eight around it. I measured what that covers in Seoul: between 61 and 119 metres north to south, and 48 to 94 east to west. That's generous, and it's meant to be. If the app is going to be wrong, I wrote, it should be wrong by calling a street you only brushed past "been there". The other mistake is the strange one, where an alley you've walked down is marked as somewhere you've never been.

Two smaller decisions came with it. The dashed stamps are the same size as the solid ones, because a place you're planning to go shouldn't be pushed aside by the places you've already been. And the app decides once. It doesn't check again later, because then walking past a spot would quietly erase the fact that you'd marked it as a plan.

Turning a plan into a visit used the September 1 pattern. When you come within 100 metres, a card appears on the map and asks. If you say yes, that moment becomes the first visit and the stamp fills in.

![The map with solid and dashed stamps, and the stamp list]({img}/app.png "App Store screenshots with sample data.")

## Taking the question away again

That's how the app works today. On December 7 I built a new design that you can switch on in the settings, and in it I've gone back on one part of this.

In the new design, the map doesn't ask. When you reach a place to go, it turns into a place you've been, without a card. If the app got it wrong, the stamp's page has a button that removes the last visit.

That's the thing I wouldn't do in September, when the worry was the office above the café. My note for the change is one line long, and it only says what happens: the map doesn't ask, and a wrong visit is taken back with that button. It means the app now says something about you without checking, which the September version never did.

It's off unless you turn it on, and the list of today's stops still asks. I haven't settled it. The first rule was honest and asked too much. The second asks a question every time. The third doesn't ask, and will sometimes be wrong.

The map, the diary and your first thirty stamps in [Buktu Buktu are free]({app}). The button that needs you within 100 metres is still on every stamp's page, and it still tells you how far away you are.
