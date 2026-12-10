---
title: "Pauses after a comma, a full stop and a new line"
slug: "pauses"
summary: "Choose how long the voice waits after each mark, from no pause to one full second."
order: 17
updated: "10 December 2026"
app_version: "26.12.18"
---

# Pauses after a comma, a full stop and a new line

Some voices rush. A full stop becomes a comma, a new paragraph becomes one long sentence, and a list of items runs together. The Pauses section lets you set the silence yourself.

## Where it is

Open Settings, then **Text reading**, then find the **Pauses** heading at the bottom of the page.

## The three choices

- **Pause after comma**
- **Pause after full stop**
- **Pause after new line**

Each has the same options:

- **As now**: the default. The voice keeps its own pause, exactly as before.
- **No pause**
- **Short, 150 milliseconds**
- **Medium, 300 milliseconds**
- **Long, 600 milliseconds**
- **Very long, 1 second**

A millisecond is one thousandth of a second, so 600 milliseconds is about six tenths of a second, roughly the length of a slow breath.

## How the pause is made

Choosing a length does two things:

1. The text is split at that mark.
2. The chosen silence is inserted between the pieces.

Because the text is split, the mark itself is no longer spoken by the voice. If your Punctuation to read setting was naming full stops, a full stop that becomes a pause will not be named any more.

## What to expect when speech starts

Splitting long text at marks means the engine has more, smaller pieces to prepare. Speech can therefore start a little later than before, especially on the first sentence after the app has been idle. This is a real trade-off, not a bug.

## When each choice helps

- **A longer pause after a full stop** when the voice runs sentences together and you lose your place.
- **A longer pause after a new line** when reading lists, addresses or code, where each line is a separate item.
- **A shorter pause after a comma** when a voice is slow and every comma feels like a stop.
- **No pause** when a voice inserts a heavy pause you dislike and you would rather hear the words straight through.

## A worked example

Reading "First item, second item. Third item." with Pause after full stop set to Long, 600 milliseconds:

- The full stop becomes 600 milliseconds of silence.
- The voice does not say "full stop", even if Punctuation to read is set to All.
- The comma keeps its ordinary treatment unless you also changed the comma setting.

## Interaction with other settings

- **Punctuation to read**: a mark that becomes a pause is not named. If you want both the name and the pause, keep the punctuation level silent for that mark and let the pause do the work.
- **Language speed and pitch**: pause lengths are absolute, not scaled by speed. A 600 millisecond pause stays 600 milliseconds whether the voice reads at 1.00x or 3.00x.
- **Announcements**: the pause settings apply to text spoken through the engine. The announcements have their own phrasing.

## Starting point

Leave all three on As now for a week. If a particular mark annoys you, change only that one. Most people end up with a longer pause after a full stop and after a new line, and everything else unchanged.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
