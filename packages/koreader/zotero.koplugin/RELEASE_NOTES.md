# v1.0.1 · 2026-11-15

## What's Changed
* Address rough edges from the Kindle field report by @firilisinof in https://github.com/firilisinof/zotero.koplugin/pull/26


**Full Changelog**: https://github.com/firilisinof/zotero.koplugin/compare/v1.0.0...v1.0.1

# v1.0.0 · 2026-10-16

Zotero for KOReader v1.0.0 brings personal and group library browsing, local search, PDF/EPUB downloads through Zotero storage or personal WebDAV, offline reading, collection downloads, notes, tag filtering, sorting and background metadata sync.

Highlight synchronization and reading-position sharing are available as separate opt-in features. Metadata sync handles permanent deletions and retries inconsistent library snapshots without advancing the saved cursor.

## Install or upgrade

Download **zotero.koplugin.zip** below and extract it into `<KOReader>/plugins/`. Close KOReader before replacing an existing plugin folder, preserve `<KOReader>/zotero` and document sidecars, then restart. The automatically generated source archives are not the installable plugin package.

## Compatibility and limitations

The recorded interoperability tests used KOReader desktop emulator `v2026.07.2-130-g92bf75f03` and Zotero 10.0.1. A minimum supported KOReader version has not been established.

Highlight sync supports text highlights and underlines, PDF ranges spanning one or two consecutive pages, and exact EPUB ranges within one spine entry. Unsupported annotations are preserved and unsupported locations are reported rather than approximated. Group downloads require Zotero storage; WebDAV is personal-library only. See the README for permissions, compatibility requirements and the full limitations list.

## Validation

- 410 integration tests across 22 suites and 12 standalone unit tests passed for the release's runtime code.
- Lua syntax and package checks passed; all 43 packaged files match the source.
- Regression tests detect the previous deletion and pagination bugs.

ZIP SHA-256: `f528ab190f9ed0544bd9af7e71b0f1b878192a725f567f6904854147a9f28eba`
