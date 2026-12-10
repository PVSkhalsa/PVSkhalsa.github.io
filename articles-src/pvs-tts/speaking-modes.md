---
title: "Auto, Mix and Custom: how the three speaking modes work"
slug: "speaking-modes"
summary: "Choose how PVS TTS picks an engine for mixed-language text: one engine for everything, split by language, or one engine locked for all."
order: 3
updated: "10 December 2026"
app_version: "26.12.18"
---

# Auto, Mix and Custom: how the three speaking modes work

The mode decides which engine speaks. You set it once, on the Home tab, and it applies everywhere: in your screen reader, in reading apps, in everything that speaks through PVS TTS.

Open Home and choose the Mode sub-button. You will see three choices, each a radio button:

- Auto mode
- Mix mode
- Custom mode

Only one can be selected at a time.

## Auto mode

Auto mode tries to use one engine for the whole text. If a single installed engine reports every language present in the text, that engine reads all of it. This is the smoothest result, because the whole sentence is spoken by one voice with one rhythm.

If no single engine covers every language in the text, PVS TTS splits the text by language and uses your per-language setups, the same way Mix mode does.

Use Auto when most of your reading is in one language, and you would rather have one consistent voice than a perfect voice for each part.

## Mix mode

Mix mode always splits the text by language. Each part is spoken by the engine and voice you set up for that language in the Voices page.

A line that mixes Punjabi and English, for example, is spoken in two voices: the Punjabi words in your Punjabi voice, the English words in your English voice. This is the mode most people want when they read messages that mix scripts.

Below the choices, the app explains which language settings apply:

- For Latin letters, the language you set for Latin-script text.
- For Cyrillic letters, the language you set for Cyrillic-script text.
- For other scripts shared by several languages, the language you set for Non-Latin text.

Those three choices live on Home, Other configuration.

## Custom mode

A Custom mode locks one engine for everything. You choose the engine once and give the mode a name. The text is still split by language, but every part is spoken by that one engine.

If the locked engine does not support a language in the text, PVS TTS reports that language instead of silently handing it to another engine. That is the point of a Custom mode: you always know which engine is speaking, even when the answer is "this engine cannot".

Custom modes are useful when you trust one engine's pronunciation, or when a second engine misbehaves in your screen reader.

### Adding a Custom mode

1. On Home, Mode, select Custom mode.
2. Type a name in the Custom mode name field, for example "Google only".
3. Open the Engine list and choose an engine.

As soon as you choose an engine, the mode is saved and selected. A message confirms it, for example "Custom mode Google only added and selected".

If you press the Engine list with an empty name, the app tells you to enter a name and choose an engine first.

### Removing a Custom mode

Each saved Custom mode has a Remove button below the choices, named for the mode, for example "Remove custom mode Google only". Removing the mode you are currently using puts the app back to Auto mode.

If only one Custom mode exists, selecting Custom mode picks that one immediately.

## Switching modes without opening the app

PVS TTS includes a Quick Settings tile named PVS TTS mode. Add it once to your notification shade, and from then on one tap moves the mode to the next one in the list: Auto, then Mix, then each saved Custom mode, then back to Auto.

The tile shows the current mode as its subtitle, and a screen reader reads the tile as, for example, "PVS TTS mode, Mix".

## Which mode should you choose?

- **Auto** if one engine covers your usual reading and you want one voice.
- **Mix** if you read text that mixes scripts and want each language in its best voice.
- **Custom** if you want one engine, always, and want to be told when it cannot speak something.

You can change modes as often as you like. Nothing else in your setup is affected.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
