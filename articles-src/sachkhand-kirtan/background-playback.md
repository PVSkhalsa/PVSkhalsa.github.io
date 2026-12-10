---
title: "Playback in the background and the media controls"
slug: "background-playback"
summary: "Keep listening with the screen off, and control playback from the notification, the lock screen and Bluetooth."
order: 18
updated: "10 December 2026"
app_version: "26.12.3"
---

# Playback in the background and the media controls

Sachkhand Kirtan keeps playing when you leave the app, lock the phone, or use something else. This article explains what keeps it running and how to control it without opening the app.

## What happens when you leave the app

Audio keeps playing. The app runs a playback service with a notification, which is Android's standard way for a media app to keep playing in the background.

Locking the screen does not stop the audio. Neither does switching to another app, or turning the screen off.

## The playback notification

While audio plays, a notification shows what is playing and offers the standard media controls: play or pause, and previous or next. Tapping the notification opens the app.

Android shows the same controls on the lock screen, and on many phones in the quick settings shade. With a Bluetooth headset or a car stereo, the play and pause buttons control the app too.

If you chose Not now when the app asked about notifications, the app still plays in the background, but Android may not show the media notification. On Android 13 and later, the notification permission is what allows it. You can grant it later in Android settings.

## The app holds a network wake lock

A live stream needs the network to stay awake. The app asks Android for a wake lock that keeps the network alive during playback, so the stream does not die when the phone tries to sleep.

That wake lock is why the audio survives the screen going off, and it is released when playback stops.

## What stops playback

- Stop playback in the player's More options.
- Leaving the player with Back, which stops the phone's audio.
- The sleep timer reaching zero.
- Android stopping the app, for example if the phone is very low on memory, or if a battery setting force stops the app.
- Losing the network for long enough that the stream fails.

Closing the app from the recent apps list does not stop the audio while it is playing. If nothing is playing and no recording is running, Android is allowed to stop the service.

## Battery and background limits

Some phones stop background apps aggressively. If playback stops whenever the screen is off, the phone's battery optimisation is the usual cause. Look for the app in the phone's battery settings and allow it to run in the background.

## Recording and the background

A recording continues while the app is in the background, as long as the audio keeps playing. It stops when playback stops, when the stream buffers, or when you change channel.

## Casting and the background

When the audio is playing on a TV, the phone's own playback is stopped and the TV does the work. Closing the app does not stop the TV; only Stop playing on TV or the TV itself does.

## Get the app

Sachkhand Kirtan is free on Google Play: [https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan](https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan)

Sachkhand Kirtan is made by the PVS Khalsa team in Punjab, India.
