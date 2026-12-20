# vJA1.0RC3 · 2025-01-05

### Added
- Add custom metadata to downloaded Zotero items, so that it shows up correctly in the KO reader file browser: title, authors, abstract (as book description) and tags (as keywords).
- In Zotero browser a long-press now shows a page listing 
	- the available bibliographic data for the item (type, journal, year, pages, etc)
	- Abstract and tags
	- List of attachments
- Option the scan the local storage to make sure the database knows about all the downloaded files	

### Changed
- Allow 'multi-line' entries in the Zotero browser. Looks a bit ugly with different entries having a different font sizes, but can often see the complete title...
- Library info now also displays the library name

### Fixed 
- Stop non-pdf attachments being re-downloaded
- Ignore annotations without a 'drawer' when syncing
- Use the color defined in Zotero when adding them as KO reader annotations (so far always used default, i.e. yellow)

# vJA1.0RC2 · 2024-12-09

Release candidate for the Zotero plugin for KOReader which can sync annotations on pdf files: it will attach annotations stored in Zotero to pdf files and also upload new annotations created in KOReader (see Readme.md for more details and limitations).
