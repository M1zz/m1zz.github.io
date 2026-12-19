---
title: Digital nomads were my reason, not my users'
description: In April I pointed my keyboard app at digital nomads. Korean bank accounts became phone numbers, Seoul addresses became plain text, and it took me until September to stop asking people who they were.
date: 2027-02-27
app: ClipKeyboard
page: ClipKeyboard
store: 1543660502
tag: clipkeyboard
image: https://m1zz.github.io/ClipKeyboard/img/en/og.jpg
---
For about two weeks this spring, the code in my app decided that a Korean bank account number was a phone number. Before that it had known better. What changed wasn't the number. It was who I'd decided the app was for.

I make [ClipKeyboard]({app}), a keyboard for things you type over and over. You save your address, your account number or a reply you send ten times a week, and each one becomes a key you can press in any app. When you save something, the app has a guess at what it is, so it can put an icon on it and file it with things like it.

This is the story of that guess, and of the question I kept asking people on top of it.

## Pointing it abroad

ClipKeyboard started out in Korean, and its sorting knew Korean things. It could spot a resident registration number, a business number, a Korean car plate and a Korean street address.

On February 1 I swapped the Korea-only categories for 22 that made sense anywhere: tax ID, insurance number, tracking number, booking code and so on. The commit also removed some Korea-specific detection.

On April 22 I went much further. The commit title calls it a geographic rebalancing of the classifier, from "Korea-specific" to "global first". Detection for Korean car plates and Korean addresses came out of the running order. New detectors went in at the very top: IBAN, with the full checksum, SWIFT bank codes, EU VAT numbers, crypto wallets and PayPal links. Phone numbers in the international format with a plus sign went in first, with Korean numbers as the fallback. The same morning, thirty English templates for freelancers went in: invoices with an IBAN, rate quotes, a reply that works out the time zone for you.

On April 25 I wrote down who all this was for. The commit says the app was switching completely to one target, "non-native digital nomads", across the readme, the website, the tutorial and the starting data. Four days later the app's base language changed from Korean to English.

## The account that turned into a phone

Here's what the reshuffle did to a handful of ordinary things. I copied the detection rules from three versions of the code into a small script and ran the same ten inputs through each.

![Ten inputs sorted by the classifier before April 22, on April 22, and on May 7]({img}/classify.png "The rules are copied from the code at each date and run on the same inputs. The numbers are examples, not anyone's.")

The middle column is the code as I committed it on April 22. The new rules were good at the things I'd aimed them at. A German IBAN, a bank code and a London postcode were all recognised, where before they were plain text. Phone numbers with a country code, which the old rules had read as bank accounts, became phones.

They were worse at home. To be friendly to phone numbers from anywhere, the new phone check accepted any run of 10 to 15 digits, and I'd placed it just ahead of the bank account check. A Korean account number like 1234-56-789012 is twelve digits. So it never reached the bank account check. It was a phone, with a confidence of 0.55, just above the line where the app would rather say nothing.

The fix came on May 7. The commit says it plainly: phone detection had been catching every 10 to 15 digit number, so 12 and 13 digit account numbers never reached the account detector. I split the phone check in two. A strong check runs first and only accepts what is clearly a phone: a plus sign and a country code, or a Korean mobile or landline pattern. Then accounts get their turn. Only after that does a weak check pick up long numbers that are left.

The car plate and the Seoul address in the bottom rows didn't come back. They were the price of the April change, and the detector still doesn't try to guess them.

## Putting the country back

I didn't wait until May 7 to start walking this back. On April 30, eight days after taking the Korean detection out, I added starting categories that depended on where your phone said you were.

![Starting categories for Korea, Indonesia, the US, Brazil and everywhere else]({img}/seeds.png "From the April 30 commit. Fourteen regions had their own list. These are four of them, plus the fallback.")

A phone set to Korea got resident registration number, business registration number, customs code and car plate back as categories, a week after the detector stopped looking for car plates and three months after the first two had been dropped for being Korea-specific. Indonesia got its tax and ID numbers. Only a phone the app had no list for got IBAN and VAT, under a comment that called that fallback "global nomad".

On May 11 the usage examples in the app were rewritten per language. The Korean ones turned into splitting a bill, sending money with Korean payment apps, an away message and a delivery address. The English ones stayed with the freelancers.

Then on May 30 all of it went. The commit removed the country lists and the persona lists together. New installs started with an empty list of categories, and you made your own.

## Asking who you are

Between those two dates there was one more thing I tried, and it lasted longer than the rest.

On May 6 the first-run flow gained a second step. After setting up the keyboard, you were asked what kind of user you were. There were four answers: digital nomad or freelancer, office worker, student, and general. The commit calls the nomad the first target and the default choice, and that's how it appeared, already picked.

![When the app asked who you are, in three versions]({img}/ask.gif "The May version asked straight after keyboard setup. The August version waited. The September version doesn't ask.")

On August 27 I moved the question and changed the answer that was picked for you. The commit gives two reasons, and I'll quote them closely, because they're the turn in this story.

The first was about timing. On the first screen nobody knows the answer. You haven't used the app yet, so you can't know what picking "digital nomad" or "student" will do to your screen. Above all, you don't yet know what the app is. So the question now waited until the tutorial was finished and you'd saved two snippets or made a category. It came as a sheet you could swipe away, never during the tutorial, and only once, whatever you did with it.

The second was about the default, which went from nomad to general. The commit says the nomad was the maker's situation, the fact that this app started from international money transfers and visas, and not the situation of the people using it. Most people opening it for the first time came to put in a phone number and an address. Show them IBANs and passport numbers and they'll think the app isn't for them.

The next day a test failed. It had been written to hold the old decision in place, and it still expected the nomad. I renamed it and wrote next to it why the default has to be the broad one.

## Not asking

The question lasted three more weeks. On September 18 I deleted it.

The app now works out what kind of user you are from what you've already saved, and only changes what it shows first. An IBAN or a SWIFT code points one way, a tax number another, an address or a tracking number a third. Words in your titles count, blanks in your templates count, and so do the names of categories you've made. Samples the app put there don't count, and it doesn't read the contents of secure snippets. One kind has to reach four points and be at least one and a half times ahead of the next before the app is sure. Until then you're general.

A new install always starts as general. If the app gets it wrong later, the settings page that shows its guess also lists the evidence it used, and lets you set it yourself.

The design note for this is firm about one more thing. Whatever the app decides, it changes the order things are shown in. It doesn't change what you can do or what anything costs.

## What was left of the nomad

The IBAN detector is still at the top of the list, checksum and all. If you paste one, the app knows what it is. It just doesn't assume you have one.

![Who the app was pointed at, from February to September]({img}/who.png "Each line is a commit. The blue ones point at a target. The green ones come back to whoever is holding the phone.")

Looking at that list now, the blue lines are all decisions I made about people before they arrived. The green ones are the app learning to look at what's actually in front of it. The account number in the first paragraph was a green-line problem that I solved with a blue-line change.

If you want to see what [ClipKeyboard]({app}) makes of your own numbers, save one and look at the icon it gets. It should be the boring, correct one.
