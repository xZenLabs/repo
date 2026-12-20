# Customisable Sleep Screen — Live Export

A fork of [pxlflux/customisablesleepscreen.koplugin](https://github.com/pxlflux/customisablesleepscreen.koplugin)
that refreshes the exported sleep-screen image **as you read**, and writes it in a
way that e-ink standby/screensaver apps — notably **Bigme** — actually pick up.
The result is a live, always-current cover/stats image on the lock screen of
Android e-ink devices, without having to close the book or wait for the device to
sleep.

<img width="1672" height="941" alt="Customisable" src="https://github.com/user-attachments/assets/9db2205c-e747-4c54-8002-7e31aba9f664" />

Everything from the original plugin is preserved. This fork only adds to it.

## Why this fork

Upstream can export the sleep screen to an image for use with an Android/e-ink
screensaver, but it writes that image **only when a book is closed**. On Android
e-ink devices — especially Bigme's HiBreak and similar — that causes two problems:

1. **It's stale.** The exported image reflects wherever you were when you last
   closed the book, not your current page. Read for an hour and the lock screen
   still shows the old frame.
2. **The device won't refresh it.** Bigme's standby/screensaver app caches the
   image and only re-reads the file when the file's *contents* change on disk.
   Writing via a rename (swapping the file underneath) leaves that cache pointing
   at the old data, so even a fresh export frequently never shows up.

This fork fixes both: it updates the image continuously while you read, and it
writes the file using a staging-then-copy method that reliably triggers the
Bigme screensaver to reload.

## What's new in this fork

- **Live export while reading.** The image updates continuously, not just on book
  close. Choose how often under *Export → Update frequency*:
  - **Every page turn** (debounced) — freshest
  - **Every 1% of progress** — lighter on long books
  - **Every X minutes** — tap the option to set an interval, 1–30 (default 5)

  Opening, closing, and sleeping always force a write as well.
- **Bigme-safe writes (staging + copy).** Each frame is encoded to an internal
  staging file, then its bytes are copied over the target. This plain in-place
  content overwrite is what Bigme's standby app detects — fixing the "image never
  updates until I close the app" behaviour. Output is JPEG.
- **Flexible export target.** The export path can be a folder (writes
  `screensaver.jpg` inside it) or a full file path (e.g. `/sdcard/Cover.jpg`) so
  the image can land exactly where your device's screensaver already looks.
- **Auto fill colour from cover.** Automatically picks a black or white background
  behind a non-stretched cover based on how dark the cover is (dark cover → black,
  light → white), with an adjustable darkness threshold. Ported from
  [coverprogress](https://github.com/joemk88/koreader-coverprogress).
- **Vertical cover alignment.** Cover alignment now covers both axes —
  Left / Centre / Right and Top / Centre / Bottom — useful for framing a cover on
  tall, phone-shaped screens.
- **Defaults tuned for e-ink phones.** Export on by default, cover stretch off,
  auto fill on.

## Compatibility note (Bigme / Android e-ink)

The live export + copy mechanism is aimed at Android e-ink devices whose own
standby app displays a user image; it is confirmed useful on Bigme devices
(e.g. HiBreak). Point your device's screensaver/standby image at the exported
file, or set the export path directly to that file.

On Kobo / Kindle the plugin draws the sleep screen natively, so the export path
isn't needed there and the base plugin's compatibility applies unchanged.

## Phone presets

Four presets tuned for tall, phone-shaped e-ink screens such as the **Bigme
HiBreak** — cover-forward layouts with a compact info strip, using this fork's
cover vertical alignment and auto fill colour. 

<img width="1430" height="663" alt="Presets" src="https://github.com/user-attachments/assets/ceb73df5-b395-4219-be69-67bb9fc69510" />


- **Phone BW - Minimal Droid** — monochrome, light background, cover aligned to top
- **Phone BW - Minimal Droid 2** — monochrome, dark background, cover centered
- **Phone Colour - Comic** — playful comic-book style, cover aligned to bottom, blank space can be used for clock display
- **Phone Colour - Catppucin** — soft colour palette, for colour panels, cover aligned to top 


Load any from the plugin's **Presets** menu, then tweak from there.

## Installation

This is a drop-in replacement for the original plugin.

1. Remove any existing `customisablesleepscreen.koplugin` from your KOReader
   `/plugins` folder.
2. Download this repo (Code → Download ZIP, or a release) and place the
   `customisablesleepscreen.koplugin` folder into `/plugins`.
3. Restart KOReader and enable it under
   *Settings → Screen → Customisable Sleep Screen*.
4. Set *Export → Set export folder* (or a full file path), pick an
   *Update frequency*, and point your device's standby screensaver at the
   exported image.

## Base plugin features

All of the original functionality is intact — reading stats, chapter/goal
progress, highlights and custom messages, 10 built-in presets, light/dark/mono
modes, cover / folder / solid / transparent backgrounds, icon sets, wallpapers,
per-section layout control, and 13 languages. See the
[upstream README](https://github.com/pxlflux/customisablesleepscreen.koplugin)
for the full list and documentation.

## Credit & licence

This is a fork of **Customisable Sleep Screen** by **pxlflux** — the base plugin,
its presets, icons, fonts and translations are their work. Please star and support
the [upstream project](https://github.com/pxlflux/customisablesleepscreen.koplugin).

Licensed under **AGPL-3.0**, the same as upstream. The original `LICENSE` and all
attribution are retained; the changes made in this fork are described above.

The auto-fill logic is adapted from my
[coverprogress](https://github.com/joemk88/koreader-coverprogress) plugin.
