---
title: "Adding and removing languages"
slug: "adding-languages"
summary: "Control which languages PVS TTS offers voices for, using the Add language list, search and the Done button."
order: 5
updated: "10 December 2026"
app_version: "26.12.18"
---

# Adding and removing languages

PVS TTS only sets up voices for languages you have turned on. The Add language page is where that list is kept. It is a short page, but the Done and Back buttons behave differently, and knowing which does what saves a lot of confusion.

## Where to find it

Open Home, choose Voices, then press **Add language**. The page opens as a full screen with a Back button and the title Add languages.

You meet the same list during the first setup, after the welcome screen. The setup asks for at least two languages before you can continue.

## What the page lists

The page shows every language reported by the installed engines on your phone, with a count at the top such as "48 languages found, 45 selected".

Each language is a checkbox:

- A tick means the language is on.
- No tick means it is off.
- A language that already has a saved voice setup shows "✓ set up" after its name, so you can tell at a glance which ones you have configured.

Above the list are three buttons:

- **Select all** turns every language on.
- **Deselect all** turns every language off.
- **Invert selection** swaps the ticks and the blanks in one step.

Below them is a search field. Type part of a language name to filter the list. Filtering never loses a tick you already made, and it does not move your focus away.

## How the ticks take effect

This is the part worth remembering.

- Ticks are applied when you press **Done** at the bottom of the page.
- Pressing **Back**, either the button at the top or the phone's Back, leaves the list exactly as it was before you opened the page.

So the page is safe to explore. You can tick and untick, change your mind, and leave with Back knowing nothing changed. Press Done only when you mean it.

The Done button is pinned at the bottom, above Android's navigation bar, while the list scrolls. A screen reader describes it as "Done. Applies the selected languages and returns to the previous screen."

## What turning a language off does

Turning a language off removes it from the Voices page, so it no longer appears there and you cannot open its setup. It does not delete the setup you had already saved for it. If you turn the language back on later, your saved engine, voice, speed, pitch and volume are still there.

Turning a language off does not stop PVS TTS from speaking that language when text arrives in it. The language routing still works; the app falls back to whatever setup exists for that script, or to the engine default. The difference is that you can no longer edit that language's voice from the Voices page.

## When an engine does not report its languages

If some engines did not report their language lists, the page says: "Some engines did not report languages. Use Scan in the top toolbar to try again."

Press **Scan** in the top bar. PVS TTS re-reads every installed engine and rebuilds the list. This is also worth doing after installing or updating an engine.

If the list is completely empty, the page explains that no languages were found and asks you to install a text-to-speech engine, then press Scan.

## Languages with no name data

Emoji, punctuation and number names come from Unicode's CLDR data, which is bundled for a long list of languages. If you choose a category language that has no bundled names, the app says so and passes the unnamed items to the engine instead. The Voices page is not affected: every language the engines report can still be spoken.

## A sensible list

Most people do well with a short list: the languages they actually read, plus any language their messages arrive in. A long list of forty languages makes the Voices page slow to move through with a screen reader, and most of those languages will never be used.

You can always add more later. Nothing is lost by keeping the list tight.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
