---
title: A pixel can be any colour. A bead can't.
description: My pixel art app could draw, animate and layer. Then I asked its squares to become beads you can buy, and most of what it knew about colour stopped being useful.
date: 2027-01-25
app: Hantam
page: PixelMe
store: 6449769987
tag: hantam
image: https://m1zz.github.io/PixelMe/img/en/og.jpg
---
Take a photo of a dog and cut it into 29 by 29 squares. Give each square the average colour of whatever was underneath it. You get a small, blocky, perfectly good picture of a dog. I did this with a beagle, and its 841 squares came out in 829 different colours.

Now go to a craft shop and ask for those.

I make [Hantam]({app}), which turns a photo into a pattern for fuse beads or cross-stitch. Fuse beads are the little plastic tubes you set out on a pegboard and melt together with an iron. The app used to be called Pixel MeMe, and it was a pixel art editor. This is about what happened to it when its squares had to turn into things.

![A beagle photo becoming 829 colours, then 26, then 12, then a chart of symbols]({img}/beads.gif "The app's own steps, run on its demo photo. I rewrote the rules in a small script, so a bead or two may differ from what you'd see in the app.")

## The app that could do everything

Pixel MeMe started in June 2023 with a single button that said Pixelize. It did what it says.

By this spring it had a proper editor: seven drawing tools, layers, undo, symmetry, a colour wheel. You could build an animation frame by frame, with the previous frame showing faintly underneath. It could open and save the files that professional pixel artists use. It had 110 little pictures to trace.

With that much inside, the doors kept moving. Between midnight and two in the morning on March 3 I changed the same part of the home screen five times. Seven tiles became five. Two of them opened the new editor, then the old one, then the new one again, all within fifteen minutes. Later that day I deleted almost ten thousand lines, a good part of them whole screens that weren't built into the app anymore.

All that work was about how to get into the editor. Nowhere in those commits did I write down who was going in, or what they'd have in their hands when they came out.

## Same squares, different question

On October 18 the app got a new name and a new first screen. Hantam is Korean for a single stitch.

A bead pattern looks a lot like pixel art. It's a grid, and every square has one colour. I already had code that turned photos into grids. From a distance, I had most of the work done.

Up close, the part that mattered had to be written again, because the question had changed. Pixel art asks which colour looks right here. A pattern asks which colour looks right here, has a number on the packet, and how many of them you'll need.

So I put the shop into the app. It has the colour charts of three bead makers and one thread maker: 103 colours from Perler, 92 from Hama, 199 from Artkal, and 456 of DMC embroidery thread. You choose the material first. From then on, every square must be something on that list.

For each square the app looks for the nearest colour on the chart. "Nearest" needs some care. A screen describes a colour as amounts of red, green and blue, and two colours that are close in those numbers can look quite different to a person. So the distance is measured on a scale built around how we see, where a change in lightness counts for more than a small shift in an already strong colour.

That's where the beagle goes from 829 colours to 26.

![The colours of the picture as pixels, as beads, and with a limit of twelve]({img}/colours.png "All 841 squares, sorted from dark to light. Each block is one colour.")

## One bead of grey

Twenty-six colours sounds like a pattern you could make. Look at the counts, though. Twelve of the twenty-six are used fewer than ten times. Three of them are used once. There's one bead of Grey, one of Rose and one of Twilight Plum.

On a screen a colour used once costs nothing. At a table it's a whole packet, opened for one bead.

So the app has a limit, twelve colours for beads unless you change it. While there are too many, it takes the colour with the fewest squares, removes it, and gives each of those squares to the nearest colour that's still in. Then it counts again and does the next one.

It goes one at a time because every removal changes the counts. A colour with six beads may pick up four more from a neighbour that just left, and then it's worth keeping.

It's a blunt rule, and you can see where it's blunt on the beagle's tongue. The pink is only a handful of beads, so it's among the first to go. At twelve colours the dog has a grey tongue. Let it have sixteen and the pink is back.

![The same part of the pattern with twelve colours and with sixteen]({img}/tongue.png "The rule counts squares. It doesn't know which of them is the tongue.")

No count of squares can tell you that eight beads are the ones that matter. That's why the limit is a slider with the preview next to it. You can also tap any square and change it, or swap one colour for another in the whole pattern. The app does the arithmetic, and you're the one who knows it's a tongue.

## Things paper needs

The rest of the new work was about the moment you put the phone down.

A pixel editor never has to care how big the picture is. A pegboard has 29 pegs a side, so the quick sizes are one board, two, three or four across, and thick lines mark where one board stops and the next begins. A bead is five millimetres, so the app can tell you that your dog will be 14.5 centimetres wide. For cross-stitch it works out the size from the fabric you have.

A printed chart can't lean on colour. Two browns look the same under a lamp, and a black and white printer makes everything the same. So each colour gets a symbol. I left out the ones that get mistaken for each other, such as the letter O and the number 0, or I and 1. The colours you use most get the plainest shapes, because you'll be reading those hundreds of times.

![Symbols on the phone, the printable chart, and a cross-stitch version]({img}/make.png "The app's own screens with the demo photo, from October.")

And there's a shopping list. It has the maker's number, the name and the count for every colour, plus ten percent spare if you're using beads.

## What I threw out, and what I didn't

It would make a neat ending to say I deleted the pixel editor. I didn't. The four tools are still there, further down the home screen, under their own heading.

What went was everything around them that no longer led anywhere. The day after the new name, I took out 1,868 lines: an old purchase screen, a feature with no way in, a rule about three free tries a day that nothing was checking. The pixel tools still work for the people who came for them. They just aren't the first thing you're asked about.

![The home screen before and after the change]({img}/homes.png "Both screens as they were in October. Four doors on the left. On the right, one question, with the four doors moved below.")

On the left you need to know what you want before you can press anything. On the right there's a photo to choose.

## The sign over the door

The app had changed and so had its name. Its page in the App Store hadn't caught up, and it took me until November 25 to go through it line by line. In eighteen languages the line under the name still said it turned photos into pixel art. Even in English it said "Turn Photos into DIY Patterns", which could be a pattern for a dress.

The first picture had a different problem. It showed the finished bead board, 29 by 29, in a phone. If you'd seen the photo it came from, it was obviously a beagle. If you hadn't, it was a lot of brown dots.

![The first App Store picture before and after]({img}/store.png "The only real difference is the photo.")

So I put the photo next to it, with an arrow. The note I left with that change says it plainly: without the original photo, you can't tell it's a dog.

It's the same lesson as the beads, from the other side. A square on its own doesn't say what it's for. You have to see what it came from, or what it's going to be.

## If you'd like to make one

Patterns up to one board, or 40 stitches, are free in [Hantam]({app}), and so are the colour numbers, the counts and the shopping list. Bigger ones and the printable chart are in the paid plans. Pick a photo where the face fills the frame, and check the tongue before you buy anything.
