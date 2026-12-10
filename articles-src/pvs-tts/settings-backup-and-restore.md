---
title: "Settings backup and restore: keep your setup safe"
slug: "settings-backup-and-restore"
summary: "Save a ZIP of your settings, restore it on a new phone, undo a restore, or keep an automatic backup in a folder you choose."
order: 29
updated: "10 December 2026"
app_version: "26.12.18"
---

# Settings backup and restore: keep your setup safe

Months of tuning, and then a new phone. A settings backup saves the work: your modes, languages, voices, speeds, dictionary, profiles and announcements in one file.

## Where it is

Open More options, then either **Back up settings** or **Restore settings**. Both open the same page, in one of its two modes, with Back and the title Settings backup and restore.

## Saving a backup

The page says: save a ZIP backup before uninstalling. It includes preferences, not recordings. The file is not encrypted, so keep it private. Choose Downloads, another shared folder, or a cloud folder, not the app's private folder.

Press **Save settings backup**. Android's file picker opens so you can choose where the file goes and what it is called. When the save finishes, a dialog titled Backup successful confirms it.

A ZIP file is a container, like a folder packed into a single file. That is why the backup is one file rather than many.

Because the file is not encrypted, treat it like a password list: keep it in a folder only you can reach, and do not email it to yourself through a shared account.

## Automatic backup

On the backup page, below the button, is a section titled **Automatic backup**.

When it is on, PVS TTS keeps one current backup file, pvs-tts-settings-auto.zip, in a folder you choose. It is rewritten by itself when your settings change and after every app update, and it restores through Restore settings like any backup. Nothing is uploaded anywhere you did not choose.

To turn it on, use the **Automatic backup** switch. If no folder has been chosen yet, the folder picker opens first. **Choose automatic backup folder** picks one; once chosen, the button becomes **Change automatic backup folder**.

A status line tells you whether automatic backup is on or off and when the last automatic backup was written, or that none has been saved yet.

There is no background service for this. The file is written while the app is already stopping, which is why it costs no battery.

## Restoring a backup

1. Open More options, Restore settings.
2. Press **Choose settings backup**.
3. A confirmation appears: restoring replaces this app's current settings with the backup you select, and does not restore Android permissions.
4. Press **Choose backup** and pick the ZIP file.

When it finishes, a dialog titled Restore successful confirms it.

Android permissions and your default text-to-speech choice are not restored. After a restore on a new phone, you still need to grant permissions again and set PVS TTS as the engine.

## Undoing a restore

Restoring is a big change, so the app keeps one step of undo. On the restore page, **Undo last restore** appears when an undo is available.

Pressing it asks for confirmation: this puts back the settings you had just before the last restore, and replaces the ones from that backup. Confirm with **Undo restore**, and the page reports "Your settings from before the last restore are back."

## Restoring during setup

The welcome screen has a **Restore settings from backup** button, so a new phone can be set up from your backup before you tick languages. After restoring, the welcome screen says your saved setup was restored, and that Android permissions and your default text-to-speech choice may still need approval.

## What is in a backup

Your app preferences: modes, language lists, per-language engine, voice, speed, pitch and volume, custom modes, profiles, announcements, text reading rules, pause choices, the pronunciation dictionary, and the automatic backup setting.

Not in a backup: any recordings, the app itself, Android permissions, and the choice of default text-to-speech engine.

## Two habits worth having

- Turn on Automatic backup once, in a folder that syncs to your cloud drive. Then you never think about it again.
- Save a manual backup before a big change, such as rebuilding your language list.

## Get the app

PVS TTS is free on Google Play: https://play.google.com/store/apps/details?id=com.pvs.tts
