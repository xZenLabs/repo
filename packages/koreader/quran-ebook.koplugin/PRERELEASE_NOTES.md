# test-build · 2026-12-05

**Unofficial test build, for testing only. Every test publish replaces it.**

- built: 2026-12-05 19:48 UTC
- source: `42e6804378beae57fa277f68d628fe0ffca0bf54`
- books: 262
- epubcheck: not run in this build (the books are not validated)
- OPDS for KOReader: `https://zeeyado.github.io/quran-ebook/test/opds/root.xml`

### What changed in the books

262 of 262 books changed.

- 262 book(s): Every book: the cover picture is drawn by the builder itself and is the same on every machine. To the eye it is as it was. On 35 covers a dot or an "&" in the second line now comes from the cover's own fonts, and the second line of the Arabic Al-Mukhtasar book is set in the font and at the size of the other Arabic-script covers (a font of the build machine drew these before).
- 35 book(s): the cover picture's font file NotoSans-Regular.ttf added
- 7 book(s): the cover picture's font file NotoSans-Regular.ttf removed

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
