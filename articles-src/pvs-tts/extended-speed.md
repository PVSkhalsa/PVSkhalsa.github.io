---
title: "Extended speed: the 25 to 500 percent slider"
slug: "extended-speed"
summary: "Turn on Extended speed beside any Speed slider to work in whole percentages, from 25 to 500, without changing your saved speed."
order: 6
updated: "10 December 2026"
app_version: "26.12.18"
---

# Extended speed: the 25 to 500 percent slider

Screen reader users often think about speech speed in percentages, not multipliers. "Read at 250 percent" is easier to picture than "1.50x". Extended speed changes the Speed slider so it works in whole percentages, while the audio range stays exactly the same.

## Where the switch is

Every Speed control in the app has the switch beside it, labelled **Extended speed (slider up to 500%)**. That includes:

- each language's voice panel on the Voices page,
- each language inside a profile,
- each announcement page that has its own voice settings,
- and the Language speed and pitch page's per-language speed choices (which use fixed steps rather than a slider).

The switch is remembered separately for each panel. Turning it on for Punjabi does not turn it on for English, and turning it on in a profile does not change the main Voices page.

## What changes when it is on

With the switch off, the Speed slider is the standard one. It runs from 0.25x to 5.00x, with 1.00x sitting at the announced 20 percent.

With the switch on, the slider becomes a direct percentage scale from 25 to 500:

- 25 means 0.25x, the slowest.
- 100 means 1.00x, the voice's normal speed.
- 200 means 2.00x, twice as fast.
- 500 means 5.00x, the fastest the app sends to an engine.

The text above the slider shows both forms while Extended speed is on, for example "Speed: 1.50x (150%)". TalkBack announces the slider position as a percentage, which now matches the value you care about.

## Your saved speed does not change

This is the important part. Turning the switch on does not speed anything up or slow anything down. The stored speed value stays the same; only the scale you are looking at changes.

If a voice was set to 1.50x with the standard slider, it is still 1.50x after you turn Extended speed on. The slider now sits at 150 instead of somewhere in the upper half of a 0 to 100 scale.

That means the switch is safe to use as a preference. Turn it on if you think in percentages. Turn it off if you prefer the original slider. Nothing about the sound changes either way.

## Why the range is the same

PVS TTS sends speeds to the engine between 0.25x and 5.00x in both modes. The extended slider is a different way of expressing the same range, with finer control at ordinary speeds and a percentage reading that matches how many people describe speech.

Engines themselves differ. Some speak at 5.00x without distortion; others start to smear words past 2.00x or 3.00x. The slider sets what PVS TTS asks for; the engine decides how it sounds.

## Step by step

1. Open Home, Voices, and open a language.
2. Find the Speed section and turn on **Extended speed (slider up to 500%)**.
3. Adjust the slider. The text above it shows the multiplier and the percentage together.
4. Press Test to hear the result with the current voice.
5. Turn the switch off again if you prefer the older slider. Your speed is unchanged.

## When to leave it off

If you already have a speed you like and you never think about percentages, leave the switch off. The standard slider puts most of its travel in the useful 1.00x to 5.00x range, which some people find quicker to adjust with a screen reader.

If you have ever wanted to say "make it 200 percent" and get exactly that, turn it on.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
