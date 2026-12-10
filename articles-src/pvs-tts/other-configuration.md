---
title: "Other configuration: how emoji, punctuation, numbers and scripts are spoken"
slug: "other-configuration"
summary: "The six categories that decide which language speaks emoji, signs, numbers and text in each script."
order: 8
updated: "10 December 2026"
app_version: "26.12.18"
---

# Other configuration: how emoji, punctuation, numbers and scripts are spoken

A screen reader does not only read words. It also meets emoji, punctuation marks, numbers, and text in scripts that several languages share. The Other configuration page decides which language speaks each of those, separately from your main voice setup.

Open Home and choose the **Other configuration** sub-button.

## The six categories

The page lists six buttons. Each opens a panel with a language choice:

- **Emoji**
- **Punctuation**
- **Numbers**
- **Latin-script language**
- **Cyrillic-script language**
- **Non-Latin language**

Only one panel is open at a time. Press a category again to close it.

## The language choice

Inside a panel there is one control, **Default language**. It lists "Follow the text" plus every language your engines report, and starts at English.

- **Follow the text** means the item is spoken using the language and voice of the words around it. An emoji inside a Punjabi sentence is spoken in Punjabi.
- **A fixed language**, for example English, means that category is always spoken in that language, whatever the surrounding text is.

The panel then explains that the category is spoken with that language's Voices page settings: engine, voice, speed, pitch and volume all follow the Voices page, including changes you make there later. There is no separate voice setup inside a category.

## Why English is the default

Emoji and sign names come from Unicode's CLDR data, which provides short spoken names in many languages. English is the most complete and the most familiar for most users, so it is the starting choice. You can change it per category: many people keep emoji in English and let numbers follow the text.

If you choose a language that has no bundled name data, the app says: "No bundled names for this language. Unnamed items are passed to the selected engine; pronunciation depends on that engine." At the bottom of the page, the app lists exactly which of your languages have name data and which do not.

## The Punctuation category is special

Inside Punctuation you get two extra controls, above the language choice:

- **Punctuation to read**: All, Most, Some, None or Custom.
- **Numbers to read**: All, Most, Some or None.

Both are explained in their own articles. They live here because punctuation is the category they belong to, not as separate settings.

## When categories apply

The page states the rule: category choices apply in Auto and Mix modes. A Custom mode keeps its own selected engine, so the categories' language choices matter only for how the text is split.

Changing a category language never changes your Voices page setup. It only decides which language's setup is used for that kind of item.

## What changed over time

Older versions of PVS TTS let each category have its own engine, voice, speed, pitch and volume. That was removed: a category now uses the ordinary setup for its language, which is simpler and avoids the same language sounding different in two places.

Setups saved by older versions inside categories are still stored but are no longer applied. If a category sounds different after an update, this is why, and the fix is to adjust that language on the Voices page.

## A practical setup

- **Emoji**: English, so the names are short and familiar.
- **Punctuation**: English, so marks are named the same way in every language.
- **Numbers**: Follow the text, so numbers in a Punjabi sentence are spoken by the Punjabi voice.
- **Latin-script language**: your main reading language, usually English.
- **Cyrillic-script language**: Russian, or whichever Cyrillic language you read.
- **Non-Latin language**: the language you read most in a shared script, for example Hindi for Devanagari.

Then read a mixed page and adjust only what sounds wrong.

## The last line of the page

At the bottom, the page names the data source: emoji and symbol names use Unicode CLDR, under the Unicode licence. Below that, it shows the last emoji or sign result, which is useful when a particular character came out wrong and you want to know which path it took.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
