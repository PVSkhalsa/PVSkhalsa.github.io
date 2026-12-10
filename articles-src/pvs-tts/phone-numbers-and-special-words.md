---
title: "Phone numbers, the plus sign and the word PVSKhalsa"
slug: "phone-numbers-and-special-words"
summary: "The speech rules that work without any setting: mobile numbers digit by digit, plus spoken as plus, and PVSKhalsa split correctly."
order: 11
updated: "10 December 2026"
app_version: "26.12.18"
---

# Phone numbers, the plus sign and the word PVSKhalsa

Some speech rules in PVS TTS have no setting. They exist because a wrong reading of a number or a name can cost a user real money or real embarrassment. This article explains what they do and, just as usefully, what they leave alone.

## Mobile numbers are spoken one digit at a time

A mobile number is read digit by digit, with no "double" or "triple" grouping and no spoken word for the spaces.

The number 9781907100 is read as "nine seven eight one nine zero seven one zero zero", not "nine billion seven hundred and eighty-one million...".

Spaces, dashes and brackets inside the number are treated as short pauses, never spoken as words. So +91 97819 07100 still reads as a run of digits.

### What counts as a mobile number

The rule is kept narrow on purpose, so ordinary numbers never change:

- With a plus sign or a 00 country prefix: 10 to 15 digits, which covers international mobile numbers.
- Without a prefix: exactly 10 digits starting with 6, 7, 8 or 9 (the Indian mobile shape), 11 digits with a leading 0, or 12 digits starting with 91.
- Written bare, or with spaces, dashes or brackets between groups.

### What is deliberately left alone

- OTPs, PINs and other short codes under ten digits.
- Dates, times, decimals, versions, amounts, account and card numbers.
- A 12-digit run grouped exactly 4-4-4, which is the Aadhaar shape.
- A digit run touching a letter, digit, dot, slash, colon, at sign or equals sign at either end, because that run belongs to something else, such as a date-time, a decimal, a version, an identifier or a link.

### Labels that stop the rule

Real messages name what the digits are. If a label such as OTP, code, PIN, passcode, password, verification, order, account, card, amount, balance, ticket, booking, PNR, price or total appears within two words before the number, the number keeps its ordinary reading.

The same applies to unit words after the number, such as views, likes, subscribers, kg, km, minutes, percent, lakh or crore.

These labels are recognised in English, Punjabi, Hindi and Urdu, because that is how people actually write them.

### The known limit

The label check works in those four languages. In other scripts a number that follows a code label may still be read digit by digit. It is a small risk, and it only affects numbers of ten digits or more.

## The plus sign is always plus

Wherever a plus sign appears, PVS TTS says "plus". Inside a number, at the start of a number, at the end of a number, or in ordinary text. This holds even when Punctuation to read is set to None or Some.

That matters for phone numbers with country codes and for arithmetic. It is one of the few rules that ignores your punctuation setting, and it is deliberate.

## At sign is always at

At sign is spoken as "at" everywhere, including in email addresses, even when punctuation is set to None. An email address is always read in full: name at gmail dot com.

## PVSKhalsa is spoken as P V S Khalsa

The brand name is often written without a space. Left to an engine, "PVSKhalsa" comes out as an unrecognisable jumble. PVS TTS recognises the exact token and hands the engine "P V S Khalsa" instead.

The match is exact and case sensitive, and only on its own: if a letter or digit touches it on either side, it is part of a longer identifier and is left alone.

## The written text is never changed

Every rule in this article works on the copy of the text that is sent to the speech engine. The text in the app you are reading, the message you are composing, the document you are editing: none of it is modified. If you copy a phone number out of a message, you get the number exactly as written.

## When a rule gets it wrong

Two things help:

- **Share diagnostics** from Settings, Speech engine diagnostics produces a report of what happened during speech, without the spoken text. It shows which path a request took, which is useful when a number was read in an unexpected way.
- **The pronunciation dictionary** lets you override a word you hear wrongly. It works on whole words only, so it cannot rewrite a number, but it can fix a name.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
