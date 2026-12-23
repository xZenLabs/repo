# v0.41.0 · 2026-12-23

## New features
- AI chat lets user to create flash cards and notes from chat by asking the assistant
- Discuss about chapter digest questions with the assistant via new button
- Search and filtering controls in the library page
- Improvements on flash card generation

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.41.0
```


## What's Changed
* Switch analytics on for an instance and let a User grant Analytics Consent by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1389
* Record Analytics Events, starting with page views by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1391
* Document analytics on the docs site by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1392
* Record the feature events: digests, AI Chat Sessions, the Note editor and Flashcard review by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1393
* Break the import cycle between src.core and the identity package by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1395
* Resolve route dependencies from the container of the app serving them by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1397
* Upgrade pydantic-ai to 2.83 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1398
* Ask for each Chapter Digest key point as its own item by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1399
* Store Chapter Digest questions in their own table, keep answered ones on regeneration, and address them by id by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1412
* Show on each chapter row whether its digest questions are answered by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1417
* Discuss an answered Chapter Digest question in an AI Chat Session by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1418
* Start an AI Chat Session once per open of its dialog by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1422
* Share one clamp-and-expand between the book description and the answered question bubble by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1423
* Let useCommitOnBlur own the whole save cycle by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1424
* Drive every autosave indicator through saveStatus.track by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1426
* Clamp note, flashcard and chapter gist text with clampToLines by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1428
* Edit a Flashcard Suggestion before saving it by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1435
* Smooth out covers, the activity grid, related cards and the book description by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1436
* Suggest flashcards in a discussion with the assistant by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1437
* Let the assistant read the chapter's highlights, notes and flashcards by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1438
* Draft notes from a discussion with the assistant by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1439
* Give the quiz the assistant's drafting tools by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1440
* Delete the flaky test of a replaced blooming square by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1451
* Fill in the question total in the quiz prompts by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1452
* Show a failed message's error above the chat input by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1453
* Give discussions and the quiz their own rules on offering by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1454
* Pass the chat tools their chapter and user, and keep them with their instructions by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1455
* Tell the model a quiz's question count from one place by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1459
* Delete the flaky test of extending a passage across a page turn by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1460
* Name the chat's send button and keep focus in the message input by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1461
* Turn on prompt caching for AI Chat Sessions by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1463
* Cache the chapter between the two flashcard suggestion requests by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1465
* Ship the bundled fonts' licenses with the frontend build by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1466
* Relicense project under AGPL-3.0 by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1059
* Delete the flaky sign-in analytics test by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1468
* Merge Dependabot's patch and dev tooling updates once CI passes by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1467
* Stop dead book frames at the frameLoaded boundary by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1469
* Bump the production-patches group in /backend with 6 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1471
* Bump the production-patches group with 2 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1476
* Read the recent books from an index instead of sorting the library by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1486
* Let import-linter check application/identity by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1489
* Split test_locator_ingest.py by what it holds by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1491
* Share one Page View builder across the Reading Session tests by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1492
* Withhold highlights through the domain entity by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1493
* Group minor runtime updates and fix the dev tooling updates by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1490
* Bump the production-minors group in /backend with 5 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1495
* Bump tzdata from 2025.3 to 2026.6 in /backend by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1474
* Bump structlog from 25.5.0 to 26.1.0 in /backend by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1472
* Bump the npm_and_yarn group across 1 directory with 2 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1488
* Bump the production-minors group with 6 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1497
* Bump parse5 and hast-util-raw by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1496
* Update uvicorn[standard] requirement from <0.57.0,>=0.44.0 to >=0.44.0,<0.59.0 in /backend by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1475
* Bump sentry-sdk from 2.67.1 to 3.1.0 in /backend by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1479
* Bump orval from 8.52.0 to 8.54.0 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1411
* Bump motion from 14.7.1 to 15.0.3 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1403
* Steady the activity grid test and skip TypeScript 7 in Dependabot by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1498
* Bump @mui/x-date-pickers from 9.19.0 to 9.20.0 in the production-minors group by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1499
* Bump jscpd from 5.4.3 to 5.4.4 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1500
* Delete the flaky test of adding a note to a highlight in the reader by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1501
* Look up a Web Reader selection's stored highlight once by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1502
* Load only what a domain tag carries by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1503
* Answer a new Web Reader highlight with its Locator by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1504
* Filter the library by reading stage and sort it by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1505


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.40.0...v0.41.0

# v0.40.0 · 2026-12-20

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.40.0
```


## What's Changed
* Review the glossary and guard its terms against drift by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1371
* Celebrate a finished flashcard review and smooth the steps between flashcards by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1372
* Celebrate a finished book and lead on to its reflection by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1376
* Let the crossbill wait on empty pages, and hide search there by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1377
* Fade out flashcard suggestions and ease the landing page into place by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1378
* Suggest a chapter's term and idea flashcards in two requests by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1379
* Update dependencies from the open Dependabot PRs by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1380
* Bloom in the days read since the activity grid was last seen by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1381
* Bump jscpd from 5.3.2 to 5.4.3 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1002
* Bump @types/lodash from 4.17.25 to 4.17.28 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1346


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.39.0...v0.40.0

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
