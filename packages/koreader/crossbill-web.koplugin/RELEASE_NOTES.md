# v0.37.0 · 2026-12-06

## Data model changes
This release stands for rather large data model changes. Data model changes and new positioning system enable:
- More accurate reading session tracking for tracking completed chapters, progress etc.
- Epub parsing and location logic is simplified for future development. 

Before updating a database backup is recommended though most likely everything should go smoothly especially if you are coming from 0.36.0.

### Migration steps
1. Take backup 
2. Deploy the version and let migrations run. If deployment fails the error log should have information about problematic books, session rows etc. Resolve those as you like. Removing the book or deleting specific rows should resolve issues. Then try deploying again. That said, I did not encounter issues with my own library, so if you get any such errors, the root cause is probably invalid epub file.
3. Let background job to do back fill and offset recompute after migration.

### Minor data loss 
**Because of data model changes you will lose some minor data.**
- Old sessions do not have highlights linked to them anymore. This likely does not affect you in practice since UI has not shown highlights in recent versions anyway.
- Chapters which could not be placed inside ebook will be dropped with all their associated data. This should happen only with chapters added to the app in its truly old versions. Likely you don't have such books/chapters.

Rule of thumb is that if your data is after February 2026 you should be fine unless some of your epub files are invalid and the more lenient engine enabled upload for it.



## Docker Image
```bash
docker pull tumetsu/crossbill:v0.37.0
```


## What's Changed
* Replace Position with the Character Offset in every reader (#1068) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1081
* Drop the Position columns and require highlight offsets (#1068) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1082
* Drop the Locator source hashes and the Locator confidence (#1069) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1083
* Move the Locator port to crossbill-location and drop xpoint-cfi (#1088) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1089
* Read chapter text with crossbill-location (#1090) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1092
* Attribute a KOReader highlight to its chapter by Character Offset by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1098
* Read chapters from the publication's table of contents (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1099
* Delete validate_epub (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1100
* Read the cover with the EPUB package parser and drop ebooklib (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1101
* Read an uploaded EPUB's package from one open archive (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1103
* Give every chapter a place at upload, and refuse an EPUB that yields none (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1104
* End a chapter's xpoints where its text ends, and keep a chapter the recompute cannot place (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1105
* Require a place in the text on every chapter (#1079) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1106
* Derive Locators again in the offsets recompute (#1094) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1108
* Require the EPUB and its length on every book, and the offset on every web reading position by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1111
* Give every Reading Session without Page Views one synthetic Page View by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1117
* Read pages read and read ranges from Page Views by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1118
* KOReader sync: store a Reading Session as its Page Views by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1119
* Web Reader: remove the jump-back split, the synthetic page and the furthest-reached end by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1120
* Link a Reading Session to the highlights inside its Page Views by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1121
* Drop the range and page columns from reading_sessions by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1122
* Remove the welcome heading from the landing page by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1125


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.36.0...v0.37.0

# v0.36.0 · 2026-12-02

# Important data model changes
I am currently in midst of data model refactoring involving reading positioning system which is used to calculate and store positions of highlights, reading sessions etc. As a part of this I am cleaning out old legacy data model and tightening the data requirements.

This has some implications for you:
- Really old highlights will be deleted along with everything depending on them. This affects to the highlights made before February 2025 so I think no one except me suffers from this. 
- **You NEED to update to this version first, deploy the app and let its background process to fill the database offsets before upgrading further.**
- In theory your library might contain epub files which are invalid or broken which past code accepted. 
- Follow the migration steps below

## Migration steps
1. Take backup of your db just in case.
2. Update to this version and start the server. Check the docker container logs to see if there are any messages of deleted highlights. Logs should show you book ids which highlights were deleted. 
3. Take a note of any books reported of having bad epub etc. Remove them from your library as in the future they cannot be processed properly.

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.36.0
```


## What's Changed
* Require both xpoints on every highlight (#1072) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1077
* Compute Character Offsets with crossbill-location and backfill them in the worker (#1067) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1076
* Store each chapter's Character Offset range (#1078) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1080


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.34.0...v0.36.0

# v0.34.0 · 2026-11-30


<img width="990" height="735" alt="image" src="https://github.com/user-attachments/assets/444a09fd-0175-4876-a8cf-fbf24f39252e" />


# Improved reading progress tracking
This release adds more exact reading progress tracking with updated Koreader plugin. Plugin now tracks each page turn in your Koreader and web reader. Each chapter will get marked as read only by having >80% of its pages viewed. Additionally each page has to be viewed for some time to be counted to avoid quick skimming marking pages as read. 

The book page progress bar still reflects your current position in the book and will update if you jump back and forth in the book but read chapters persist as read.

## (Kinda) Breaking change
Because of how the chapter tracking has changed all your previous read chapters in the book view will appear as not read and either do not have circle/checkmark icon (until you sync) or have empty circle. Backfilling them from existing data would have been pain and error prone so hopefully you can deal with that. Any future read chapters will get their checkmarks as you finish the chapter.

# Flashcard review and edit tools
Big feature update is Anki style FSRS based flash card review system. While for a long time I maintained an opinion that Anki does it better (it does) I found it more practical to have the flashcard reviews in the Crossbill itself though you can still import your cards to Anki.

You can now see your unreviewed cards in the landing page and start a review or go to Flashcards page to manage your cards and review them. If you don't like your cards or don't want to review them, just click Suspend on them to pause them from your review queue.

## Koreader review
On flashcard page you can toggle new `Review due flashcards when I start reading` option on for each book. If you do so, the Koreader plugin will prompt you once in 8 hours to review your possible pending cards of the book you are reading when you open the book. Idea here is that you can create flash cards during your reading and refresh your memory of the past content using your cards. This should be nice for both manually created cards or by creating flash cards from chapter using AI button.




## Docker Image
```bash
docker pull tumetsu/crossbill:v0.34.0
```


## What's Changed
* Remove the DDD migration skill and a committed auto-memory file by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1016
* Record the Page View design in the glossary and ADR-0004 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1027
* Count characters in the position index (#1028) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1033
* Store Page Views synced from KOReader by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1034
* Open the Web Reader's session with the book by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1035
* Show Read Chapter on the Structure page by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1036
* Send Page Views from the Web Reader (#1032) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1039
* Give flashcards FSRS review state (#1011) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1040
* One flashcard dialog for create and edit by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1047
* Review flashcards carry their context and rating previews (#1042) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1046
* Review modal for due flashcards (#1043) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1048
* Find and fix suspended flashcards on the book's Flashcards page (#1044) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1049
* Show due flashcards beside the reading activity on the landing page (#1045) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1050
* Render dialog content once it has loaded, and animate its height by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1051
* Per-book switches for flashcard generation and session-start review (#1013) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1052
* Suggest chapter flashcards from the generation input (#1014, PR 1) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1054
* Serve flashcards to KOReader and take its reviews back (#1015, server) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1055
* Stack dialog metadata above its toolbar on narrow screens by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1058
* Simplify Page View ingest by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1060
* Remove the auto-generate flashcards switch by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1062


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.33.3...v0.34.0

# v0.33.3 · 2026-11-22

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.33.3
```


## What's Changed
* Combine Dependabot updates (Nov 2026, #2) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/996


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.33.2...v0.33.3

# v0.33.2 · 2026-11-08

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.33.2
```


## What's Changed
* Bump the uv group across 2 directories with 9 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/971
* Combine Dependabot updates (Nov 2026) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/983


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.33.1...v0.33.2
