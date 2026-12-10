---
title: "Keep PVS TTS running: auto-start and battery settings"
slug: "keep-pvs-tts-running"
summary: "Where to find your phone maker's auto-start page and Android's battery optimisation, and why they matter for speech."
order: 27
updated: "10 December 2026"
app_version: "26.12.18"
---

# Keep PVS TTS running: auto-start and battery settings

PVS TTS does not keep itself running in the background. It speaks while your screen reader uses it, then stops. Spoken announcements you turn on run in the background only while they are on.

Some phones are stricter than Android itself, and they stop apps that are working normally. When speech stops, or another engine answers instead, these settings are the usual cause.

## Where it is

Open Settings, then **Keep PVS TTS running**. The page has two buttons and a status line.

## Auto-start settings

**Auto-start settings** opens your phone maker's auto-start page when one is known. Otherwise it opens this app's page in Android settings.

The page says the names differ by brand, and that is true: Xiaomi calls it Autostart, Oppo and Realme call it Startup manager, Vivo and iQOO have a background start manager, Huawei and Honor have an app launch page, Samsung has battery and device care. The app knows several of these pages and opens the right one when it can.

The app is not asking for a permission here. It is taking you to a screen where you decide.

## Battery optimisation

**Open battery optimization settings** opens Android's list of apps that are exempt from battery optimisation.

Below the button, the page tells you the current state:

- **Battery optimization is already off for PVS TTS**, which is what you want.
- **Battery optimization is on for PVS TTS**, with the instruction: in the list that opens, choose All apps, find PVS TTS, and set Don't optimize.

If the button cannot open the page on your phone, the app says "Could not open battery settings" and you can reach the same page through Android's own settings app.

## Why this matters for speech

Android may stop a background app to save battery. A screen reader that is speaking through PVS TTS needs the engine to stay available. On most phones the default is fine; on some, a mid-sentence stop is the first sign that the engine was killed.

Exempting PVS TTS from battery optimisation is the usual fix. It costs a little battery and buys reliable speech.

## What the app does not do

- It does not add a foreground service just to stay alive while idle. Speech runs only while it is being used.
- It does not change these settings itself. Both pages are Android's, and you make the change.
- It does not keep the app in memory for its own sake.

## A practical check

1. Open Settings, Keep PVS TTS running.
2. If the page says battery optimisation is on, press Open battery optimization settings and set PVS TTS to Don't optimize.
3. Press Auto-start settings and allow PVS TTS to start on its own, if your phone offers that switch.
4. Use the phone normally for a day, then check whether speech still stops.

## When announcements stop after a while

The call, battery and time announcers depend on the same background freedom. If they work for an hour and then stop, the phone is stopping the service. The two settings on this page are the fix, and the announcement pages themselves explain the notification that shows while the service runs.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
