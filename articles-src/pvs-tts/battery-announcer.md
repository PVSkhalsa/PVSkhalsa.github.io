---
title: "Battery announcer: hear the level, the charger and a full battery"
slug: "battery-announcer"
summary: "Spoken battery levels at set percentages, plus a message when a charger is connected and when the battery is full."
order: 23
updated: "10 December 2026"
app_version: "26.12.18"
---

# Battery announcer: hear the level, the charger and a full battery

Battery level is one of those things sighted users glance at. The battery announcer says it out loud, at the moments that matter.

## Where it is

Open the Announcement tab, then **Battery announcer**. The page opens with Back and the title Battery announcer.

## Turning it on

The switch is labelled **Battery announcer**. It is off by default, and while it is off nothing is spoken and nothing runs in the background.

Turning it on first asks whether PVS TTS may run in the background. Choose Allow, or Deny and the announcer turns itself off. After Allow, Android shows a quiet notification while it runs.

## What it can say

Four switches, each independent:

**Level announcements**: speaks the level each time the battery drops to 90, 80, 70, 60, 50, 40, 30, 20 and 10 percent. The level at the moment you turn the announcer on is not announced, so switching it on does not trigger an immediate reading.

**Also at those levels while charging**: by default the level announcements happen while the battery is going down. Turn this on and the same levels are announced while charging as well.

**Charger connected**: when a charger is plugged in, the app speaks a sentence with the real level, for example "Charger connected, 45 percent".

**Battery fully charged**: speaks when the battery reaches full.

Two test buttons, **Test charger connected** and **Test fully charged**, speak the same phrases with sample values, so you can check the voice without waiting for the battery to change.

## The voice it uses

The battery announcer has its own voice settings: engine, language, voice, speed, pitch and volume, saved with the Save button at the bottom of the page.

If no voice is saved yet, the page says so, and explains that turning the announcer on uses your configured voice for the language, or the phone's default text-to-speech engine.

The Save button is only available when a supported engine and language are chosen. Pressing Save speaks a short confirmation in the chosen language.

## A worked example

You want to know when the phone is low, and when a charger has been connected.

1. Turn on Battery announcer and choose Allow.
2. Leave Level announcements on. You will hear the level at 20 and 10 percent.
3. Turn on Charger connected.
4. Press Test charger connected to hear the phrase.
5. Press Save if you changed the voice settings.

## What it does not do

- It does not speak every percent. The fixed levels keep it from becoming noise.
- It does not keep the phone awake. It runs only because the announcer service is on.
- It does not work if Android has stopped background apps. See the article on keeping PVS TTS running if announcements stop after a while.

## The last result line

**Last result** shows what the announcer last said, or "nothing spoken yet". It is the quickest way to tell whether the announcer has ever fired.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
