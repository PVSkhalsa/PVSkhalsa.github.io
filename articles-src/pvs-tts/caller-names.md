---
title: "Caller names: hear a contact's name when the phone rings"
slug: "caller-names"
summary: "Enable the optional caller-name setup, which needs Contacts access and Android's Caller ID role."
order: 22
updated: "10 December 2026"
app_version: "26.12.18"
---

# Caller names: hear a contact's name when the phone rings

The call announcement can say the caller's name instead of a generic message. This is optional, needs two Android permissions, and is explained in full before anything is asked for.

## Where it is

Open the Announcement tab, Call announcement, then **Caller-name setup**. The page opens with Back and the title Caller names.

You can also reach it from the Call announcement page directly; both open the same page.

## What the page tells you

- The feature is optional and off until you enable it.
- It speaks a saved contact's name for incoming mobile calls when Android supplies a number.
- The Call announcement switch must also be on, with an engine selected.

Then the current state:

- **Caller names: On**, or **Off or setup incomplete**.
- **Contacts access: allowed**, or **not allowed**.
- **PVS TTS Caller ID role: selected**, or **not selected**.

## The disclosure, before anything is asked

Pressing **Set up caller names** opens a dialog titled **Before enabling caller names**. It explains three things.

**What Contacts access is for.** PVS TTS needs Contacts permission only to match the incoming number to a saved name on this phone and speak it. It does not upload or save contact names or numbers, does not read call history, and does not add them to diagnostics. The name is used briefly for this call and then discarded. The caller's number is also spoken, kept only in memory for that ring, and never saved.

**What the Caller ID role means.** Android will ask you to choose PVS TTS as the Caller ID and spam app. This replaces your current Caller ID or spam app and its spam identification or blocking features while PVS TTS holds that role. PVS TTS will not block, reject or silence calls. Your phone dialer is not replaced.

**What the buttons do.** Continue asks Android for Contacts access and the Caller ID choice, and you can deny either. Cancel asks for neither and leaves your setup unchanged.

## The two steps

1. Press **Continue to Android setup**.
2. Allow Contacts access when Android asks.
3. Choose PVS TTS in the Caller ID and spam app list when Android asks.

When both are in place, the page reports that caller names are enabled and reminds you to turn on the Call announcer to use them.

## When it cannot work

- **Below Android 10**: the page says caller names require Android 10 or later, and that generic announcements still work.
- **Contacts denied**: caller names stay off, and the page says so.
- **The role refused**: caller names stay off, and the page says the Caller ID choice was not granted.
- **A phone that does not offer the role**: the page says the phone does not offer it.

In every one of those cases, the call announcement itself keeps working with the generic incoming-call message.

## Turning it off

**Turn caller names off** stops the feature. The page is honest about the rest: the Contacts permission and the Caller ID role are not automatically revoked. You can change them in Android settings.

**Open default-app settings** takes you to the Android page where the Caller ID role can be given to another app.

## Privacy in short

- Contacts are read on the phone, to match a number to a name. Nothing is uploaded.
- The name is discarded after the call announcement.
- Diagnostics and support reports do not include names or numbers.
- Calls are never blocked or silenced.

## A note on the generic message

If you only want to know that a call is arriving, you do not need this setup at all. Leave caller names off and keep the call announcement on. You will hear the generic incoming-call message, and no permission is needed beyond phone state access.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
