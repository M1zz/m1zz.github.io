---
title: Borrowing the shape of a river from a screenshot
description: My blank map needed rivers and hills printed on it, and Apple's maps won't hand over their shapes. So the app takes a picture of the map and traces it by colour.
date: 2027-03-02
app: Buktu Buktu
page: FootprintDiary
store: 6789952970
tag: buktubuktu
image: https://m1zz.github.io/FootprintDiary/img/en/og.jpg
---
On Apple's map of Seoul, the Han River is one colour. In the pale style with the labels turned down, it's red 189, green 232, blue 249, from one bank to the other. The blue number plates for expressways are a different blue, 183, 210, 255. Side by side they look like cousins. For two months my app couldn't tell them apart, and then for two days it could, but only by throwing away lakes.

I make [Buktu Buktu]({app}), an iPhone app whose map starts as a blank sheet of paper. Where you walk, dots appear. Nothing else is drawn, which is the point, and also the problem. On an empty sheet you can't tell where anything is.

So on August 23 I decided two things would be printed on the paper before you take a step: water and hills. You can't walk on a river, and walking over a hill doesn't draw its outline. If the app waited for footsteps to show those, they'd never show. The old Korean map I keep borrowing from, the Daedongyeojido, put down its rivers and ridges first too.

![A map picture turning into a printed river in four steps]({img}/print.gif "The four steps, run again for this article with the app's rules. The picture was taken on a Mac with the app's settings.")

## Asking for a shape and getting a picture

The map on an iPhone comes from Apple's MapKit. It will draw a river for you. It won't tell you where the river is. There's no call that returns the outline of the Han.

What it will do is take a picture of any area you name. So the app asks for one, and then reads the picture the way you'd read a paint-by-numbers sheet. Water is that one sky blue. Forest is harder, because Apple's forest green (233, 240, 225) is very close to its city grey (249, 249, 244). What separates them is small and reliable. In the city colour, red and green are the same number. In forest, green is a notch or two ahead. My note from that night says that in a neighbourhood with no water, the share of pixels it got wrong was zero.

The picture always comes from the light version of the map, because in the dark version everything is navy and water can't be picked out. It doesn't matter, since the picture never reaches the screen. The app keeps the shape and paints it in its own pale ink, one for light mode and one for dark.

## A river with holes in it

A shape traced by colour has holes wherever something else was drawn on top. Bridges cross the river in white. Road names and numbers sit in the middle of it.

![A stretch of river before and after mending]({img}/bridge.png "Part of the picture above, enlarged. Map: Apple Maps.")

For thin gaps, the app swells the shape by a few pixels and then shrinks it by the same amount. A gap narrower than that closes during the swelling and doesn't reopen. The banks go back to where they were.

For the bits left over, like a label floating mid-river, I used area. Any patch of not-water that's completely surrounded by water, and smaller than 0.3% of the picture, gets filled. An island as big as Yeouido is far above that line and stays.

Remember that I reached for area there. It worked, and I used it again later where it didn't.

## The mountain that wasn't there

Hills went wrong first. A big mountain, the national park kind, came out with no forest in it at all.

My first idea was that it had to do with how far back you stand. The comment at the top of the file still says so: big mountains only turn green once you've pulled back about four kilometres.

The measurement said something else. What decides it is how many metres each pixel covers. My note from August 23 has the numbers: at 7 metres per pixel, 0% of the mountain came out green, and from 14 metres per pixel, 96%.

![Bukhansan photographed at three levels of detail]({img}/hills.png "The same test, repeated on a Mac in December with the app's colour rule. Map: Apple Maps.")

Look closely at a big mountain and Apple takes the green away. The area is the same in all three pictures. Only the detail changes.

So water and hills are photographed separately. Water is taken at whatever zoom you're looking at. Hills are taken on purpose at 22 metres per pixel, over at least five kilometres. A mountain is a big soft shape, and a coarse picture of it loses nothing. The edge came out in steps, so the app blurs it by a few pixels. That suited the paper better anyway.

## Cancelling a picture

That went in at 12:52 at night. At 2:10 there was a second commit, because zooming out and straight back in crashed the app.

When the zoom changes, the app needs a new picture, and the old request is wasted. I'd done the tidy thing and cancelled it. But cancelling a map picture halfway through pulled the drawing surface out from under the graphics system while it was still in use, and the whole app went down with it. Zooming out and in quickly is exactly how you get a new request while the old one is still drawing.

The fix is less tidy. Every request is allowed to finish. Each one carries a number, and when a late one arrives with an old number, its result is dropped.

## Ducks on the expressway

In October I added a second look for the map, a picture-book style. Inside the hill shapes it plants little peaks and trees. On the water it draws waves, and now and then a sailboat or a duck.

Less than three hours after it went in, there was a crash fix. The app asks for its map picture at one pixel per point. On a real iPhone it came back at three, so there were nine times as many pixels to read, and the working memory for one picture ran to hundreds of megabytes. Slide the map around and several of those ran at once. When the phone couldn't supply the memory, the app stopped dead. The fix, from just after midnight on October 16, reads the picture at the size that was asked for and handles one picture at a time.

The new style had also arrived with a rule about number plates. Since August, the colour test for water had accepted any blue between 185 and 235 degrees on the colour wheel. An expressway plate is a blue hexagon, and it passed. In the ink style that meant a pale blot on the paper. In a style that puts a shoreline and waves on water, it would be a tiny pond on top of a road.

I reached for area again. Any patch of water sitting alone on land, smaller than 0.06% of the picture, was deleted. I wrote a comment next to that number: puddles the size of a fingernail will go too, but at that size you can't read them on a map anyway.

Two days later the list of changes has this line: lakes that had gone missing are drawn again, told apart by colour.

![The same view under the August, October 15 and October 17 rules]({img}/lake.png "Eastern Seoul, 20 km across, run through all three versions of the rule for this article. Orange is signs and blue-tinted road lines. Pink is real water the area rule deleted.")

When I ran the three versions on one wide view of eastern Seoul, the August rule printed 14 road signs as water. The area rule removed every one of them, along with 37 pieces of real water. One of them is Seokchon Lake, which has a theme park on it. A sign and a small lake are the same size on a map. The lake is small because it's far away, and the sign is the size it is because someone has to read it.

They aren't the same colour, though. I'd had that information from the start and hadn't looked.

![Blue pixels in the picture counted by hue]({img}/hue.png "Hues measured from the same picture. Water sits at 197 degrees and the signs at 217.")

Water is at about 197 degrees. The plates are at about 217. The August range ran to 235 and swallowed both. It now stops at 210. The area rule is still there, but it's down to 12 pixels, which is only enough to catch the fringe a sign leaves behind.

## Keeping what was traced

The last change in that week was about time. Taking a picture and reading a few hundred thousand pixels meant the paper sat empty for a while every time you opened the app, and then the rivers arrived late. But people mostly open the map on the neighbourhood they always walk in, and rivers don't move.

So on October 16 the traced shapes started being saved on the phone. A day later the map was cut into fixed squares, so the same square is always the same file. A saved shape is used for a month and then traced again, in case a shoreline has been rebuilt. If the phone needs the space back it can delete them all, and the app starts over.

![The map in the app, with a faint river at the bottom and hills behind the walks]({img}/app.png "An App Store screenshot with sample walks. The pale blue at the bottom and the green haze are the printed parts.")

In the default ink style the result is easy to miss, and it's meant to be. The water is a pale wash and the hills are fainter still. A hill is somewhere you can still go and fill in, so it shouldn't look finished.

The map and the diary in [Buktu Buktu are free]({app}), printed rivers included. The picture-book style is part of the paid Plus plan. The picture of Apple's map that all of this is traced from has still never been shown on anyone's screen.
