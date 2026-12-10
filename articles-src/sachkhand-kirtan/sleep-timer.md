---
title: "The sleep timer and global auto-sleep"
slug: "sleep-timer"
summary: "Stop playback after 15, 30, 45 or 60 minutes, for one session or for every channel you start."
order: 16
updated: "10 December 2026"
app_version: "26.12.3"
---

# The sleep timer and global auto-sleep

The sleep timer stops playback after a set number of minutes, so the audio does not play all night. There are two versions: one for the session you are listening to, and one that applies to every channel you start.

## The sleep timer for the current session

Open the player and choose More, then Sleep timer. A dialog titled Sleep timer offers:

- Off
- 15 minutes
- 30 minutes
- 45 minutes
- 60 minutes

Choose one and the app confirms with Sleep timer: 30 minutes, or Sleep timer off.

While the timer runs, the player status line adds a line such as Sleep timer: 18 minutes remaining. The line is not announced on its own, so it will not interrupt a screen reader; you hear the remaining time when you move to the status line.

When the time is up, playback pauses, the recording stops if one is running, and the status line says Sleep timer finished.

## Global auto-sleep

Global auto-sleep applies the same timer automatically every time a new channel starts. Open Menu, then Settings, then Global sleep timer under Player settings. The dialog is titled Global auto-sleep and offers the same choices.

Choose 30 minutes and every channel you start from then on begins a 30 minute timer. That is useful if you listen at night and often fall asleep with the app open, because you set it once instead of setting it each time.

The choice is remembered until you set it back to Off.

## How the two work together

- A timer you set from the player applies to that session.
- The global auto-sleep timer is applied again whenever the channel changes.
- Changing channel clears a timer that was running, then applies the global setting, if one is set. In practice, a global setting always wins at a channel change.

## Where the timer lives

The timer belongs to the playback service, not to the screen. It keeps running when you leave the player, when you switch to another app, and when the screen is off. That is the point of it: you can put the phone down and let it stop.

If playback stops for another reason, the timer is cleared with it.

## When to use which

- Use the session timer when you want to finish a particular programme and then stop.
- Use global auto-sleep when you listen at bedtime and want the same limit every night without thinking about it.
- Use Off when you are listening during the day and want the stream to keep running until you stop it.

## A note for screen reader users

The sleep timer never speaks by itself. You will not hear a warning before it stops. If you need one, set the timer a little shorter than you need and check the status line before you settle down.

## Get the app

Sachkhand Kirtan is free on Google Play: [https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan](https://play.google.com/store/apps/details?id=com.pvskhalsa.app.sachkhandkirtan)

Sachkhand Kirtan is made by the PVS Khalsa team in Punjab, India.
