# pr26-test-d1cc67c · 2026-10-24

Test build for the fixes in #26 addressing the Kindle report in #25.

Built from commit d1cc67c03de774bd876ecce0d1f9c9c99abf5e1a. Package contents were verified against that commit. The 140 targeted integration tests passed. Confirmation on the affected Kindle is still pending.

Close KOReader, extract the ZIP, and replace only the `plugins/zotero.koplugin` folder. Keep the existing `zotero` data directory, documents, and sidecars.
