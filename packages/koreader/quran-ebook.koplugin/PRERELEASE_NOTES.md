# test-build · 2026-12-01

**Unofficial test build** — full asset set from an untagged CI run, for testing only.

- built: 2026-12-01 00:57 UTC
- source: `afc0442ec5df21531a640185a51c86903f75f3d5`
- EPUBs: 263
- epubcheck: passed
- KOReader OPDS (test): `https://zeeyado.github.io/quran-ebook/test/opds/root.xml`

Assets are reconciled in place (the tag may point at an older commit; `source` above is authoritative).
Official releases: see [latest release](../../releases/latest).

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
