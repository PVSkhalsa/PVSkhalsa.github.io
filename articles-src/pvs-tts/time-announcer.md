---
title: "Time announcer: hear the clock every hour, half hour or minute you choose"
slug: "time-announcer"
summary: "Spoken clock times on a fixed schedule, following the clock rather than the time since you turned it on."
order: 24
updated: "10 December 2026"
app_version: "26.12.18"
---

# Time announcer: hear the clock every hour, half hour or minute you choose

The time announcer speaks the clock at a fixed interval, so you never have to reach for the phone to know how late it is.

## Where it is

Open the Announcement tab, then **Time announcer**. The page opens with Back and the title Time announcer.

## Turning it on

The switch is labelled **Time announcer**. It is off by default. Turning it on asks whether PVS TTS may run in the background; choose Allow, or Deny and the announcer turns off. After Allow, Android shows a quiet notification while it runs.

## Choosing the interval

**Announce every** offers:

- 5 minutes
- 10 minutes
- 30 minutes
- 1 hour
- Custom

Choosing Custom opens a field labelled **Custom minutes, 1 to 1440** and a **Save custom minutes** button. Enter a whole number in that range; anything else is refused with a message. 1440 minutes is one day.

The heading above the choice shows the current setting, for example "Announce every: 30 minutes".

## It follows the clock, not your switch

This is the part people find surprising, and the page explains it with examples.

- **Every hour** speaks at 4:00, 5:00 and 6:00, even if you turned it on at 3:45.
- **Every 30 minutes** speaks on the hour and on the half hour.
- **A custom number counts from midnight.** 45 minutes speaks at 12:00 AM, 12:45, 1:30 and so on, and starts again at midnight.

So a 45 minute interval does not mean "45 minutes after I turned it on". It means the clock times that fall on a 45 minute grid from midnight.

## Exact timing

Below the choices, the page tells you whether the phone allows exact alarms:

- **On the exact minute**: Android will run the announcement at the minute you expect. Android can still delay an alarm on a very low battery, or if your phone maker stops background apps.
- **Delayed by a few minutes**: exact alarms are not allowed yet, so Android may delay the announcement.

In the second case, a button labelled **Allow alarms and reminders** opens the Android page where you can grant exact alarm permission for PVS TTS. This appears on Android 12 and later, where the permission exists.

## The voice it uses

The time announcer has its own voice settings at the bottom of the page, saved with the Save button. If no voice is saved, turning it on uses your configured voice for the language, or the phone's default engine.

Pressing Save speaks a short confirmation in the chosen language, so you hear the voice you just saved.

## A worked example

You want the time every half hour during the working day, on the exact minute.

1. Turn on Time announcer and choose Allow.
2. Set Announce every to 30 minutes.
3. If the page says timing may be delayed, press Allow alarms and reminders and grant it.
4. Leave the page. The announcements now run at 9:00, 9:30, 10:00 and so on, whether or not the app is open.

## What it does not do

- It does not speak the date.
- It does not change the interval based on the time of day.
- It does not run when the announcer is off, and it stops when you turn the switch off.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
