# v0.39.0 · 2026-12-15

Internal refactoring and renaming.

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.39.0
```


## What's Changed
* Document global highlight labels in Settings on the docs site by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1236
* Record Reading Sessions from both readers through one recorder by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1239
* Refuse the Web Reader's device id on the KOReader syncs by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1240
* Derive Readium Locators on read inside web_reader and make it a leaf module by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1241
* Compose the Readium adapter over the library adapter's public functions by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1249
* Store new highlights from both readers through one Highlight intake by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1250
* Answer 503 for a missing or unreadable stored EPUB on every reader by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1253
* Glossary caret by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1255
* Name both readers' write services Recorders and give them one vocabulary by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1264
* Name every reason a reader's report is not stored a Refusal by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1267
* Use one Placement type and store a Reading Session's Stop as a Caret by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1269
* Parse KOReader Page Views at the router and stop calling them screens by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1272
* Name every non-committing port a Store by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1275
* Name a highlight deleted on an e-reader Withheld in code by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1278
* Condense ADR-0004 to the decisions that still hold by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1281
* Review the glossary and rename code that uses its avoided terms by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1283
* Answer revive_stored_highlight_of with the matched highlight, not a batch result by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1285
* Let the domain name why a Reading Session or Page View is refused by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1287
* Judge a Reading Session too short when it is created by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1288
* Let every module hold a Placement or a Caret instead of a loose pair by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1291
* Call a Page View a Page View in the Web Reader frontend by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1292
* Keep every tag write in the use case's transaction by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1293
* Choose the dialect's insert in one place by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1296
* Fold HighlightRepository's reads into the HighlightStore by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1297
* Name the Push and how a Web Reader Reading Session grows by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1298
* Record where a request is parsed and where the domain decides by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1299
* Say Tag Group and User where code says folder and owner by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1318
* Finish the Withheld and Revive names in highlight sync by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1319
* Say Reading Session wherever the backend says bare session or sitting by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1320
* Name every chat an AI Chat Session and its open flow a discussion by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1321
* Name the Web Reader's publication session a ReadiumSession by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1322
* Let Push cover the e-reader's Flashcard Review request by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1323
* Say place and Caret where code says resolve and point by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1324
* Qualify the reading statistics fields and label Reading Time by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1326
* Use Stop, Refusal and Duplicate in descriptions, docstrings and test names by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1328
* Say Reading Position and pagesLeftInChapter in the Web Reader frontend by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1329
* Name e-reader-only types Ereader, not Device by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1325
* Name the note a Highlight carries a Highlight Note by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1327
* Name the e-reader's own book id the E-reader Book ID by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1330
* Record what a table-of-contents entry is and drop section and heading for a Chapter by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1331
* Say Flashcard in code, prompts and API text by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1332
* Name the highlight picker for the Colour and Label it picks by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1334
* Say digest where summary means a whole Chapter Digest by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1335
* Drop the word anchor from code and ADRs by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1333
* Say discussion and AI Chat Session where code says chat by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1347
* Unify the terminology of reading statistics by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1349
* Unify the terminology of reading sessions and the Web Reader by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1351
* Resume the Web Reader from the latest Reading Session and drop the stored position by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1353
* Say Reading Position and Push in the Web Reader's position code by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1354
* Unify the terminology of highlights and highlight sync by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1356
* Unify the terminology of flashcards by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1358
* Unify the terminology of EPUB upload and parsing by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1360
* Unify the terminology of Placement by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1362
* Unify the terminology of notes and tags by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1364
* Unify the terminology of digests, AI chat sessions and jobs by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1366
* Unify the terminology of semantic search and embeddings by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1368
* Rename the KOReader plugin wire names to the glossary's terms by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1370


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.38.0...v0.39.0

# v0.38.0 · 2026-12-10

## Important changes
This release focused mostly on inner refactoring so most of the changes do not directly show up on UI. Below are few changes which might apply you:

- External worker container was removed and async jobs are ran always embedded to the parent container. You may need to edit your docker compose and env variables 
- Label system was simplified. Now Crossbill supports only highlight colours instead of the colour and styles. However, you can setup default global meanings for label colors in your user settings.

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.38.0
```


## What's Changed
* Remove deprecated and constant properties from the KOReader plugin endpoints by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1127
* Drop placeable from KOReader highlight pulls and require plugin 0.18.1 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1128
* Document flashcard review on the docs site and in the README by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1129
* Store every entry of a table of contents as a chapter by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1131
* Serve a highlight's stored Locator without checking the publication index by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1132
* Run background jobs only in the app's embedded worker by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1133
* Answer user-caused conditions with 4xx instead of HTTP 500 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1134
* Derive a Reading Session's reading time from its Page Views by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1135
* Remove the Web Reader's heartbeat and drop a Page View longer than the idle gap by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1136
* Remove the Railway deploy, discovery and pepper-rotation commands by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1144
* Add ship-ticket and orchestrate-epic skills and refuse agent commits on main by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1145
* Drop ck_chapters_offsets_paired from the chapter model by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1151
* Drop bookmarks.book_id and read the book through the highlight by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1152
* Drop highlights.page everywhere by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1154
* Name the reader tests after the missing Locator by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1165
* Align bookmark docstrings with the glossary by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1166
* Share the duplicated bookmark and EPUB-refusal test helpers by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1167
* Store a missing highlight Locator as SQL NULL only by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1168
* Enforce one bookmark per highlight with a unique index by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1169
* Answer 404 when deleting a bookmark through another book by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1170
* Return inserted highlights from bulk_save with INSERT ... RETURNING by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1172
* Make a null highlight Locator mean only that the range has no single Locator by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1153
* Make the ORM models and the migrations build the same schema by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1193
* Check in CI that the ORM schema matches the migrated schema by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1171
* Run the schema drift check only when the schema can change by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1195
* Name the real use cases and errors in the bookmark route docstrings by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1197
* Say in the MCP delete_bookmark tool that a wrong-book pair fails by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1196
* Add Locator and xpoint to the glossary and capitalise Locator in frontend test names by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1198
* Rename the remaining 'unplaced highlight' wording in the reader by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1199
* Drop 29 redundant indexes that repeat a primary key or unique constraint by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1200
* Share one JSON column type that stores None as SQL NULL by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1201
* Delete through BaseRepository in one statement by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1204
* Build the frontend Docker stage on the build machine's architecture by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1205
* Bump the npm_and_yarn group across 1 directory with 2 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1084
* Bump @mui/icons-material from 9.4.0 to 9.5.0 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1006
* Bump playwright from 1.65.0 to 1.65.1 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1004
* Store ai_chat_sessions.message_history as jsonb by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1209
* Delete a tag group only for the owner of its book by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1210
* Publish only the consumer-facing part of route docstrings and correct them by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1213
* Drop the user_id indexes that lead a wider index on notes and flashcards by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1211
* Delete tags and bookmarks in one book-scoped statement by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1212
* Key an embedding by its typed foreign key alone by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1214
* Write a highlight's changes with one UPDATE ... RETURNING by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1215
* Type the Book Reflection's answers by question and NoteId by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1217
* Chain migration 112 after 111 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1218
* Chain migration 113 after 112 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1219
* Update a tag's name and tag group in one use case by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1216
* Scope highlight tagging to the book in the path and highlight saves to the owner by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1220
* Store colour and drawing style on the highlight by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1226
* Replace highlight styles with per-colour labels (#1223) by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1232
* Mark inherited labels in the book label dialog by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1233
* Retire Highlight Style in the glossary and record the label model as ADR-0005 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1235
* Add a Settings section for global highlight labels by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1234


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.37.0...v0.38.0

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
