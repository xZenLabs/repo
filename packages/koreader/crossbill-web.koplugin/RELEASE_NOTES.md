# v0.43.0 · 2026-12-30

## Docker Image
```bash
docker pull tumetsu/crossbill:v0.43.0
```


## What's Changed
* Bump the dev-tooling group with 7 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1510
* Bump the production-patches group with 3 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1511
* Bump the production-patches group in /backend with 3 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1514
* Bump orval from 8.54.0 to 8.55.0 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1513
* Show the due count beside the next flashcard by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1516
* Rate books from ½ to 5 stars by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1519
* Fix faint text, uppercase tabs and reduced motion by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1539
* Name the color dot and give it an edge by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1540
* Make keyboard focus visible in the app bar by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1541
* Bump pydantic-ai from 2.83.0 to 2.84.0 in /backend in the production-minors group by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1515
* Bump the production-minors group across 1 directory with 2 updates by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1512
* Improve the landing page's accessibility and layout by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1542
* Show due flashcards as a stack of covers under Waiting for you by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1543
* Bump minimatch from 11.0.10 to 11.0.31 by @dependabot[bot] in https://github.com/Crossbill-App/crossbill-web/pull/1544
* Show the keyboard shortcuts of a Review by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1546
* Make the clear button visible in the app bar search by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1545
* Keep highlights and notes in the landing page feed to a readable width by @Tumetsu in https://github.com/Crossbill-App/crossbill-web/pull/1547


**Full Changelog**: https://github.com/Crossbill-App/crossbill-web/compare/v0.42.0...v0.43.0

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
