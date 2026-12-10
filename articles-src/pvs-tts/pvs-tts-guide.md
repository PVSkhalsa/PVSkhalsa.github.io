---
title: "PVS TTS: the complete guide"
slug: "pvs-tts-guide"
summary: "What the PVS TTS Android app is, what every screen does, and how its features fit together."
order: 1
updated: "10 December 2026"
app_version: "26.12.18"
---

# PVS TTS: the complete guide

PVS TTS is a free text-to-speech engine for Android. It does not make voices of its own. It takes the text that other apps ask to be spoken, and passes each part to the text-to-speech engines already installed on your phone, using the engine and voice you chose for that language.

This article is the overall map of the app. Every feature also has its own detailed article in this set.

## Who it is for

PVS TTS is made for blind and low-vision users first, and built to work with a screen reader such as TalkBack. Sighted users can use it in the same way. The app interface is in English.

A text-to-speech engine (often shortened to TTS) is the part of Android that turns written words into spoken audio. Your phone usually has one, for example Google Text-to-Speech. A screen reader, a reading app or a navigation app does not speak by itself; it sends the words to whichever engine is set as the phone's default.

## Why it exists

Most phones use one engine for every language. If that engine is weak in one language, the whole phone sounds wrong in that language. PVS TTS lets you choose a different engine and a different voice for each language, then appear to Android as a single engine. Punjabi can use one voice, Hindi another, English another, and the rest of the phone does not need to know.

## How it works, in plain steps

1. Android asks PVS TTS to speak some text.
2. PVS TTS looks at the writing system of the text. Gurmukhi letters mean Punjabi. Devanagari letters mean Hindi, Marathi, Nepali or Sanskrit. Arabic letters mean Urdu, Arabic, Persian, Pashto or Sindhi. Latin letters are handled by the language you set for Latin-script text.
3. Each part goes to the engine and voice you saved for that language, at the speed, pitch and volume you saved for it.
4. The audio is played back as the app's speech.

All of this happens on your phone. PVS TTS does not ask for the Android internet permission, so the app itself cannot send anything anywhere.

## The three tabs

The app has three tabs at the bottom: Home, Announcement and Settings. The top bar always shows the app name, a Scan button and the More options menu.

**Home** holds your speaking setup. It has three sub-buttons: Mode, Voices and Other configuration.

**Announcement** holds the optional spoken announcements: incoming calls, battery level and clock time. All of them are off until you turn one on.

**Settings** shows a list of setting names. Each name opens its own page, and the Back button returns to the list.

The first time you open the app, a welcome screen asks you to read the privacy policy, tick the languages you want to use, and press Done. You can restore an earlier settings backup from that same welcome screen.

## Speaking modes

Auto mode tries one engine for the whole text. If a single installed engine can read every language present in the text, that engine reads all of it. Otherwise the text is split by language.

Mix mode always splits the text by language, and speaks each part with the engine and voice set up for that language.

A Custom mode locks one engine that you choose for everything. If that engine does not support a language, the app reports it instead of quietly handing the text to a different engine. You can save more than one Custom mode, each with its own name.

There is also a Quick Settings tile named PVS TTS mode that switches between Auto, Mix and your saved Custom modes with one tap from the notification shade.

## Voices for each language

On Home, open Voices. Each language you have turned on appears as a button, with a tick when it is set up. Open a language to choose:

- the engine that speaks it,
- the voice inside that engine,
- speed, pitch and volume, saved as you change them,
- and a Test button that speaks a sample with the current settings.

Speed runs from 0.25x to 5.00x. Pitch runs from 0.25x to 2.00x. Volume runs from 0 to 100 percent. Every Speed slider has an Extended speed switch that changes the slider to a 25 to 500 percent scale, for users who want the whole range in front of them.

Only languages you tick appear here. Use Add language on the Voices page to change the list. Done applies the change; Back leaves the previous selection as it was.

## Emoji, punctuation, numbers and scripts

Home, Other configuration, has six categories: Emoji, Punctuation, Numbers, Latin-script language, Cyrillic-script language and Non-Latin language. Each category can be spoken in a fixed language of your choice, or follow the language of the text around it. The default is English.

Inside the Punctuation category there are two separate choices. Punctuation to read decides which signs are named: All, Most, Some, None, or Custom with a checkbox for each sign. Numbers to read decides which signs inside numbers are named, separately from ordinary punctuation. A decimal point is always spoken as point, and a plus sign is always spoken as plus.

## Speech rules that always apply

A few rules work without any setting:

- Mobile phone numbers are spoken one digit at a time, with no double or triple grouping, however they are written. OTPs, PINs, dates and amounts keep their ordinary reading.
- The plus sign is always spoken as plus, even when punctuation is set to None.
- At sign is spoken as at everywhere, including in email addresses.
- The word PVSKhalsa written without a space is spoken as P V S Khalsa.

## Text reading and the pronunciation dictionary

Settings, Text reading, holds the optional text rules: web links, dates with slashes, a dash between numbers, large numbers and the audio channel. It also holds the pause lengths after a comma, a full stop and a new line. Every choice starts at today's behaviour, so nothing changes until you pick something.

Settings, Pronunciation dictionary, lets you type a word and how it should be said. The replacement applies only when the word stands alone, in any capital or small letters, and only to what is spoken. Your written text is never changed.

Settings, Language speed and pitch, gives each language its own speed and pitch multiplier on top of the voice's own settings, for example Punjabi a little slower than English.

## Announcements

The Announcement tab has three announcers, each on its own page:

- **Call announcement** speaks when a call arrives. You can choose whether it says the number, the name, or both, how many times it repeats, and whether the ringtone is lowered while it speaks.
- **Battery announcer** speaks the battery level at set levels, when a charger is connected and when the battery is full.
- **Time announcer** speaks the clock time every 5, 10, 30 or 60 minutes, or at a custom interval you set.

Caller names need a separate setup: Contacts access and Android's Caller ID role. Without it, the call announcement still says the generic incoming-call message.

Every announcer is off by default. Turning one on first asks whether PVS TTS may run in the background, and nothing starts unless you choose Allow.

## Settings

Settings has seven entries, each on its own page:

- **Route TalkBack to Phone Speaker** plays a screen reader's speech on the phone speaker while a Bluetooth speaker stays connected for music. A tone test checks whether it works on your phone.
- **Background notification** shows a small "PVS TTS working" notice only while speech is running.
- **Keep PVS TTS running** opens your phone maker's auto-start page and Android's battery optimisation page.
- **Speech engine diagnostics** shares a technical TXT report, and shows a preview of it.
- **Text reading** holds the text rules and pause lengths.
- **Pronunciation dictionary** holds your word replacements.
- **Language speed and pitch** holds the per-language multipliers.

## Profiles

A profile gives one app its own voice setup. Add a profile for a messaging app, for example, and set its language, engine and voice without touching your main setup.

Automatic profiles, when turned on, applies the profile of the app you have open even while your screen reader is speaking. It needs Android's Usage access, which tells PVS TTS which app is open and when, not what the app shows. You grant and remove that access yourself in Android settings.

## More options

The menu holds Share app, Profiles, System TTS settings, Back up settings, Restore settings, Credits, Contact us, Join us, What's New, About and Tutorials. Every page opened from the menu has a Back button.

Contact us opens a form. Submit builds an editable email draft to the support address with a technical report in the body. Nothing is sent until you send it yourself.

## Backup

Back up settings saves a ZIP file holding your preferences. It is not encrypted, so keep it private. Restore settings brings a backup back, and Undo last restore returns you to the settings you had just before the last restore. Automatic backup can keep one current backup file in a folder you choose, rewritten when your settings change and after an update.

## Privacy in one paragraph

PVS TTS does not ask for the internet permission. There are no accounts, no ads and no analytics. Settings stay on your phone, and Android's own backup is switched off for this app. Information leaves the phone only when you choose to send a support or crash-report email. The privacy policy is at https://pvskhalsa.in/pvs-tts-privacy-policy/.

## What you need

- An Android phone running Android 8.0 or later.
- At least one other text-to-speech engine installed, for example Google Text-to-Speech. PVS TTS has no voices of its own, so it needs at least one engine to borrow.
- Android 10 or later for caller names.
- Android 12 or later for exact timing of the time announcer, and Android 13 or later for the notification permission.

Which languages and voices are available depends entirely on the engines you have installed. PVS TTS reads the list of languages each engine reports. If an engine reports nothing, the app says so and asks you to scan again.

## Good to know

- Pressing Back on the main screen asks "Do you want to exit?" first, so the app never closes by accident.
- After a crash, the next launch offers to send a short crash report by email. The report holds error categories and app locations, not the text you were reading.
- Google Play may show a rating request. PVS TTS asks at most once a day, only after some days of use and only while nothing is speaking. Google decides whether the card actually appears.
- Updates come through Google Play. The app can offer the Play update flow, and it never resets your settings.

## Links

- Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
- Privacy policy: https://pvskhalsa.in/pvs-tts-privacy-policy/
- Support email: support@pvskhalsa.in
- Website: https://pvskhalsa.in
