# v0.42.0 · 2026-12-27

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.42.0
```


## What's Changed
* Answer 400 for a Web Reader selection that covers no text of the book by @kadnaoui in https://github.com/Crossbill-App/crossbill-web/pull/1450
* Add stars to highlights and chapters, replacing bookmarks by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1509
* feat(i18n): add Traditional Chinese (zh-TW) translation by @alanchan-io in https://github.com/Crossbill-App/crossbill-web/pull/1508

## New Contributors
* @kadnaoui made their first contribution in https://github.com/Crossbill-App/crossbill-web/pull/1450
* @alanchan-io made their first contribution in https://github.com/Crossbill-App/crossbill-web/pull/1508

**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.41.1...v0.42.0

# v0.41.1 · 2026-12-23

## Security fix
- Fixed issue where malicious uploaded epub could run javascript in the user's browser via Readium web reader.

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.41.1
```


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.41.0...v0.41.1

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
