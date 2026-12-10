---
title: "Dates with slashes: choose day, month or year order"
slug: "dates-with-slashes"
summary: "Make a date like 03/04/2026 speak as a real date in the order you expect, in English."
order: 13
updated: "10 December 2026"
app_version: "26.12.18"
---

# Dates with slashes: choose day, month or year order

03/04/2026 means two different days depending on where you learned to write dates. Read aloud as bare numbers, it is ambiguous. This setting turns a slash date into spoken words with the month named.

## Where it is

Open Settings, then **Text reading**, then find the **Dates with slashes** heading.

## The choices

- **As written, as now**: the default. The date is left exactly as it is, and the engine reads the digits.
- **Day, month, year**: 03/04/2026 is read as the third of April 2026.
- **Month, day, year**: 03/04/2026 is read as March the fourth 2026.
- **Year, month, day**: 2026/04/03 is read as the third of April 2026.

The month is always said as an English month name.

## What it applies to

The setting is used for dates written with slashes and a four digit year, such as 03/04/2026 or 2026/04/03.

It is off by default, and when it is off nothing changes at all.

## Dates that cannot be real are left alone

If the numbers do not make a real date, for example 31/02/2026, the text is left as written. PVS TTS does not guess and does not invent a corrected date. This protects you from hearing a plausible date that is not the one on the page.

## English only

The setting works only while the Numbers category language and Latin-script text are both English. In any other language, the date is left as written.

That restriction exists because month names in another language would need that language's grammar, and a half-translated date is worse than a clear one.

## Why it matters

A blind user booking a train, reading a receipt or checking a deadline cannot glance at the shape of a date. "Three four twenty twenty-six" gives no clue which number is the day. "The third of April 2026" does.

## A worked example

With Day, month, year selected, the text "Due 03/04/2026" is spoken as "Due the third of April 2026".

With Month, day, year selected, the same text is spoken as "Due March the fourth 2026".

With the setting off, the same text is spoken as the engine chooses, usually "Due three four twenty twenty-six" or "Due zero three zero four twenty twenty-six".

## What it does not touch

- Dates written with words, such as 3 April 2026.
- Dates with dashes or dots, such as 03-04-2026.
- Times, amounts, phone numbers and codes.
- The written text itself, which is never changed.

## Related settings

Large numbers can also affect how a year-like number is spoken, and Dash between numbers covers ranges such as 2026-2027. If a date is still read oddly, check those two settings before assuming the date setting failed.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
