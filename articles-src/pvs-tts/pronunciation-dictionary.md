---
title: "Pronunciation dictionary: teach PVS TTS how to say a word"
slug: "pronunciation-dictionary"
summary: "Type a word and how it should be said, and hear the replacement only where that word stands alone."
order: 18
updated: "10 December 2026"
app_version: "26.12.18"
---

# Pronunciation dictionary: teach PVS TTS how to say a word

Every voice mispronounces something. A name, a place, a brand, a technical term. The pronunciation dictionary lets you replace a word in speech without changing the text.

## Where it is

Open Settings, then **Pronunciation dictionary**.

## How a replacement works

You type two things:

- **Word as it is written**: the exact word you want to catch.
- **How to say it**: the spelling or syllables that make the voice say it correctly.

Press **Add or update word** and the entry is saved.

The rule is narrow on purpose: the word is replaced only when it stands alone, and in any capital or small letters. "Kirtan" catches "kirtan", "Kirtan" and "KIRTAN", but it does not touch "Kirtanji" or "mkirtan".

The replacement applies only to what is spoken. Your written text is never changed, so a document you are editing keeps its original spelling.

## A worked example

The voice says "Gurbani" as if it rhymed with "church".

1. Type Gurbani in **Word as it is written**.
2. Type the phonetic spelling you want, for example Goorbani, in **How to say it**.
3. Press Add or update word.
4. Read a line containing the word and listen.

If the result is wrong, edit the entry: press the entry button, which loads both fields for editing, change the "How to say it" value, and press Add or update word again.

## Managing your words

Each saved entry appears twice:

- a button showing "word : said as", which loads it for editing,
- a **Delete** button named for the word.

A count above the list tells you how many words are saved, for example "12 words in the dictionary".

At the bottom, **Delete all words** asks for confirmation and then clears the list. The confirmation says how many words will go.

## What it cannot do

- It cannot rewrite part of a word. Only whole words are matched.
- It cannot change numbers. A phone number or an amount is handled by the speech rules, not by the dictionary.
- It cannot set a different voice or language for the word. The replacement is spoken by the same voice as the surrounding text.
- It cannot fix a voice that is wrong about everything. If a whole language sounds wrong, change the engine or voice on the Voices page instead.

## Where your words are kept

The dictionary is part of your app settings. It is saved in a settings backup, and it comes back when you restore one. It is not uploaded anywhere.

The technical reports the app can send deliberately leave dictionary words out, so a support email does not reveal what you have been correcting.

## Practical uses

- Names of people you hear often, spelled the way the voice needs them.
- Place names in a language the voice reads badly.
- Brand names that are said as a jumble, such as a name written without spaces.
- Technical words with unusual syllables.

Keep the list short. Every entry is a rule the app must check against every word it speaks, and a long list of broad words can catch text you did not intend.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
