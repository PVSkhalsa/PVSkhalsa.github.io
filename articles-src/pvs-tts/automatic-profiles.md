---
title: "Automatic profiles: use the open app's voice while your screen reader speaks"
slug: "automatic-profiles"
summary: "Turn on Automatic profiles so the app you have open supplies the voice, using Android's Usage access."
order: 20
updated: "10 December 2026"
app_version: "26.12.18"
---

# Automatic profiles: use the open app's voice while your screen reader speaks

A profile normally applies when an app speaks through PVS TTS itself. But with a screen reader, the screen reader is the app that speaks. Automatic profiles closes that gap: it works out which app is open, and applies that app's profile while the screen reader reads it.

## Where it is

Open More options, then **Profiles**. The switch is near the top, under the heading **Automatic profiles**, with the words On or Off beside it.

## What it does

When it is on, PVS TTS applies the profile of the app you have open, even while your screen reader is speaking.

- If the open app has a profile, that profile's languages, engine, voice, speed, pitch and volume are used.
- If the open app has no profile, your main setup is used.
- If the open app cannot be told for sure, your main setup is used.

When the switch is off, no usage information is read at all. Apps that speak through PVS TTS themselves still use their own profiles.

## The permission it needs

Android's Usage access lets an app see which apps you use and when. It does not show the contents of those apps, their messages, or what is on the screen.

The explanation on the page says this, and it also says the information stays on your phone and is used only to pick the open app's profile.

The first time you turn the switch on, Android's Usage access page opens so you can grant it yourself. Nothing is queried until the switch is on and the permission is granted.

The **Usage access settings** button on the same page opens that Android page again at any time, so you can review or remove the permission whenever you like.

## Turning it off

Turn the switch off and usage queries stop immediately. Your profiles are not deleted; they simply stop applying to the open app.

Removing the permission in Android settings has the same effect, even if the switch stays on.

## When it helps

- You read messages in one app and books in another, and want each to sound different.
- You want a slower voice in a language-learning app and a faster one in a chat app.
- You share a phone and want one app's reading to be easier to follow.

## When to leave it off

- You only use one app for reading, so a profile gives you nothing extra.
- You prefer to keep permissions to a minimum. Usage access is optional and the app works without it.
- You find speech switching voices as you move between apps distracting.

## What it does not do

- It does not read the contents of other apps.
- It does not record a history of what you use. Each check is used at the moment it happens, to pick a profile.
- It does not override the profile of an app that speaks through PVS TTS itself.

## A note on privacy

The app's privacy policy describes Usage access in the same terms: optional, used only when Automatic profiles is on, to check which app is open, and granted or revoked by you in Android settings.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
