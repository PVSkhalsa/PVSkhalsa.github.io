---
title: "Privacy and permissions: what PVS TTS can and cannot do"
slug: "privacy-and-permissions"
summary: "Every Android permission the app declares, what each one is for, and what stays on your phone."
order: 33
updated: "10 December 2026"
app_version: "26.12.18"
---

# Privacy and permissions: what PVS TTS can and cannot do

A text-to-speech engine sees everything your screen reader reads. That makes its privacy behaviour worth reading properly, not skimming.

This article describes what the app is built to do. The formal statement is the privacy policy at https://pvskhalsa.in/pvs-tts-privacy-policy/, which is the document that counts.

## The first fact: no internet permission

PVS TTS does not declare Android's internet permission. Without it, the app itself cannot open a network connection, so it cannot upload anything, and no analytics or advertising library could work inside it.

There are no accounts, no ads and no tracking code.

Two things sit outside that sentence, and both are worth understanding:

- **The engines you choose are separate apps.** If you pick an online voice, that engine may send text to its own servers. PVS TTS cannot see or control that. Read the privacy policy of each engine you use.
- **Google Play does its own work.** Update checks and the in-app review card are handled by the Play Store app, not by PVS TTS.

## What stays on your phone

Your settings: the speaking mode, the language and voice for each language, the list of engines found, the announcement settings, your profiles, and your dictionary.

A short note about how the last request was routed, holding counts and times rather than the spoken text.

Your written text is never stored as a history. When another app asks PVS TTS to speak, the text is processed on the phone and handed to the engine you chose.

Android's own backup is switched off for this app, so it does not ask Android to copy your data to a cloud account. Removing the app deletes its data, and Android's Clear storage setting does the same.

## The permissions the app declares

The app declares these permissions in its manifest:

**POST_NOTIFICATIONS**: shows the "PVS TTS working" notice and the announcements' notice. You can refuse it, and speech still works.

**FOREGROUND_SERVICE and FOREGROUND_SERVICE_SPECIAL_USE**: let speech and the announcements keep running while the app is closed, with a visible notification.

**READ_PHONE_STATE**: used only if you turn on the call announcement, to know that a call is arriving. Without it the call announcement stays off.

**READ_CONTACTS**: used only if you set up caller names, to match an incoming number to a saved name on the phone. The name is used for that announcement and then discarded. Nothing is uploaded or saved.

**SCHEDULE_EXACT_ALARM**: used only by the time announcer, so announcements land on the exact minute. On Android 12 and later you grant it yourself, and the app works without it.

**RECEIVE_BOOT_COMPLETED**: starts your turned-on announcements again after the phone restarts.

**PACKAGE_USAGE_STATS** (Usage access): used only when Automatic profiles is on, to see which app is open so it can speak with that app's profile. Each check is used at that moment only. You grant and revoke it in Android settings.

The app does not request call log, SMS, location, microphone or camera permissions.

## When information leaves the phone

Only when you choose to send it.

- **Contact us** builds an email draft you review and send yourself.
- **Share diagnostics** shares a TXT report through Android's share sheet, after showing you a preview.
- **A crash report** opens as an email draft on the next launch, and only if you send it.

All three leave out the text you were reading, your dictionary words, and device identifiers.

## What the app cannot do

- It cannot read your screen. It receives the text an app chooses to send to the speech engine, nothing more.
- It cannot record audio. No microphone permission is declared.
- It cannot block or silence calls, even when it holds the Caller ID role.
- It cannot see what you do in other apps when Usage access is off.

## Good practice for the user

- Choose engines you trust, especially online voices.
- Keep your settings backup private; it is a ZIP file that is not encrypted.
- Review a draft before you send it. A support email is a deliberate act.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
