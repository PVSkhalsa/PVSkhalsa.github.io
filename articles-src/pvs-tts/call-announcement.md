---
title: "Call announcement: hear who is calling, and how many times"
slug: "call-announcement"
summary: "Set up the spoken call announcement: number, name or both, repeats, ringtone lowering, and caller-name setup."
order: 21
updated: "10 December 2026"
app_version: "26.12.18"
---

# Call announcement: hear who is calling, and how many times

A phone that rings silently in your pocket is a missed call. The call announcement speaks while the phone is ringing, so you know a call is arriving and, if you want, who it is from.

## Where it is

Open the Announcement tab, then **Call announcement**. The page opens with Back and the title Call announcement.

## Turning it on

The switch on the page is labelled **Call announcement**. It is off by default. While it is off, nothing is spoken and nothing runs in the background.

The first time you turn it on, the app asks whether PVS TTS may run in the background. Choose Allow to continue, or Deny and the announcer turns itself off again. Nothing starts before you choose.

After Allow, Android shows a quiet notification while the announcer runs. It appears in your notification list only if notifications are allowed for PVS TTS.

## What it says

By default the announcement is a generic incoming-call message. To hear the caller's number or name, use **What to announce**:

- **Number only**
- **Name only**
- **Both (name and number)**

Name only needs the caller-name setup described below. Without it, Android supplies no name, so the generic incoming-call message is spoken instead.

## Repeating

Two controls decide how often the announcement repeats while the phone keeps ringing:

- **Announce how many times**: 1 to 6.
- **Repeat after**: 3, 4, 5, 6, 7, 8, 9 or 10 seconds, or **Custom**.

Choosing Custom opens a field labelled **Custom seconds, 1 to 120** and a **Save custom seconds** button. Enter a whole number in that range; anything else is refused with a message.

The repeat happens only while the phone is still ringing. The wait is counted from the end of one announcement to the start of the next.

## Lowering the ringtone

**Lower the ringtone while the name is spoken** is an On/Off switch. When on, the ringtone volume goes down while the announcement speaks and comes back when it is silent. When off, the ringtone is left alone.

This helps when the ringtone is loud enough to drown out the voice, which is common on a phone carried in a bag.

## Caller names

The page shows the state of the caller-name setup:

- **Caller-name setup: ready** or **off or incomplete**.
- **Phone state access: allowed** or **not allowed yet**.

A **Caller-name setup** button opens the setup page. The setup is optional and remains off until you enable it; it is explained in its own article.

The line under the button is worth reading before you start: the setup explains Contacts access and replacing your Caller ID or spam app before asking Android, and Cancel asks for neither. The app does not read call history, does not upload anything, does not block or silence calls, and does not replace your dialer.

## Permissions

Turning the announcement on asks for phone state access, which tells PVS TTS that a call is ringing. If you refuse it, the call announcement stays off and the app says so.

On Android 13 and later, the notification permission may also be requested, so the running notice can appear.

## The last result line

At the bottom of the page, **Last result** tells you what happened the last time the announcer ran. If it says nothing has been spoken yet, the announcer has not fired since it was turned on.

## What the announcement cannot do

- It cannot block, reject or silence a call.
- It cannot announce a call from a private or hidden number by name, because there is no number to match.
- It cannot speak a name for a contact that cannot be matched, or when Contacts access is denied.

In all of those cases the generic incoming-call announcement is used, so you still know a call is arriving.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
