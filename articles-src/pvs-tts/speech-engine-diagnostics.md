---
title: "Speech engine diagnostics: share a report that helps fix a problem"
slug: "speech-engine-diagnostics"
summary: "Send a technical TXT report about speech timing and settings, without the text you were reading."
order: 28
updated: "10 December 2026"
app_version: "26.12.18"
---

# Speech engine diagnostics: share a report that helps fix a problem

When speech goes wrong, the useful question is where it went wrong: which engine was asked, how long it took to start, how much text arrived. The diagnostics page answers that, and lets you send the answer without sending what you were reading.

## Where it is

Open Settings, then **Speech engine diagnostics**.

## The Share diagnostics button

**Share diagnostics** opens Android's share chooser with a complete TXT file attached. Nothing is sent until you choose an app and send it yourself.

The page lists what the report includes and, just as importantly, what it leaves out.

**Included**: current settings, engine and voice identifiers, and the app identifiers of any profiles you have configured.

**Not included**: the text you asked PVS TTS to speak, your dictionary words, custom labels, imported file names, or device identifiers.

The report also carries technical counts and timings: how long each speech request waited for the engine, how long the engine took to become ready, and how long until the first audio arrived. Engine names appear as anonymous labels such as E1, so the report can be read without exposing which apps you use.

## The preview

Below the button, the page shows a preview of the report, limited to the first 12000 characters. It is there so you can see what you are about to share before you share it.

The page notes two limits honestly:

- Current settings may differ from the settings at the moment of a failure. The report proves what the app is set to now, not what it was set to then.
- Request details last only for the current app process. Share soon after a problem, before restarting the phone or the app.

## When to use it

- Speech starts late, stops early, or skips lines.
- A particular engine misbehaves and you want the developer to see the timing.
- A language sounds wrong and you have already checked the voice settings.
- You are reporting a bug and want to include technical evidence.

## When not to use it

- For a question about how a feature works: the Contact us form is enough, and it carries a shorter report.
- For anything about the text you were reading. The report does not contain it, and the developer cannot see it.

## What the report looks like

The preview begins with a header naming the app version, the phone model, the Android version and the time. Then come counters and events from the speech engine, and the settings block.

Because the report is a plain text file, you can open it in any text editor before sending it, and you can keep a copy.

## Crash reports

If the app crashes, the next launch offers to send a short crash report by email. That report is built differently: it holds error categories and app source locations only, with no exception messages, no thread names and no spoken text. It also opens as an editable draft, so you decide whether to send it.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
