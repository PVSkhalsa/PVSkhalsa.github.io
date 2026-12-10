---
title: "Audio channel: media volume or accessibility volume"
slug: "audio-channel"
summary: "Choose which Android audio channel PVS TTS plays its own speech on, when a phone treats the two differently."
order: 16
updated: "10 December 2026"
app_version: "26.12.18"
---

# Audio channel: media volume or accessibility volume

Android has more than one volume. Media volume covers music and video. Accessibility volume covers screen reader speech on many phones. PVS TTS plays some audio itself, and this setting chooses which of those two channels it uses.

## Where it is

Open Settings, then **Text reading**, then find the **Audio channel** heading.

## The choices

- **Media volume, as now**: the default. Speech PVS TTS plays follows the media volume.
- **Accessibility volume**: the same speech follows Android's accessibility volume instead.

## What "speech PVS TTS plays itself" means

PVS TTS is an engine: most of the time it hands text to another engine and lets that engine produce the audio. But in some cases the app produces audio itself, for example when it plays a prepared sample, an announcement, or speech it has synthesised in advance.

The setting applies to that audio. Whether it makes any difference depends on your Android version and on the voice engine you use. Some phones treat the two channels the same; some keep accessibility volume separate so that a screen reader is never silenced by turning music down.

## When the accessibility channel helps

- Your media volume is often muted or low, and your screen reader still needs to be heard.
- You use headphones with a separate accessibility level.
- Your phone lowers media volume during calls or notifications and you lose speech.

## When it hurts

If speech becomes quiet after choosing the accessibility channel, your phone's accessibility volume is lower than its media volume. Either raise it in Android's sound settings, or set the audio channel back to Media volume.

The app's own text says this: if speech becomes quiet, set it back to Media volume.

## A practical test

1. Set the audio channel to Accessibility volume.
2. Play something that uses PVS TTS's own playback, for example the Test button on a language panel, or a time announcement.
3. Adjust the phone's accessibility volume with the volume keys while it speaks.
4. If you cannot get a comfortable level, return to Media volume.

## What it does not change

- It does not change the volume of speech produced by another engine for ordinary reading. That audio belongs to that engine and follows its own routing.
- It does not change your saved Volume percentage in the voice panels. That percentage is applied to the audio PVS TTS plays, on whichever channel you choose.
- It does not affect Bluetooth routing. For that, see the article on routing TalkBack to the phone speaker.

## A note on names

Android calls these channels "streams". You may see "media stream" and "accessibility stream" in other apps. They mean the same thing as media volume and accessibility volume here.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
