# v0.4.4 · 2026-11-29

- Group Monokakido search results so each tabbed lookup occupies one spot in the dictionary popup.
- Show search indexes such as Word, Phrase, and Example as native KOReader tabs. Switch panels in place, and return to the selected tab after opening a linked article.

# v0.4.3 · 2026-11-15

## Fixed

- Dictionaries with lists of pictures in boxes of a set size that load as they come into view, such as the picture lists of some Japanese dictionaries: a lookup no longer waits 1.5 seconds for pictures pages away, and later pages show their pictures instead of empty boxes.
- Newer Android WebViews: pictures without a size of their own that load as they come into view are now loaded before the entry is laid out, so their pages are no longer cut short when they arrive.
- Newer Android WebViews: pictures the WebView fetched ahead while you were reading, which could stay empty when they took long to extract, are fetched again when their page is shown.
- A tap that opens part of an entry now waits for the pictures it shows before the page is drawn.

## Install

- From 0.2.0: *Search → Settings → MDict dictionaries → Updates → Check for updates*, or wait for the automatic offer. Then restart KOReader (on Android, exit KOReader and open it again).
- From 0.1.0: unzip `mdict.koplugin-0.4.3.zip` into `koreader/plugins/`, replacing the `mdict.koplugin` folder, and restart KOReader.

# v0.4.2 · 2026-11-11

## Changed

- Kindle: entries are now laid out with the Kindle's own browser by default, so they look as their dictionary intends, with vertical text and the dictionary's scripts. The option, *Settings → MDict dictionaries → Display → Render entries with the Kindle's browser*, is no longer marked experimental; turn it off to go back to KOReader's renderer. It needs firmware 5.16 to 5.18. Kindles that cannot run the browser (other firmware, Amazon's software stopped, too little free memory) keep using KOReader's renderer without a notification; *Kindle browser check* says why. The first lookup after KOReader starts takes about 20 seconds while the browser starts. (#1)

## Fixed

- Kindle, and Android WebViews before Chromium 88: CSS rules that use `:is()`, `:where()` or `:not()` with a list now apply. These browsers dropped such rules, so some dictionaries lost much of their styling (in some Japanese dictionaries, marks were drawn far too large). The plugin writes these selectors out as the plain selectors they stand for, in a copy of the stylesheet saved with the extracted resources. Rules that need `:has()` still do not apply on the Kindle.

## Install

- From 0.2.0: *Search → Settings → MDict dictionaries → Updates → Check for updates*, or wait for the automatic offer. Then restart KOReader (on Android, exit KOReader and open it again).
- From 0.1.0: unzip `mdict.koplugin-0.4.2.zip` into `koreader/plugins/`, replacing the `mdict.koplugin` folder, and restart KOReader.

# v0.4.1 · 2026-11-11

## Fixed

- **E-ink mode keeps the backgrounds that carry something.** E-ink mode drew all text black and removed every background, so a caption drawn on a coloured tab over its box's border showed the border running through its text, and reversed labels (white numbers or headings on a dark background) turned into plain text. Now a dark background turns black under white text, and an opaque light one turns white, so it still covers what it covered. See-through tints go as before. Pages without such backgrounds look exactly as before.
- **No more page for a line or two at the end of an entry.** An entry that ends with space below its last lines (a margin meant for a desktop window) could have its last lines moved to a page of their own, to make room for that space. The space after an entry's last lines is now dropped where nothing is drawn around it.
- **Pronunciation buttons sit where the dictionary puts them.** Entries' `sound://` links were renamed for KOReader, so a dictionary's own rules for its sound links (`a[href^="sound://"]`) no longer applied, and a play button the dictionary aligns with its text sat below the line. The links now stay `sound://` and play as before.
- Parts of a line with a black (or yellow) background could lose it when the layout split the line around blocks. Such colours were taken for "no background".
- A dictionary's prebuilt `.koidx` index is checked again when a volume is replaced by a new copy of the same size. Some devices keep reporting the old file's date after a copy, and the plugin could then trust its earlier check of the old file without checking the index again. Each check now also records the volume's key count and key-section length and the index's header checksum, and holds only while they still match.

## For dictionary makers

`koidx-0.4.1.zip` holds the same `koidx.py` as 0.4.0.

## Install

- From 0.2.0: *Search → Settings → MDict dictionaries → Updates → Check for updates*, or wait for the automatic offer. Then restart KOReader (on Android, exit KOReader and open it again).
- From 0.1.0: unzip `mdict.koplugin-0.4.1.zip` into `koreader/plugins/`, replacing the `mdict.koplugin` folder, and restart KOReader.

# v0.4.0 · 2026-11-10

## New: dictionaries can come with their index

Most MDict files keep their keys in MdxBuilder's order, which other apps rely on, so the plugin builds its own index for each large dictionary the first time it is used. On a slow e-reader that takes from seconds to over a minute per dictionary, and the dictionary answers "being indexed" meanwhile. With 39 large Japanese and English dictionaries on a Clear7 it was about 6 minutes after every copy.

A dictionary can now come with that index prebuilt, as a `.koidx` file next to each volume (`Name.mdx.koidx`, `Name.mdd.koidx`, …). Copy it along with the dictionary and nothing is built on the device: the plugin checks that the file belongs to the volume beside it (key count, the CRC-32 of the volume's key section and a few sampled keys) and uses it at once. The rest of the file is checked once in the background. A `.koidx` that does not fit, for example one left from an older copy of the dictionary, is ignored and the plugin builds its index as before, so a wrong file is never worse than none. *Index status* shows which dictionaries came with an index, or why one was not used.

On the Clear7 with those 39 dictionaries (98 files), checking every index took about a minute and a half in the background, instead of an estimated 10 minutes of building.

## For dictionary makers

`koidx-0.4.0.zip` holds `koidx.py`, which builds `.koidx` files on a computer (Python 3.8 or later, nothing to install). It reads only each volume's header and key section, and writes exactly the index the plugin would build. Your MDict files are not changed, so other apps are not affected.

    python3 koidx/koidx.py build Name.mdx Name.mdd Name.1.mdd
    python3 koidx/koidx.py check Name.mdx

See *Dictionary exporters* in the README for details.

## Fixed

- After a dictionary's `.mdd` files were replaced with a newer copy, entries could still use stylesheets, fonts and images taken from the old files until *Clear extracted resources* was used. They are now taken again from the new files.

## Install

- From 0.2.0: *Search → Settings → MDict dictionaries → Updates → Check for updates*, or wait for the automatic offer. Then restart KOReader (on Android, exit KOReader and open it again).
- From 0.1.0: unzip `mdict.koplugin-0.4.0.zip` into `koreader/plugins/`, replacing the `mdict.koplugin` folder, and restart KOReader.
