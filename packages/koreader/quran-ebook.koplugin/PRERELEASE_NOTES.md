# test-build · 2026-12-06

**Unofficial test build, for testing only. Every test publish replaces it.**

- built: 2026-12-06 18:54 UTC
- source: `5a1f7926f8c0194affb6109300d32d0c494b6ef1`
- books: 262
- epubcheck: not run in this build (the books are not validated)
- OPDS for KOReader: `https://zeeyado.github.io/quran-ebook/test/opds/root.xml`

### What changed in the books

45 of 262 books changed. The other 217 are the same files as were published before, and keep their version.

- 44 book(s): The Warsh books: the line under the title, "برواية ورش عن نافع", is written in the Warsh font on the cover and on the title page, with the fa and the final noon as the Warsh print writes them.
- 44 book(s): the cover picture's font file uthmanic_warsh_v21.ttf added
- 1 book(s): A book whose second text is an Arabic tafsir: the cover and the title page name the work alone ("المختصر في التفسير"), without the language's name and the English word "(tafsir)".

Official releases: see the [latest release](../../releases/latest).

# test-build-2026-07 · 2026-07-25

**Unofficial test build** — full asset set from an untagged CI run, for testing only.

- built: 2026-07-26 12:50 UTC
- source: `a2744677bc341b60a404d12eac51951d50088963`
- EPUBs: 679
- epubcheck: SKIPPED this run (unvalidated test assets)
- KOReader OPDS (test): `https://github.com/zeeyado/quran-ebook/releases/download/test-build/root.xml`

Assets are reconciled in place (the tag may point at an older commit; `source` above is authoritative).
Official releases: see [latest release](../../releases/latest).

# data-snapshot · 2026-07-20

Rolling data snapshot — the pinned upstream data CI builds from.

- entries: 11674
- refreshed: 2026-12-01 00:06 UTC
- manifest: `data/snapshot_manifest.json` (committed; `quran-ebook snapshot verify` checks the unpacked cache against it)

Not a release — do not download unless you are reproducing builds.
