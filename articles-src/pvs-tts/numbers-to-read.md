---
title: "Numbers to read: All, Most, Some and None"
slug: "numbers-to-read"
summary: "Choose which signs inside numbers are spoken, separately from ordinary punctuation, while digits are always read."
order: 10
updated: "10 December 2026"
app_version: "26.12.18"
---

# Numbers to read: All, Most, Some and None

Numbers need their own rule. In ordinary text you may want commas and colons silent, but inside a number a colon can be the difference between a time and a ratio. Numbers to read is a separate setting for exactly that.

## Where it is

Open Home, Other configuration, open the **Punctuation** category, and find **Numbers to read** below Punctuation to read.

## The four levels

The setting starts on Some, which is the behaviour PVS TTS has always had.

**Some** (the default): only the decimal point is named, and every other sign inside a number stays silent. 3.14 is read as "3 point 14".

**Most**: the colon is named as well. A time written as 10:30 is read as "10 colon 30" instead of "10 30".

**All**: every sign inside a number is named. A version like 26.11.80 is read as "26 point 11 point 80", and 10:30 is read as "10 colon 30". Hyphens, slashes and other marks inside numbers are named too.

**None**: no sign inside a number is named, apart from the decimal point, which is always spoken as point.

## Rules that hold at every level

- Digits themselves are always spoken. The setting never makes a number disappear; it only decides which signs around the digits are named.
- A decimal point is always spoken as point, even on None. 3.14 never becomes "3 14".
- The plus sign is always spoken as plus, whatever level you choose, inside a number or outside it.

## Why a separate setting exists

The two jobs are different. Punctuation to read is about sentences: commas between clauses, full stops at the end, question marks. Numbers to read is about precision: whether 1.5 is a number with a decimal point or two numbers with a full stop between them.

Separating them means you can set punctuation to None, so reading flows, and still hear "3 point 14" correctly. Or set punctuation to All for proofreading and keep numbers quiet.

## What it does not change

Numbers are still spoken by whichever engine and voice handles that language. A number inside a Punjabi sentence is spoken by the Punjabi voice, with the Punjabi voice's idea of how to say the digits. If you want numbers in a fixed language, set the Numbers category language in Other configuration to that language.

Large numbers, meaning whole numbers of six to nine digits or numbers grouped with commas like 12,50,000, can be written out in words instead. That is a different setting, in Settings, Text reading, called Large numbers. Numbers to read still applies to the digits that remain.

## Choosing a level

- **Some** for everyday reading. You hear decimal points and nothing else.
- **Most** if you read times a lot, because 10:30 becomes "10 colon 30" instead of an ambiguous "10 30".
- **All** for technical reading, version numbers, coordinates, and anything where the marks carry meaning.
- **None** if your engine reads numbers well on its own and you prefer fewer words.

## A worked example

The text "Meeting at 10:30, version 26.11.80, 3.14 kilos" behaves like this:

- On Some: "Meeting at 10 30, version 26 point 11 point 80, 3 point 14 kilos".
- On Most: "Meeting at 10 colon 30, version 26 point 11 point 80, 3 point 14 kilos".
- On All: "Meeting at 10 colon 30, version 26 point 11 point 80, 3 point 14 kilos", with the colons and points all named explicitly.
- On None: "Meeting at 10 30, version 26 point 11 point 80, 3 point 14 kilos". The decimal point stays, because it is the one sign this setting never silences.

Change the level, read the same message again, and pick what you can follow.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
