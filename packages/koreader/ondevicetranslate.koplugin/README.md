# Offline translation for KOReader

Translate selected text **on your e-reader, without internet**. The plugin runs Mozilla's open
[Firefox Translations](https://github.com/mozilla/translations) models (the ones Firefox uses for
private, on-device page translation) with a small bundled engine,
[slimt](https://github.com/DavidVentura/slimt).

Nothing you translate leaves the device. The only way text goes online is the **Google (online)** button
in the result window, and only when you tap it.

## Features

- **Translate offline** button in the highlight menu, and in the dictionary popup on KOReader
  versions that support plugin dictionary buttons.
- 111 language pairs, all to or from English (Ukrainian, Russian, Spanish, German, French,
  Polish, Czech, Turkish, Hindi, …). The plugin uses Mozilla's "tiny" model for a pair (about
  20 MB) and, where there is none, its larger "base" model (about 38 MB, slower).
- **Larger models (better, slower)** in the plugin menu uses the base model for the 22 pairs that
  have both sizes. Translations are better, but each sentence takes about twice as long and needs
  about twice the memory. Models you already have are offered for download again in the new size,
  after a check that there is enough free space.
- The language picker shows, for every language, whether its models are installed (✓) or how much
  they download, sorted in the alphabet of KOReader's interface language.
- Several target languages in order of priority: a Spanish book goes to English when there is no
  Spanish → Ukrainian model.
- One model per translation. Pairs without English (Spanish → Ukrainian, say) aren't offered:
  chaining two models through English needs more memory than a 512 MB e-reader has free.
- Download models on the device, or on a computer if the e-reader has no Wi-Fi.
- The translation engine starts on the first translation and stays loaded, so later sentences are
  quick. It stops when the device sleeps or after 5 idle minutes, to give the memory back.

## Install

1. Download `ondevicetranslate.koplugin-<version>.zip` from
   [Releases](https://github.com/asxelot/ondevicetranslate.koplugin/releases).
2. Unzip it into KOReader's `plugins/` folder, so you get `plugins/ondevicetranslate.koplugin/`.
   - Kindle: `koreader/plugins/`
   - Kobo: `.adds/koreader/plugins/`
   - PocketBook: `applications/koreader/plugins/`
3. Restart KOReader.

## Get a model

**On the device:** open a book, then **Tools → Offline translation → Download models → From English →
English → Ukrainian** (for example).

**From a computer:** you need Python 3.

```sh
python3 tools/fetch-model.py --list           # show the available pairs
python3 tools/fetch-model.py en-uk --out .    # creates ./en-uk/
```

Copy the `en-uk` folder into `<KOReader folder>/ondevicetranslate/models/` on the e-reader. The exact
path is shown in **Tools → Offline translation → Install from a computer**.

## Use

Select text, then tap **Translate offline**; it is also in the dictionary popup of a long-pressed
word. The translation opens in a small window next to the selection, with the original in grey
under it; drag the window if it covers something, tap outside it to close it.

The source language comes from the book's metadata. **Translate to** in the plugin menu is a list
of target languages in order of priority, by default KOReader's translator language and then
English. Each translation goes to the first language in the list that has a model for the book's
language, so with "Ukrainian, English" an English book is translated into Ukrainian and a Spanish
book into English. If that model isn't downloaded yet, the plugin offers to download it rather
than falling back to a lower language. Tap a language in the list to move it up or down or to
remove it; **Add language…** adds one. **Languages…** in the result window sets the source and
target for the current book only. The language lists show installed languages (✓) first,
then the others with their download size; languages that can't be translated with the other side
are greyed out.

### With other plugins

Tested with each of these interface plugins installed: SimpleUI 3.1.1, Bookshelf 6.7.0, Zen UI
4.4.1, Project: Title 3.8.3, Bookends 5.31.0 and Menu customizer 2.0.2. With every one of them, a
long-press on a word and a selected phrase both reach **Translate offline**.

**Zen UI** hides buttons from plugins it doesn't know. Turn on **Show other items** in its
Highlight / Lookup settings, and **Translate offline** appears under **More** in the selection
menu and in the dictionary popup.

## Languages of the plugin

The menus and messages follow KOReader's interface language. The plugin ships translations for
32 languages: Belarusian, Bengali, Catalan, Chinese (Simplified and Traditional), Croatian, Czech,
Danish, Finnish, Greek, Hebrew, Hindi, Hungarian, Indonesian, Japanese, Kannada, Korean, Latvian,
Lithuanian, Malay, Norwegian (Bokmål and Nynorsk), Persian, Romanian, Russian, Serbian, Slovak,
Slovenian, Swedish, Turkish, Ukrainian and Vietnamese. Any other language shows English.

The translations were machine-made, so corrections from native speakers are welcome: edit
`ondevicetranslate.koplugin/l10n/<language>.po`. To add a language, copy
`l10n/ondevicetranslate.pot` to `l10n/<KOReader locale>.po` (for example `de.po` or `pt_BR.po`)
and fill in the `msgstr` lines. After changing strings in the code, run `tools/update-pot.sh`.

## Supported devices

The plugin ships static Linux engine binaries:

| Folder | Devices |
|---|---|
| `bin/arm` | Kindle, Kobo, PocketBook, reMarkable 1/2, and other 32-bit ARM devices |
| `bin/arm64` | 64-bit ARM Linux devices |
| `bin/x64` | Desktop Linux (the KOReader emulator) |

Android isn't supported yet.

**Measured on a Kindle Paperwhite 5** (2× Cortex-A53, 512 MB RAM), English → Ukrainian tiny model:

| | |
|---|---|
| Download and install one model on the device | about 17 s |
| First translation (loads the model) | about 2–3 s, plus the sentence |
| Each further sentence | about 0.25 s |
| Memory used by the engine | about 85 MB |

A base model (Spanish, German, French, …) takes about 4 s to load, about 0.8 s per sentence and
about 120–135 MB of memory on the same Kindle.

Before it starts the engine, the plugin checks free memory and asks first if it looks too low.

## Limitations

- **Quality:** tiny models are small. They're good for understanding a sentence, not for polished
  translation. Ambiguous words can come out wrong; "ball" (a dance) became "м'яч" (a football) in
  our tests. **Larger models** in the plugin menu helps where a pair has a base model.
- **Coverage:** English → Japanese, Korean and Chinese, and Traditional Chinese, use models with
  two vocabularies, which the engine doesn't load yet. Japanese, Korean and Chinese → English work.
- **Preview pairs:** pairs marked "preview" aren't marked as released in Mozilla's model list.
  English → Ukrainian is one of them. They worked in our tests, but quality is less vetted.
- **Line breaks:** a multi-paragraph selection is translated as one block.

## Build from source

You need Docker. The engine is built and tested in a Debian container.

```sh
engine/build.sh arm && engine/smoke.sh arm      # also arm64, x64
tools/test.sh                                   # Lua unit tests (busted), incl. translation checks
tools/lint.sh                                   # luacheck with KOReader's rules
tools/package.sh 0.1.0                          # release zip in dist/
```

`engine/build.sh` checks out slimt at a pinned commit and applies `engine/patches/`:
- **armv7 NEON fixes:** fallbacks for two instructions that only exist on 64-bit ARM.
- **Server mode:** load the model once, then answer one request per line.

## Licences

- **Plugin code:** AGPL-3.0, like KOReader. See `LICENSE`.
- **Engine binaries:** GPL-2.0. The source is DavidVentura/slimt @ `fdc0f98` plus `engine/patches/`;
  see `ondevicetranslate.koplugin/LICENSE-engine`.
- **Models:** downloaded from Mozilla's public model storage. Mozilla's model repository is
  MPL-2.0. We found no separate licence statement for the model weights themselves.
