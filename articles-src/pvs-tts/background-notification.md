---
title: "Background notification: the PVS TTS working notice"
slug: "background-notification"
summary: "Show a small notice only while PVS TTS is speaking, which helps Android keep speech alive."
order: 26
updated: "10 December 2026"
app_version: "26.12.18"
---

# Background notification: the PVS TTS working notice

Android is cautious about apps that keep working in the background. A visible notification is the price of staying alive, and on some phones it is what stops speech from being killed mid-sentence.

## Where it is

Open Settings, then **Background notification**.

## What the switch does

When it is **On**, a notification titled "PVS TTS working" with the text "Speaking text with your chosen voices" shows only while PVS TTS is actually speaking. It disappears when speaking stops, after a short delay.

The notification is ongoing while it shows, which means Android will not let a swipe dismiss it while speech is running. It has a small speaker icon and opens the app when pressed.

The point is not decoration. A foreground notification is how Android allows an app to keep working while the screen is off or another app is in front, which is exactly the situation during speech.

## When it is off

Speech still works. The notification simply does not appear, and Android is a little more likely to stop the work when memory is tight or the screen has been off for a while.

If you have ever had speech cut out in the middle of a long page, turning this on is a reasonable first step.

## Notifications permission

On Android 13 and later, showing any notification needs the notification permission. When you turn the switch on and the permission has not been granted, the app asks for it.

If you refuse, the switch goes back to off. That is deliberate: a switch that promises a notification which can never appear would be misleading.

Refusing the notification permission does not stop speech. It only means this notice cannot show.

## Related: the announcements' own notice

The call, battery and time announcers keep a service running in the background so they can speak while the app is closed. While that runs, Android shows a notification of its own, separate from this one. It appears in your notification list if notifications are allowed for PVS TTS, and otherwise only in Android's list of apps running in the background.

## A note on the name

The notification says "PVS TTS working", not the app's full name. That is intentional: it is short enough to be read at a glance and does not repeat the app name as a sentence.

## When to leave it off

- You dislike any notification and speech has been reliable on your phone.
- Your phone shows a permanent notification for the app anyway, from the announcements.
- You have limited notification space for other apps.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
