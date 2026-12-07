# v0.1.2 · 2026-12-07

- Text in capitals now translates correctly. Headings like "THE NEW PRAETORIAN GUARD" or "CHAPTER NINE" used to come back as nonsense; they are now sent to the model in title case ("The New Praetorian Guard" → "Нова преторська гвардія"). Short acronyms such as FBI or NATO are left as they are. The window still shows the original text.

**Install:** unzip `ondevicetranslate.koplugin-0.1.2.zip` into KOReader's `plugins/` folder (replacing the old folder) and restart KOReader. Downloaded models are kept.

# v0.1.1 · 2026-12-06

- The result window now grows to up to 90% of the screen height when the translation is long, instead of stopping at 60% and scrolling. Short translations keep the compact window.

**Install:** unzip `ondevicetranslate.koplugin-0.1.1.zip` into KOReader's `plugins/` folder (replacing the old folder) and restart KOReader. Downloaded models are kept.

# v0.1.0 · 2026-12-06

First release.

- **Translate offline** button in the highlight menu and the dictionary popup.
- Mozilla's Firefox Translations models with a bundled [slimt](https://github.com/DavidVentura/slimt) engine. Nothing leaves the device.
- 111 language pairs to or from English. Each pair uses Mozilla's tiny model (about 20 MB); pairs that have none use the larger base model (about 38 MB).
- Download models on the device, or copy them from a computer.
- Several target languages in priority order, with a per-book override.
- 31 interface translations.
- Engine binaries for 32-bit ARM (Kindle, Kobo, PocketBook, reMarkable), 64-bit ARM Linux and x86-64 Linux. Android isn't supported yet.

Tested on a Kindle Paperwhite 5: about 0.3 s per sentence and 7–8 s per page with tiny models; the engine uses about 110 MB while it's loaded.

**Install:** unzip `ondevicetranslate.koplugin-0.1.0.zip` into KOReader's `plugins/` folder and restart KOReader.
