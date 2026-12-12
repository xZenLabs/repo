# v0.6.2 · 2026-12-12

- Restore HKOUP search filtering on Android and Kindle for newer exports. Dictionaries with no matches across all tabs stay out of the lookup results.
- Keep page prefetch aligned with the displayed page after a quick turn.

# v0.6.1 · 2026-12-12

- On Kindle, Monokakido tab and match-mode switches can reuse small match sets from the open lookup.
- When a switch leaves the same article and page intact, MDict reuses the rendered page. Both improvements use the existing browser slot.

# v0.6.0 · 2026-12-12

## Dictionary popup

- HKOUP and Monokakido search tabs now appear in KOReader’s popup header. Empty tabs are hidden, long queries are shortened, and tabs that don’t fit are available under **More**.
- Monokakido defaults to **Equals** and exposes its match modes in the header. Single results can open directly as articles, and result lists paginate in the popup.
- HKOUP topic pages respond faster to swipes and letter jumps. Tapping outside a help bubble dismisses it, and the simplified/traditional switch stays with the article.
- Pinching out on a linked article opens that article in the large popup.

## Android performance

- Tab and match-mode changes reuse matching results and rendered pages when possible. Single-result **Phrase** and **Example** previews are prepared in the background.
- MDict can preload a recently used Monokakido dictionary while KOReader is idle. Its paused preview WebView can be kept warm for up to ten minutes.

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
