---
title: A map that only knows where I've walked
description: I covered the whole world with blank paper and let only my footsteps show. Then I had to work out what a single dot should say.
date: 2026-12-31
app: Buktu Buktu
page: FootprintDiary
store: 6789952970
tag: buktubuktu
image: https://m1zz.github.io/FootprintDiary/img/en/og.jpg
---
Open a map on your phone and it's already finished. Every street is there, including the ones you've never set foot on. You can walk the same neighbourhood for years and the map won't look any different for it.

I make [Buktu Buktu]({app}), an iPhone app with a map that starts as a blank sheet of paper. The places you walk fill in, one dot at a time. Cars and trains aren't supposed to count.

![The same walks on the map, fading over two years and over three months]({img}/fade.gif "The same sample walks under two of my rules, both using the app's own colour maths. I chose the one on the left first.")

Taking the world off the map was the quick part. It was done in an evening. What took longer was the dot. When there's nothing else on the page, a dot has to tell you everything, and for about a week in August mine kept telling me the wrong thing.

## It used to be a diary

The first commit is from July 8, and the app was a location diary. It noticed when you'd stopped somewhere, put a footprint on an ordinary map, and asked what the place was called. You could write about the day and add photos.

On August 13 I changed what it recorded. Until then it kept the places where you stayed. From then on it kept the path you walked between them. Each day got a card, and the card didn't draw the route. It showed how much of that day's walk was on streets you'd never walked before.

Six days later the diary moved behind a button and the map became the app. My note from that day starts with the reason: the big map companies have already drawn the world, so there's no point in drawing one more on top. The only thing this map could offer was that it held the paths your own two feet had taken, and nothing else.

That decided how it should be measured, too. The app doesn't add up how far you've walked. It adds up how much you've drawn. Walk one street a hundred times and the total stays where it is. To make the map bigger, you have to go somewhere new.

## Covering the world

The first version that evening still had a real map underneath, with the colours turned down and the place names off. Less than three hours later I covered it with paper.

At the same time I stopped drawing walks as lines. A line looks the same whether you took that street once or a hundred times. So I cut the ground into squares of ten metres, counted how many separate walks had crossed each one, and drew a dot there. More walks made a darker, slightly bigger dot.

![The same walks drawn as lines and as dots]({img}/lines-dots.png "Fifty sample walks from the app's screenshot data, drawn both ways.")

Now you could see where a person's days pile up. The streets around home went dark and the one-off detours stayed pale, without a label anywhere.

You could still see the real map if you needed it, through a button. The next day I changed that button so it only worked while you held it down. A setting you can leave on becomes the normal state, I wrote, and then this is just another app that draws lines on a map. It was inconvenient on purpose.

## Blank looks like broken

A blank page has a problem that a full one doesn't. If something goes wrong, it looks exactly like nothing has happened yet.

I'd worried about this for newcomers. An empty sheet on first launch could pass for a crash, so on August 20 I made people put down one stamp, right where they were standing, before the map would open.

Then I found out it was true for walkers as well. You could go out every day, with the app recording properly, and come back to white paper.

GPS sometimes throws a point far off to the side, so before drawing, the app removed any point that sat too far from its neighbours. It compared each new point with the last one it had kept. That works until there's a real jump, like a subway ride. The first point after the ride looks wrong, so it's dropped. The next one gets compared with the same old spot, back where you got on, so it's dropped too. And so is every point after that.

![Points kept before and after the fix]({img}/lost-day.png "The old and new checks, run again for this article. A hundred points yesterday, a hundred today, and a 3 km gap between them.")

Out of a hundred points from today's walk, one survived. It takes at least two to draw anything.

On August 23 I fixed it by splitting the record wherever it breaks, so a jump is never mistaken for a stray point. The saved points had never been touched, only the drawing. Everyone's missing walks would simply appear the next time they opened the app.

I also printed rivers and hills faintly on the paper that day. You can't fill in a river by walking, and without one it's hard to tell which way up the page is. The old Korean map I had in mind, the Daedongyeojido, laid down its water and mountains first as well.

## When did I walk here?

The dots could now say "often". They couldn't say "when". Apart from today's walk, which was red, everything was the same black ink. A street you left behind three years ago and an alley from yesterday looked alike.

So later on August 23 I gave every day its own colour. Everything you walked on a Sunday might be green, and Monday might be purple. If you didn't come back, the colour slowly drained away until the dot was grey. Nothing was ever erased. I wanted a place you'd stopped visiting to stay on the map, faded, like an old photograph.

Then I had to decide how long fading takes. I chose two years and wrote down why. With one year, the streets you walked this time last year would already be gone grey. With five, nearly everything would still be bright, and the colour would stop meaning anything. Two years is also roughly how often a whole life moves, I figured, with a new home or a new job. The fade would divide the old life from the new one.

It was a tidy argument. It lasted three days.

## The faintest dot was today

The first thing to go wrong was today.

You come back from an alley you've never walked before, you open the map to see it, and it's hard to find. I worked out the numbers. A dot's strength came partly from how often you'd been there. A street you'd walked ten times, but not for half a year, was drawn at 91% strength. The alley from this morning got 65%. The newest thing on the map was the palest, and older dots could be painted over it.

On August 24 I put recent walks on top, at full strength, and made them bigger. That was too much. The dots ran into each other and the new streets turned into thick bands. A few minutes past midnight I put the size back.

![One new alley crossing one old street under four versions of the rules]({img}/buried.png "Drawn with the app's own numbers for size, strength and colour. In the first picture the old dots happen to land on top, which the app didn't prevent yet.")

By then today was visible. It just didn't look like today, because it was one more colour among many.

That was the real fault, and it had been there since I handed out the colours. Nobody remembers that yesterday was purple. The map was pretty and it wasn't telling you anything. There were only twelve colours to draw from, so on some days today and yesterday came out almost the same.

## Ask the dot one question

On August 26 I threw the colours out. A dot now answers one question first: was it today? If so, it's red, the same red every day. If not, it's indigo.

![The same walks under the rules of August 19, 23 and 26]({img}/colours.png "Same walks, same last day. Today's route runs from the middle to the right and then down.")

I cut the fade as well, from two years to three months. The reason is almost word for word the one I'd used against five years. With two years, nearly everything on the map still had its colour, so the fading said nothing. A street you haven't walked for a whole season has already dropped out of your life, and letting it go grey is what makes the streets you do use stand out.

I'd been picturing someone looking back over years. The person holding the phone has just come in from a walk.

Grey still isn't gone. The oldest dot keeps 45% of its strength however long you stay away. If it went lower, it would look as if you'd never lived there.

## Where the paper is now

The rules from August 26 are the ones the app still uses. Red for today, indigo for before, grey after ninety days, and the darkest streets are the ones you walk most. A calendar added that same week draws each day's walk as a small shape, and the days you didn't walk stay empty.

![The map and the calendar in the app]({img}/app.png "App Store screenshots from the autumn, filled with sample walks. Some buttons have moved since.")

I gave ground on one thing. The button that shows the real map isn't hold-to-see anymore. Since October you tap it once to look and once more to go back. The paper is still what you get when you open the app.

I'm also testing a different question. There's a switch in the settings for a new design where green means a street you walked for the first time today, and blue means you've been there before. That's closer to what I was counting back on August 13. It's off unless you turn it on, and I haven't decided.

The map and the diary in [Buktu Buktu are free]({app}). The first walk will look like very little, a short red thread on a big sheet of paper. By tomorrow it'll be indigo.
