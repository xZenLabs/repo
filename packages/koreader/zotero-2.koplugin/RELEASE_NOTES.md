# vJAJD1.2RC1 · 2026-05-03

  ### Added
- Added `Authors` folder to Zotero browser, listing all creators in the Zotero database
- If the Zotero database contains `Tags` and `My Publications`, the Zotero browser will also show folders for these.
- `Notes` are now linked to items in the collection and can be accessed after long-pressing on the item in the Zotero browser.

### Changed
- The internal sqlite database schema has been updated (now V2). The plugin will automatically update the db if zoero.db already exists, but you need to **manually** run **Re-analyze local items** to update the content after upgrade!

# vJAJD1.1RC1 · 2026-04-26

**Added**

- Added use of network manager when connecting to prevent connection errors and toggling automatic wifi connection
- Added automatic setting to not write annotation to pdf in files when opened using the Zotero.koplugin. This behavior can be changed in the settings dialog

**Changed**

- Removed SyncItemAnnotations method which wasn't used and also removed unused imports
- Updated debug logs so it can be easily filtered for Zotero

**Fixed**

- Fixed deletions, these now work properly both in client and server side
- Bug where highlight color in KOReader was different from the color in Zotero
- Removed sqlite json functions in queries and moved them to be processed by Lua given latest version of KOReader does not include the JSON package

Thanks to @juandiegon for making all these improvements!
