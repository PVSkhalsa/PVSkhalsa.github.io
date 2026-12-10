---
title: "Privacy and permissions: what the app can and cannot do"
slug: "privacy-and-permissions"
summary: "The permissions the app asks for, what each is used for, and what stays on the phone."
order: 25
updated: "10 December 2026"
app_version: "26.12.3"
---

# Privacy and permissions: what the app can and cannot do

This article lists what the app asks Android for, what it does with it, and what it never touches. It describes the app itself, as built in version 26.12.3.

## The permissions the app declares

- Internet: to reach the streams, the channel list, the calendar data and the Hukamnama service.
- Network state: to know whether a connection exists, so a failure can be reported plainly.
- Wake lock: to keep the network alive while audio plays in the background.
- Foreground service, for media playback: to keep playing with a notification.
- Notifications: to show the playback controls and the Calendar reminders on Android 13 and later.
- Receive boot completed: to restore the Calendar's daily reminder after the phone restarts.
- Access local network: used by the casting feature to find the TV on your Wi-Fi.

The ads and billing libraries add their own entries when the app is built, among them billing, the advertising identifier, and Wi-Fi state. Those belong to Google Play Billing and to the ad library, not to the app's own code.

## What the app never asks for

- No microphone. Recording is made from the app's own audio.
- No storage or files permission. Saving a recording uses Android's own save screen, where you pick the place.
- No location permission. The Location action only sends a channel's place name to your Maps app.
- No contacts, no phone state, no camera, no accessibility service.

## What is stored on the phone

- Your favorites and their order.
- Your recent searches.
- Your settings: accent colour, dark mode, animations, hints, sleep timer, equalizer values, Calendar language and theme.
- The downloaded channel list.
- The calendar data.
- The last Hukamnama text you read.
- Any recordings you have made.

None of this is uploaded to the team. There is no account and no sign-in.

## What leaves the phone

- Requests for the streams you play, to the providers of those streams.
- A request for the channel list, to the team's playlist address.
- A request for the calendar data, to the team's published calendar.
- A request for the Hukamnama text, to hs.sgpc.net, through a hidden browser inside the app.
- Requests from the ad library and from Google Play Billing, when an ad loads or when you open the subscription page.
- Your own actions: an email you send with Contact Us, a link you share, a page you open.

Nothing else. The app does not send your listening history anywhere, and it keeps no listening history of its own.

## The hidden browser and the Hukamnama

The Hukamnama text is read from hs.sgpc.net, which answers plain requests with a browser check. The app therefore loads that site's archive page in a hidden browser inside the app and asks it for the day's Hukamnama. That hidden browser only loads that site, only for that purpose, and is destroyed after each fetch. It does not browse anywhere else and it does not run in the background.

## Recording

Recording saves the audio the app is playing. It uses no microphone and it cannot capture other apps. The consent dialog says so, and the app says the same on the Recordings tab.

## The TV connection

Casting talks directly to the Sachkhand Kirtan app on your TV over your own Wi-Fi. The first pairing uses a code shown on the TV and a security check compared on both screens. The connection is encrypted, and the TV can be told to forget the phone.

## The Play listing's own declaration

Google Play's Data safety section on the app's listing is the developer's own declaration about collection and sharing. It is worth reading there, in the listing, next to the version you have installed.

## Reading the privacy policy

The full privacy policy is at https://pvskhalsa.in/sachkhand-kirtan-privacy-policy/, and the terms are at https://pvskhalsa.in/terms-and-conditions/. Both open from the app's menu.

## Get the app

Sachkhand Kirtan is free on Google Play: [https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan](https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan)

Sachkhand Kirtan is made by the PVS Khalsa team in Punjab, India.
