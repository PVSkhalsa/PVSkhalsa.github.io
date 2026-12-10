---
title: "Using PVS Gurbani Search with a screen reader"
slug: "using-with-talkback"
summary: "How the app is built for TalkBack: named controls, headings, one label per line, and spoken confirmation of every action."
order: 13
updated: "10 December 2026"
app_version: "26.12.5"
---

# Using PVS Gurbani Search with a screen reader

PVS Gurbani Search is designed to be used with a screen reader such as TalkBack, and the same interface works for sighted users. This article explains what the screen reader will say, so you know what to expect.

The app has no voice of its own. TalkBack reads the screen, and the app adds short spoken messages after actions so you know they worked.

## Named controls

Every button has a name:

- The three tabs are **Paath**, **Search** and **Favorites**.
- The button at the top of the main screen is **Menu**, and it becomes **Close menu** while the menu is open.
- On a reading page, the buttons are **Back** and **More options**.
- On a search result, the star button is **Add to favorites** or **Remove from favorites**, depending on the line.

Nothing is left as an unnamed icon, so you never have to guess what a control does.

## Page titles

Each page reads its title once when it opens: the app name on the main screen, the citation on a shabad page, the paath's name on a paath page, **Settings** on the Settings page and **About** on the About page. The title is plain text, so it is not announced as a button.

## Search results

Each result is one item for the screen reader. It reads:

1. the Gurmukhi line;
2. the English meaning, where there is one;
3. the citation, for example "Sri Guru Granth Sahib Ji · Ang 1166".

The star button is a separate item after the line, named **Add to favorites** or **Remove from favorites**.

Move through the list with your usual screen reader gesture. Press a line to open the shabad.

## Spoken messages

The app speaks a short message after each action, so you do not have to check the screen:

- **Searching**, then **"%d results found"** or **No results found**.
- **Added to favorites** or **Removed from favorites**.
- **Saving for offline**, then **Saved. This works without internet now.**
- **Offline copy removed**.
- **Copied**.
- **Saving to offline: 200 of 1430** while a long paath is saved.
- **Getting the Paath text: 200 of 1430** while a long paath is copied.

These messages are announced by the screen reader without moving your focus away from what you are doing.

## Settings

The four section names in Settings are headings, so you can jump between them with your screen reader's heading command.

Each choice is read with its section name, for example "Theme: Dark" or "Text size: Large". After you change a setting, the focus stays on the choice you made, and the app announces the new state.

## Sheets and menus

The menu opens in the same screen. The **More options** and Copy and Share sheets are announced by their titles: **More options**, **Which text?**, **Share** and **What to copy?**.

When a sheet closes, the focus returns to the button that opened it, so you continue from the same place.

## Moving around

- The three tabs are at the bottom of the screen and are read by name.
- The **Previous** and **Next** buttons on your own paath move one page at a time, and the app announces the new position, for example "Sri Guru Granth Sahib Ji · Ang 2. 2 of 1430".
- **Load more results** adds the next set below the current results without moving you to the top.

## What the app does not do

The app does not read the Gurbani aloud in its own voice, and it does not start speaking on its own. The text is read by your screen reader when you move to it.

## Download PVS Gurbani Search

[Download PVS Gurbani Search from Google Play](https://play.google.com/store/apps/details?id=gurshabad.awaaz)

PVS Gurbani Search is made by the PVS Khalsa team in Punjab, India.
