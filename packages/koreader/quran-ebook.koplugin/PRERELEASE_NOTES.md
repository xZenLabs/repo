# test-build · 2026-12-06

**Unofficial test build, for testing only. Every test publish replaces it.**

- built: 2026-12-06 21:01 UTC
- source: `544d33052d0b214b795479477e64ac4125c9a31c`
- books: 262
- epubcheck: not run in this build (the books are not validated)
- OPDS for KOReader: `https://zeeyado.github.io/quran-ebook/test/opds/root.xml`

### What changed in the books

18 of 262 books changed. The other 244 are the same files as were published before, and keep their version.

- 10 book(s): the book's own settings changed
- 5 book(s): the translation Amharic, Sadiq and Sani changed
- 5 book(s): the translation Thai, King Fahad Quran Complex added
- 5 book(s): the translation Thai, King Fahad Quran Complex removed
- 5 book(s): the translation Ukrainian, Dr. Mikhailo Yaqubovic added
- 5 book(s): the translation Ukrainian, Dr. Mikhailo Yaqubovic removed
- 3 book(s): The three Arabic-only books with one ayah per block: the cover is grey, as the cover of every book of that layout, with the riwayah as its one line and the title centred. It was black and gold, with the layout's name as a second line.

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

- entries: 11902
- refreshed: 2026-12-06 20:46 UTC
- manifest: `data/snapshot_manifest.json` (committed; `quran-ebook snapshot verify` checks the unpacked cache against it)

Not a release — do not download unless you are reproducing builds.
