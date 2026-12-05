# test-build · 2026-12-05

**Unofficial test build, for testing only. Every test publish replaces it.**

- built: 2026-12-05 21:59 UTC
- source: `fac1d9e6fe1259878fef30bf9bded1d9f61d4730`
- books: 262
- epubcheck: not run in this build (the books are not validated)
- OPDS for KOReader: `https://zeeyado.github.io/quran-ebook/test/opds/root.xml`

### What changed in the books

35 of 262 books changed. The other 227 are the same files as were published before, and keep their version.

- 7 book(s): the translation Malay, Abdullah Muhammad Basmeih changed
- 7 book(s): the translation Urdu, Fatah Muhammad Jalandhari changed
- 5 book(s): the translation Dutch, Sofian S. Siregar changed
- 5 book(s): the translation Filipino, Dar Al-Salam Center changed
- 5 book(s): the translation Ukrainian, Dr. Mikhailo Yaqubovic changed
- 3 book(s): the translation English, Muhammad Asad (The Message of the Quran) changed
- 3 book(s): the translation English, Muhammad Asad (The Message of the Quran, Annotated) changed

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
