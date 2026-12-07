# test-build · 2026-12-07

**Unofficial test build, for testing only. Every test publish replaces it.**

- built: 2026-12-07 21:55 UTC
- source: `4db4e9a0caca1624635c0f70f4cfbceb9948c12c`
- books: 262
- epubcheck: not run in this build (the books are not validated)
- OPDS for KOReader: `https://zeeyado.github.io/quran-ebook/test/opds/root.xml`

### What changed in the books

5 of 262 books changed. The other 257 are the same files as were published before, and keep their version.

- 5 book(s): the translation Thai, King Fahad Quran Complex changed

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
