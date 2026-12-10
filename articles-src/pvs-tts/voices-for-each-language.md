---
title: "Voices for each language: engine, voice, speed, pitch and volume"
slug: "voices-for-each-language"
summary: "Set up how each language sounds, and test it, from the Voices page."
order: 4
updated: "10 December 2026"
app_version: "26.12.18"
---

# Voices for each language: engine, voice, speed, pitch and volume

The Voices page is where each language gets its sound. This is the page most people come back to, because a voice that is too fast or too deep is the difference between comfortable listening and hard work.

Open Home, then choose the Voices sub-button.

## What the page shows

At the top, a line explains that every change is saved as you make it, and that opening a language shows its engine, voice, speed, pitch and volume.

Below that are two buttons and then one button per language:

- **Add language** opens the list of languages you can turn on or off.
- **Find language** opens a searchable list of the languages already on, so you can jump straight to one without scrolling.
- Each language is a button with its name. A tick after the name means that language already has a saved setup.

A screen reader reads a language button with its state, for example "Punjabi, set up, collapsed".

## Opening a language

Press the language button to open its panel. Press it again to close it.

Inside the panel:

1. **Engine**: a list of the installed engines that report this language. If none do, the page says so and suggests pressing Scan in the top bar after installing one.
2. **Voice**: the voices that engine offers for this language, plus "Engine default" if you would rather let the engine decide. A voice that needs the internet is marked "(online)".
3. **Speed**: a slider. Speed 1.00x is the voice's normal speed. 2.00x is twice as fast, 0.50x is half speed. The range is 0.25x to 5.00x.
4. **Extended speed (slider up to 500%)**: an On/Off switch beside the slider, explained in its own article.
5. **Pitch**: a slider from 0.25x to 2.00x. 1.00x is the voice's normal pitch.
6. **Volume**: 0 to 100 percent, applied to the speech PVS TTS plays.
7. **Test**: speaks a sample sentence in this language with the current settings, so you can hear the result before you rely on it.

## How the sliders read

TalkBack announces a slider's position as a percentage. PVS TTS arranges the Speed slider so that the normal speed, 1.00x, sits at the announced 20 percent, which is where most people expect the middle of a slider to be. The lower part of the slider, 0 to 20 percent, covers 0.25x to 1.00x. The upper part, 20 to 100 percent, covers 1.00x to 5.00x.

Above the slider, the exact value is printed as text, for example "Speed: 1.50x". With Extended speed on, the text also shows the percentage, for example "Speed: 1.50x (150%)".

Pitch follows the same idea: 1.00x sits at 20 percent, and the printed value above the slider always tells you the exact multiplier.

## What is saved, and when

Every change is saved the moment you make it. There is no Save button on this page. If you move the speed slider three times, three values are written, and the last one is what the app keeps.

Settings are kept per language. Changing Punjabi's speed does not change English's.

## The Test button

Test builds a sample sentence in that language, asks the engine to speak it at the current settings, and plays it. For Punjabi the sample is a Punjabi greeting; for Hindi, an Urdu, Spanish, French or German sample exists too; other languages get an English sentence.

Test uses the saved setup, so press it after choosing the engine and voice. If the engine cannot speak the language, the page says "This engine could not speak Punjabi." rather than failing silently.

While the test is running, the status line reads "Speaking test at 1.50x speed...", and it changes to "Test finished." when playback ends.

## When a language has no engine

If no installed engine reports a language, the panel says so and points you to the Scan button in the top bar. This usually means the language is genuinely unavailable on your phone, and the fix is to install an engine that supports it, or to turn the language off in Add language.

## Custom modes change this page

If you are using a Custom mode, the engine choice is locked to that mode's engine, and the panel tells you which engine it is. The other controls still work: voice, speed, pitch and volume are saved for that mode separately, so a Custom mode can sound different from your normal setup.

## A practical starting point

For each language you actually read:

1. Choose an engine that sounds clear to you.
2. Try two or three voices with Test.
3. Set the speed where you can follow comfortably, not the fastest you can survive.
4. Leave pitch and volume at their defaults unless something sounds wrong.

Then read a real page in your screen reader and adjust once more. Real text is a better test than a sample sentence.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
