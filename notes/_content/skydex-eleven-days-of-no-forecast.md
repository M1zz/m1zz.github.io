---
title: The crash that needed a forecast to happen
description: My app's weather forecast failed on every launch for eleven days, and the code shrugged each time. Faking one forecast turned up two bugs in an evening.
date: 2027-03-14
app: SkyDex
page: SkyDex
store: 6802295390
tag: skydex
image: https://m1zz.github.io/SkyDex/img/en/og.jpg
---
"Nothing to say and nothing to show. The board is already drawing something reasonable."

That's a comment I wrote in August, inside the bit of code that runs when the weather forecast doesn't arrive. It's a perfectly calm sentence. It's also why, for eleven days, my app failed to get a forecast on every launch and I didn't know.

I make [SkyDex]({app}), an app for collecting the colours of the sky. In its first weeks it also asked Apple's weather service about today, so it could say one useful sentence above the shutter: rain is on the way, when it will clear, which hour will be clearest. I wrote about the end of that feature in an earlier piece. This is the part I left out, about what a failure you can't see does to everything built on top of it.

## A polite way to fail

The forecast was a nice-to-have. If it didn't come, the board still worked, because the colours on it never depended on the weather. So I wrote the failure path to be polite. There were two requests, one for the forecast and one for Apple's credit line. If either failed, the app caught the error, said nothing and moved on.

From the outside, a phone that couldn't reach the weather service looked exactly like a phone that was offline. And offline is normal. Nobody files a bug about it.

The first sign that something was wrong came from App Review, and it wasn't about the failure at all.

## Fixing the part they could see

The app was rejected for not showing Apple's weather credit clearly. They were right. The credit was one line of plain text at the bottom of a sheet you only reached by tapping an empty bead. It wasn't even Apple's mark, which the weather service hands you as an image. I was only using the link to the legal page.

On the evening of August 21 I rebuilt it. The credit is now fetched first, as Apple's own mark, and if it doesn't come, the forecast isn't requested at all. That rule lives in one place, so no screen can ever show Apple's data without Apple's name next to it. The mark appears only where a forecast does: next to the sentence over the shutter, and in the empty-bead sheet.

Then I wanted to see where the mark actually landed, and I couldn't. There was no forecast to put it next to. When I went looking, the developer dashboard showed that the app had made zero successful weather requests. Ever.

## Borrowing a sky that didn't exist

So I faked one. In debug builds only, if the real request came back empty, the app slotted in a placeholder: 40% cloud, all day. A real forecast would always win over it. Next to the mark, red text said which half was invented. The commit's first line is a warning to myself in bold: this has to be reverted before the app goes to the store. Even unreachable from a store build, I didn't want code lying around that could one day put Apple's name on weather Apple never forecast.

In the same commit I added a log line to the two places where failures had been swallowed. The commit note says it plainly: without those lines, zero requests was a late discovery instead of something I'd have known all along.

![The evening of August 21, by commit time]({img}/evening.png "Two of the fixes were about the credit. Two were bugs the fake forecast walked into. One line was the actual reason.")

With a forecast on screen, even a fake one, the app started taking paths it had never taken before. That evening two of them broke.

## Eleven at night

The sentence over the shutter looked at the hours left in the day. The code for "the hours left" counted from the next hour up to 23, using Swift's closed range, the one with three dots.

At 11 pm, the next hour is 24. A range from 24 up to 23 runs backwards. In Swift that isn't an empty list, it's a crash. There was a filter on the end of that line to drop anything past 23, and it couldn't help, because the crash happens before the list exists for the filter to look at.

![The hours left, worked out by the old line and the new one]({img}/hours.png "I ran both versions for real. The old one is fine until the last hour of the day.")

The fix is two characters: count up to, but not including, 24. From 24 to just below 24 is a perfectly good empty range, and the next line already knew what to do with that. Fewer than two hours left means there's nothing worth saying.

This crash would have hit anyone, at 11 pm, on any day the forecast worked. It had never happened only because the forecast had never once worked. If Apple had started answering on some ordinary evening, that would have been the first thing to break.

## Asking twice

The second bug was in the log I'd just turned on. Every launch asked for the forecast twice within the same second, for two different places.

When the board opened, it asked straight away, using whatever location it had. On a first launch that's a stand-in, which happens to be Seoul. A moment later the phone worked out where it really was, the location changed, and that triggered a second request. Each request comes out of a limited allowance, and the first one was for the wrong city unless you happened to be in Seoul.

![One launch before the fix and after it]({img}/requests.png "Now the app waits. Either the location arrives or the person says no, and either one is a final answer.")

The fix was to let the location say it was still waiting. While a real answer could still come and there was no saved place to use instead, the board didn't ask. Both endings counted. A location arriving is an answer, and a refusal is just as final, at which point the stand-in stops being temporary.

The same evening I also made the mark bigger. It was drawn at 14 points, but Apple's mark has padding inside the image, so the letters came out at about 8 or 9 points, and at 65% opacity. It went to 18 points, it now grows when you make your phone's text larger, and the opacity went up to 80%. A fixed size, I'd realised, shrinks only for the people who need it big, because everything around it grows and the credit stays put.

## The actual reason

At 10:49 that night the phone's own log finally said why nothing had ever arrived. The request for a security token from Apple's weather service was failing. The credit request worked fine, so the network and the framework were both alive. Only the token was refused.

I checked what I could check. The permission for the weather service was in the signed app and in the provisioning profile, and that profile had been issued seven minutes before the failure. Everything local was in order. What was left lived in my developer account, and code can't fix that. My notes list the suspects in order and what to try for each.

![What every launch did, step by step]({img}/chain.gif "The rule was right. It also meant that a reviewer could never see the thing they were asking about.")

This is where the two halves of the evening met. The rule I'd written at 8:23, no forecast without the credit, also went the other way: no forecast, no credit. A reviewer's phone would hit the same token failure, show no forecast, and so show no mark. However well I placed and sized it, nobody would ever see it.

## Taking it out

Then the app was rejected again, under the same rule. This time the message wasn't "the credit is missing". It was "your app seems to use the weather service and we can't confirm it, send a recording or tell us you don't".

I couldn't send a recording of something that had never appeared. On August 23 I took the forecast out: five files, the permission, and the wiring that existed only to serve it. I checked that the built app no longer linked the weather framework at all. The empty-bead sheet, which used to describe today's forecast, now says plainly that its colour is what a clear sky looks like at that hour.

The fake forecast was never reverted. It went out with everything else in the same deletion, which is the only reason I'm comfortable that it's gone. The complete version, with the credit done properly, sits on a branch, in case the account side is ever sorted out.

## Now

There's no weather in SkyDex today. The board is made of forty-eight fixed sky colours and never needed it.

The part of that week I'd keep is the note in the fake-forecast commit. Letting the app carry on after a failure was fine. Carrying on without a word anywhere is what turned zero successful requests into a surprise on day eleven.

[SkyDex is on the App Store]({app}), with the board free. If you want to know whether tomorrow's sunset is worth waiting for, you'll have to look up.
