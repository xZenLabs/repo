# v0.5.2 · 2026-12-07

Long dictionary articles open faster on Android and in the Kindle browser renderer. The shared pager checks the last column for content in place, avoiding extra layout work when counting pages.

Verified on Hanvon and iFlyTek, and in a single-slot Chromium 75 harness for Kindle. The tests preserved page counts, anchor positions, and sampled page output.

# v0.5.1 · 2026-12-06

## Performance

- Android and Kindle check Monokakido’s Equals results using only the word forms needed for the query. A dictionary still qualifies if any eligible tab has an Equals match. Existing exports work without changes.
- Multipage MDX articles prepare the next page earlier on Android and on Kindle after a page turn.
- Android starts preparing the next search result sooner during rapid dictionary switching.

## Installation

Unzip `mdict.koplugin-0.5.1.zip` into `koreader/plugins/` and restart KOReader. The `koidx` archive is for dictionary makers. The FFmpeg archive contains the source for the bundled Kindle audio decoder.

# v0.5.0 · 2026-12-06

## Dictionary lookup

- Search supported HKOUP and Monokakido dictionaries from KOReader’s native lookup field, including phrases with no MDX key. Each dictionary contributes one results page. Monokakido checks Equals across all tabs, so an Example-only hit can keep a dictionary in the list.
- Move between result tabs, jump by letter in HKOUP, and choose a match mode such as Pattern in Monokakido. A single unanchored match opens inline. Links to examples open the article at the matching section.
- Preserve the selected tab and scroll position after opening an article or switching dictionaries. Inline articles respect HKOUP’s Simplified and Traditional Chinese settings and Monokakido’s horizontal and vertical writing settings.

## Android and Kindle

- Speed up phrase lookup by grouping search-index requests. Android also keeps recent search results ready when switching dictionaries.
- Play dictionary pronunciations on supported Kindle firmware through its audio mixer. Android continues to use its system player.

Install `mdict.koplugin-0.5.0.zip` by extracting the `mdict.koplugin` folder to `koreader/plugins/`, then restart KOReader. Existing installations can use the plugin’s updater. The release also includes the `koidx` tool for dictionary makers and the corresponding FFmpeg source for the Kindle audio decoder.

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
