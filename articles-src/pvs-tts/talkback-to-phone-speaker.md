---
title: "Route TalkBack to Phone Speaker: keep your music on Bluetooth"
slug: "talkback-to-phone-speaker"
summary: "Play a screen reader's speech on the phone speaker while a Bluetooth speaker keeps playing music, with a tone test to check it."
order: 25
updated: "10 December 2026"
app_version: "26.12.18"
---

# Route TalkBack to Phone Speaker: keep your music on Bluetooth

If you use a Bluetooth speaker for music, your screen reader's speech goes to that speaker too. That is a problem in two directions: you may not want your messages read aloud to the room, and you may lose the speech under the music. This setting sends the speech to the phone speaker instead.

## Where it is

Open Settings, then **Route TalkBack to Phone Speaker**. The page opens with Back and the title Route TalkBack to Phone Speaker.

## What the switch does

When it is **Off**, audio routing is standard: all sounds follow the system default, which means Bluetooth or headphones when they are connected.

When it is **On**, and a Bluetooth speaker is connected, speech from apps that play live, such as a screen reader, is played on the phone speaker by PVS TTS, while your music stays on the Bluetooth speaker.

The app is honest about what this is: a workaround, not an official Android feature.

## The checks the app makes

PVS TTS checks that the phone speaker really plays. If it does not, or if an app is saving speech to a file, the audio goes back to the app as normal, and the **Last result** line on the page says why.

While speaking, Android runs a short background service for this. The "PVS TTS working" notification is shown only if you have allowed notifications; this option does not ask for that permission and works without it.

## The tone test

Below the switch is a **Phone speaker tone test** button. It plays two short tones on the phone speaker:

1. The first the way PVS TTS plays today.
2. The second with Android's accessibility sound type.

Then it lists what Android reported, as **Tone test result**.

The page asks you to tell the developer which tones you heard: none, only the first, only the second, or both. That answer tells the developer what your phone is doing, because routing behaviour differs between manufacturers.

Use it with a Bluetooth speaker connected, since that is the case the feature is for.

## When it helps

- You listen to music or a podcast on a Bluetooth speaker and still need private speech.
- Your phone is in your pocket and the speaker is in another room.
- Speech disappears into music and you need it separated.

## When it does not

- No Bluetooth device is connected: the switch has nothing to do.
- An app saves speech to an audio file instead of playing it live: the audio goes back to the app as normal.
- Your phone's speaker is being used by a call.

## A practical test

1. Connect your Bluetooth speaker and start some music.
2. Open Settings, Route TalkBack to Phone Speaker, and turn the switch on.
3. Press Phone speaker tone test.
4. Read a screen with your screen reader and listen for where the speech comes from.
5. If speech is still on the speaker, note the tone test result and report it through Contact us.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
