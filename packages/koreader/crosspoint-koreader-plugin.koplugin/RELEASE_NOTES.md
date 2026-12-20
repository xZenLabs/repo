# v0.2.15 · 2026-12-20

Install by extracting crosspoint-koreader.zip into KOReader's plugins folder and restarting KOReader. The plugin is now named **CrossPoint Sync**, with **Last sync result** in its menu. Existing account settings are preserved.

Fixes sync failing on old Kindles such as the Kindle Keyboard with "undefined symbol: mkstemps" (crosspoint-reader/crosspoint-koreader-plugin#2). The sync progress file is now written without mkstemps, which those devices lack. Confirmed working on a Kindle by a user. Thanks to @eszter007.

Large reading histories now upload (crosspoint-reader/crosspoint-sync#176). Each book's history used to go up in one request with a 30-second timeout; a large book on a slow device, network or server timed out, and that first failure stopped the whole run with "0 books synced". History now goes up in batches of 1,000 records, each with a 60-second timeout. A book that fails is listed in **Last sync result** and the sync moves on to the next book; three failures in a row stop the run, because then every book would fail. A sync is now stopped only after five minutes with nothing acknowledged, instead of five minutes in total, so a long upload that keeps going can finish. Retrying resends the whole book and the server ignores records it already has. Works with every supported server version.

Adds **CrossPoint: sync all reading history** to KOReader's action list, under **General**, so a gesture or a profile can start a full sync (crosspoint-reader/crosspoint-sync#101). When everything was sent, "Reading history synced." shows for 3 seconds; errors, failed and skipped books still show the full result. Starting a sync while one is running now says so instead of doing nothing, and a new sync message replaces the previous one instead of stacking. Thanks to @eszter007.

Carries KOReader's **Finished** status over to CrossPoint Sync (#180). Books you mark Finished in KOReader are now marked Finished on the server, dated by the day KOReader saved the mark, instead of staying Paused or Reading. Automatic syncs send the open book's mark; **Sync all reading history now** sends the marks of every book in KOReader's history. A status you set in the app after that day, or a re-read synced since, takes precedence. Books without a status are not resent after updating the plugin. Finished status needs a CrossPoint Sync server newer than v0.4.0; older servers ignore it and the rest of the sync works as before. Finishes are not passed on to Hardcover or other linked services.

Fixes "Book file is missing" errors filling the **Sync all highlights and bookmarks** result (#130). Books that are still in KOReader's reading history but have been deleted from the device are now skipped without being reported. Unreadable, legacy or incomplete metadata is still listed.

Fixes "Saved metadata is missing" errors in the same result (#130). Books still on the device that KOReader has no saved metadata for, for example after their book settings were reset, have no saved highlights or bookmarks and are now skipped without being reported.

Fixes "Could not create a sync result file" on some Android devices (#125), where Setup and Sync now failed before any network request. If the private result file cannot be reserved in KOReader's settings directory, the plugin now falls back to a plain file create there, then to KOReader's data directory. If every attempt fails, the message now includes the error number and reason for each directory. The cause of the original failure on the reporting Xiaomi/MIUI device is not yet known; the reporter confirmed an equivalent fallback let a full sync complete, and this exact build has not been verified on that device.

Adds **Sync all highlights and bookmarks**: background upload of saved annotations from books in KOReader's retained reading history, without opening each document or requiring Reading statistics. Uses live annotations for the open book and saved page numbers for other books. Unreadable, legacy or incomplete metadata is skipped and reported. Saved files are read-only; the backfill never infers deletions, and acknowledged unchanged annotations are not resent on retry.

Sync results now show annotation books checked and acknowledged changes instead of claiming available annotations synced when none were inspected. Books removed from KOReader's reading history are outside the scan. Legacy annotation files require opening once in a current KOReader version to migrate.

Fixes missing TLS Server Name Indication (SNI) in Turbo's LuaSocket backend. The plugin now supplies the hostname before the TLS handshake, allowing reverse proxies to select the correct certificate. Reproduced the previous code -5 / 10-second connect timeout against an SNI-required local TLS server; the patched transport reached HTTP authentication with 100-byte, 100 KB and 500 KB requests. Certificate-chain verification stays enabled, and private CAs must still be added to cacert.pem. This addresses a possible cause of discussion #102; the reporter's device and network have not been verified.

Skips books with existing history-import conflicts (HTTP 409) and continues syncing the rest of the library. Last sync result lists skipped books. Automatic sync does not show a failure popup for these conflicts. Existing history is preserved; skipped books are not marked uploaded and can retry later. No re-import is required to sync other books. Progress and available annotations continue independently.

Retains the 0.2.6 transport fix. Fixes the HTTP 400 caused by Turbo appending four extra CRLF bytes beyond the declared Content-Length. The plugin now sends exactly the declared body length, preserving the payload and its own trailing newlines.

Reproduced with the real Turbo 2.1.5 / LuaSocket / LuaSec stack: 100 KB and 500 KB requests returned a proxy-level 400 before the framing fix. With the fix, 100-byte, 100 KB and 500 KB synthetic unauthenticated requests all reached the application's JSON 401 response. No credentials or reader data were sent. This verifies hosted transport/framing. Separate authenticated imports of 100, 1,000 and 5,000 synthetic page records passed against an ephemeral local server. A full sync on a physical KOReader device still needs verification.

Retains the 0.2.5 partial-write retries and background-process uploads. TLS settings and server data are unchanged.

Connection error codes and messages remain available under **CrossPoint Sync → Last sync result**.

Includes the 0.2.3 checkpoint compatibility fix and the CrossPoint Sync rename.

After one-time setup, reading statistics, highlights, notes and bookmarks upload automatically after successful Progress sync to the same CrossPoint server and account. Manual full-history sync is also available.

Automatic annotations upload from the open book, including edits and deletions. Use the new backfill action for saved books. Annotation sync is upload-only; downloading annotations into KOReader and firmware integration are not included.

Fixes the UI freeze in plugin 0.2.1: uploads now run in a separate background process with Turbo UI mode enabled or disabled. Slow requests no longer occupy the reading UI. Suspend cancels uploads, jobs that get nothing acknowledged for five minutes are stopped, and acknowledged batches are checkpointed for retries. TLS certificate verification remains enabled.

Validated with Lua/LuaJIT sync checks and real-process responsiveness tests covering delayed work, cancellation, worker crashes, deadlines and checkpoint recovery. Full KOReader emulator and real-device testing are still needed.

[Setup and usage instructions](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/blob/v0.2.15/crosspoint.koplugin/README.md)

Use CrossPoint Sync server v0.2.0 or newer for this release (newer than v0.4.0 for Finished status). Plugin installation alone does not update the server.

# v0.2.14 · 2026-12-19

Install by extracting crosspoint-koreader.zip into KOReader's plugins folder and restarting KOReader. The plugin is now named **CrossPoint Sync**, with **Last sync result** in its menu. Existing account settings are preserved.

Large reading histories now upload (crosspoint-reader/crosspoint-sync#176). Each book's history used to go up in one request with a 30-second timeout; a large book on a slow device, network or server timed out, and that first failure stopped the whole run with "0 books synced". History now goes up in batches of 1,000 records, each with a 60-second timeout. A book that fails is listed in **Last sync result** and the sync moves on to the next book; three failures in a row stop the run, because then every book would fail. A sync is now stopped only after five minutes with nothing acknowledged, instead of five minutes in total, so a long upload that keeps going can finish. Retrying resends the whole book and the server ignores records it already has. Works with every supported server version.

Adds **CrossPoint: sync all reading history** to KOReader's action list, under **General**, so a gesture or a profile can start a full sync (crosspoint-reader/crosspoint-sync#101). When everything was sent, "Reading history synced." shows for 3 seconds; errors, failed and skipped books still show the full result. Starting a sync while one is running now says so instead of doing nothing, and a new sync message replaces the previous one instead of stacking. Thanks to @eszter007.

Carries KOReader's **Finished** status over to CrossPoint Sync (#180). Books you mark Finished in KOReader are now marked Finished on the server, dated by the day KOReader saved the mark, instead of staying Paused or Reading. Automatic syncs send the open book's mark; **Sync all reading history now** sends the marks of every book in KOReader's history. A status you set in the app after that day, or a re-read synced since, takes precedence. Books without a status are not resent after updating the plugin. Finished status needs a CrossPoint Sync server newer than v0.4.0; older servers ignore it and the rest of the sync works as before. Finishes are not passed on to Hardcover or other linked services.

Fixes "Book file is missing" errors filling the **Sync all highlights and bookmarks** result (#130). Books that are still in KOReader's reading history but have been deleted from the device are now skipped without being reported. Unreadable, legacy or incomplete metadata is still listed.

Fixes "Saved metadata is missing" errors in the same result (#130). Books still on the device that KOReader has no saved metadata for, for example after their book settings were reset, have no saved highlights or bookmarks and are now skipped without being reported.

Fixes "Could not create a sync result file" on some Android devices (#125), where Setup and Sync now failed before any network request. If the private result file cannot be reserved in KOReader's settings directory, the plugin now falls back to a plain file create there, then to KOReader's data directory. If every attempt fails, the message now includes the error number and reason for each directory. The cause of the original failure on the reporting Xiaomi/MIUI device is not yet known; the reporter confirmed an equivalent fallback let a full sync complete, and this exact build has not been verified on that device.

Adds **Sync all highlights and bookmarks**: background upload of saved annotations from books in KOReader's retained reading history, without opening each document or requiring Reading statistics. Uses live annotations for the open book and saved page numbers for other books. Unreadable, legacy or incomplete metadata is skipped and reported. Saved files are read-only; the backfill never infers deletions, and acknowledged unchanged annotations are not resent on retry.

Sync results now show annotation books checked and acknowledged changes instead of claiming available annotations synced when none were inspected. Books removed from KOReader's reading history are outside the scan. Legacy annotation files require opening once in a current KOReader version to migrate.

Fixes missing TLS Server Name Indication (SNI) in Turbo's LuaSocket backend. The plugin now supplies the hostname before the TLS handshake, allowing reverse proxies to select the correct certificate. Reproduced the previous code -5 / 10-second connect timeout against an SNI-required local TLS server; the patched transport reached HTTP authentication with 100-byte, 100 KB and 500 KB requests. Certificate-chain verification stays enabled, and private CAs must still be added to cacert.pem. This addresses a possible cause of discussion #102; the reporter's device and network have not been verified.

Skips books with existing history-import conflicts (HTTP 409) and continues syncing the rest of the library. Last sync result lists skipped books. Automatic sync does not show a failure popup for these conflicts. Existing history is preserved; skipped books are not marked uploaded and can retry later. No re-import is required to sync other books. Progress and available annotations continue independently.

Retains the 0.2.6 transport fix. Fixes the HTTP 400 caused by Turbo appending four extra CRLF bytes beyond the declared Content-Length. The plugin now sends exactly the declared body length, preserving the payload and its own trailing newlines.

Reproduced with the real Turbo 2.1.5 / LuaSocket / LuaSec stack: 100 KB and 500 KB requests returned a proxy-level 400 before the framing fix. With the fix, 100-byte, 100 KB and 500 KB synthetic unauthenticated requests all reached the application's JSON 401 response. No credentials or reader data were sent. This verifies hosted transport/framing. Separate authenticated imports of 100, 1,000 and 5,000 synthetic page records passed against an ephemeral local server. A full sync on a physical KOReader device still needs verification.

Retains the 0.2.5 partial-write retries and background-process uploads. TLS settings and server data are unchanged.

Connection error codes and messages remain available under **CrossPoint Sync → Last sync result**.

Includes the 0.2.3 checkpoint compatibility fix and the CrossPoint Sync rename.

After one-time setup, reading statistics, highlights, notes and bookmarks upload automatically after successful Progress sync to the same CrossPoint server and account. Manual full-history sync is also available.

Automatic annotations upload from the open book, including edits and deletions. Use the new backfill action for saved books. Annotation sync is upload-only; downloading annotations into KOReader and firmware integration are not included.

Fixes the UI freeze in plugin 0.2.1: uploads now run in a separate background process with Turbo UI mode enabled or disabled. Slow requests no longer occupy the reading UI. Suspend cancels uploads, jobs that get nothing acknowledged for five minutes are stopped, and acknowledged batches are checkpointed for retries. TLS certificate verification remains enabled.

Validated with Lua/LuaJIT sync checks and real-process responsiveness tests covering delayed work, cancellation, worker crashes, deadlines and checkpoint recovery. Full KOReader emulator and real-device testing are still needed.

[Setup and usage instructions](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/blob/v0.2.14/crosspoint.koplugin/README.md)

Use CrossPoint Sync server v0.2.0 or newer for this release (newer than v0.4.0 for Finished status). Plugin installation alone does not update the server.

# v0.2.13 · 2026-12-04

Install by extracting crosspoint-koreader.zip into KOReader's plugins folder and restarting KOReader. The plugin is now named **CrossPoint Sync**, with **Last sync result** in its menu. Existing account settings are preserved.

Carries KOReader's **Finished** status over to CrossPoint Sync (#180). Books you mark Finished in KOReader are now marked Finished on the server, dated by the day KOReader saved the mark, instead of staying Paused or Reading. Automatic syncs send the open book's mark; **Sync all reading history now** sends the marks of every book in KOReader's history. A status you set in the app after that day, or a re-read synced since, takes precedence. Books without a status are not resent after updating the plugin. Finished status needs a CrossPoint Sync server newer than v0.4.0; older servers ignore it and the rest of the sync works as before. Finishes are not passed on to Hardcover or other linked services.

This is the first release from the new crosspoint-koreader-plugin repository. Earlier versions are mirrored here with identical ZIPs.

Fixes "Book file is missing" errors filling the **Sync all highlights and bookmarks** result (#130). Books that are still in KOReader's reading history but have been deleted from the device are now skipped without being reported. Unreadable, legacy or incomplete metadata is still listed.

Fixes "Saved metadata is missing" errors in the same result (#130). Books still on the device that KOReader has no saved metadata for, for example after their book settings were reset, have no saved highlights or bookmarks and are now skipped without being reported.

Fixes "Could not create a sync result file" on some Android devices (#125), where Setup and Sync now failed before any network request. If the private result file cannot be reserved in KOReader's settings directory, the plugin now falls back to a plain file create there, then to KOReader's data directory. If every attempt fails, the message now includes the error number and reason for each directory. The cause of the original failure on the reporting Xiaomi/MIUI device is not yet known; the reporter confirmed an equivalent fallback let a full sync complete, and this exact build has not been verified on that device.

Adds **Sync all highlights and bookmarks**: background upload of saved annotations from books in KOReader's retained reading history, without opening each document or requiring Reading statistics. Uses live annotations for the open book and saved page numbers for other books. Unreadable, legacy or incomplete metadata is skipped and reported. Saved files are read-only; the backfill never infers deletions, and acknowledged unchanged annotations are not resent on retry.

Sync results now show annotation books checked and acknowledged changes instead of claiming available annotations synced when none were inspected. Books removed from KOReader's reading history are outside the scan. Legacy annotation files require opening once in a current KOReader version to migrate.

Fixes missing TLS Server Name Indication (SNI) in Turbo's LuaSocket backend. The plugin now supplies the hostname before the TLS handshake, allowing reverse proxies to select the correct certificate. Reproduced the previous code -5 / 10-second connect timeout against an SNI-required local TLS server; the patched transport reached HTTP authentication with 100-byte, 100 KB and 500 KB requests. Certificate-chain verification stays enabled, and private CAs must still be added to cacert.pem. This addresses a possible cause of discussion #102; the reporter's device and network have not been verified.

Skips books with existing history-import conflicts (HTTP 409) and continues syncing the rest of the library. Last sync result lists skipped books. Automatic sync does not show a failure popup for these conflicts. Existing history is preserved; skipped books are not marked uploaded and can retry later. No re-import is required to sync other books. Progress and available annotations continue independently.

Retains the 0.2.6 transport fix. Fixes the HTTP 400 caused by Turbo appending four extra CRLF bytes beyond the declared Content-Length. The plugin now sends exactly the declared body length, preserving the payload and its own trailing newlines.

Reproduced with the real Turbo 2.1.5 / LuaSocket / LuaSec stack: 100 KB and 500 KB requests returned a proxy-level 400 before the framing fix. With the fix, 100-byte, 100 KB and 500 KB synthetic unauthenticated requests all reached the application's JSON 401 response. No credentials or reader data were sent. This verifies hosted transport/framing. Separate authenticated imports of 100, 1,000 and 5,000 synthetic page records passed against an ephemeral local server. A full sync on a physical KOReader device still needs verification.

Retains the 0.2.5 partial-write retries and background-process uploads. TLS settings and server data are unchanged.

Connection error codes and messages remain available under **CrossPoint Sync → Last sync result**.

Includes the 0.2.3 checkpoint compatibility fix and the CrossPoint Sync rename.

After one-time setup, reading statistics, highlights, notes and bookmarks upload automatically after successful Progress sync to the same CrossPoint server and account. Manual full-history sync is also available.

Automatic annotations upload from the open book, including edits and deletions. Use the new backfill action for saved books. Annotation sync is upload-only; downloading annotations into KOReader and firmware integration are not included.

Fixes the UI freeze in plugin 0.2.1: uploads now run in a separate background process with Turbo UI mode enabled or disabled. Slow requests no longer occupy the reading UI. Suspend cancels uploads, stuck jobs have a five-minute deadline, and acknowledged batches are checkpointed for retries. TLS certificate verification remains enabled.

Validated with Lua/LuaJIT sync checks and real-process responsiveness tests covering delayed work, cancellation, worker crashes, deadlines and checkpoint recovery. Full KOReader emulator and real-device testing are still needed.

[Setup and usage instructions](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/blob/v0.2.13/crosspoint.koplugin/README.md)

Use CrossPoint Sync server v0.2.0 or newer for this release (newer than v0.4.0 for Finished status). Plugin installation alone does not update the server.

# v0.2.12 · 2026-12-04

Install by extracting crosspoint-koreader.zip into KOReader's plugins folder and restarting KOReader. The plugin is now named **CrossPoint Sync**, with **Last sync result** in its menu. Existing account settings are preserved.

Fixes "Book file is missing" errors filling the **Sync all highlights and bookmarks** result (#130). Books that are still in KOReader's reading history but have been deleted from the device are now skipped without being reported. Unreadable, legacy or incomplete metadata is still listed.

Fixes "Saved metadata is missing" errors in the same result (#130). Books still on the device that KOReader has no saved metadata for, for example after their book settings were reset, have no saved highlights or bookmarks and are now skipped without being reported.

Fixes "Could not create a sync result file" on some Android devices (#125), where Setup and Sync now failed before any network request. If the private result file cannot be reserved in KOReader's settings directory, the plugin now falls back to a plain file create there, then to KOReader's data directory. If every attempt fails, the message now includes the error number and reason for each directory. The cause of the original failure on the reporting Xiaomi/MIUI device is not yet known; the reporter confirmed an equivalent fallback let a full sync complete, and this exact build has not been verified on that device.

Adds **Sync all highlights and bookmarks**: background upload of saved annotations from books in KOReader's retained reading history, without opening each document or requiring Reading statistics. Uses live annotations for the open book and saved page numbers for other books. Unreadable, legacy or incomplete metadata is skipped and reported. Saved files are read-only; the backfill never infers deletions, and acknowledged unchanged annotations are not resent on retry.

Sync results now show annotation books checked and acknowledged changes instead of claiming available annotations synced when none were inspected. Books removed from KOReader's reading history are outside the scan. Legacy annotation files require opening once in a current KOReader version to migrate.

Fixes missing TLS Server Name Indication (SNI) in Turbo's LuaSocket backend. The plugin now supplies the hostname before the TLS handshake, allowing reverse proxies to select the correct certificate. Reproduced the previous code -5 / 10-second connect timeout against an SNI-required local TLS server; the patched transport reached HTTP authentication with 100-byte, 100 KB and 500 KB requests. Certificate-chain verification stays enabled, and private CAs must still be added to cacert.pem. This addresses a possible cause of discussion #102; the reporter's device and network have not been verified.

Skips books with existing history-import conflicts (HTTP 409) and continues syncing the rest of the library. Last sync result lists skipped books. Automatic sync does not show a failure popup for these conflicts. Existing history is preserved; skipped books are not marked uploaded and can retry later. No re-import is required to sync other books. Progress and available annotations continue independently.

Retains the 0.2.6 transport fix. Fixes the HTTP 400 caused by Turbo appending four extra CRLF bytes beyond the declared Content-Length. The plugin now sends exactly the declared body length, preserving the payload and its own trailing newlines.

Reproduced with the real Turbo 2.1.5 / LuaSocket / LuaSec stack: 100 KB and 500 KB requests returned a proxy-level 400 before the framing fix. With the fix, 100-byte, 100 KB and 500 KB synthetic unauthenticated requests all reached the application's JSON 401 response. No credentials or reader data were sent. This verifies hosted transport/framing. Separate authenticated imports of 100, 1,000 and 5,000 synthetic page records passed against an ephemeral local server. A full sync on a physical KOReader device still needs verification.

Retains the 0.2.5 partial-write retries and background-process uploads. TLS settings and server data are unchanged.

Connection error codes and messages remain available under **CrossPoint Sync → Last sync result**.

Includes the 0.2.3 checkpoint compatibility fix and the CrossPoint Sync rename.

After one-time setup, reading statistics, highlights, notes and bookmarks upload automatically after successful Progress sync to the same CrossPoint server and account. Manual full-history sync is also available.

Automatic annotations upload from the open book, including edits and deletions. Use the new backfill action for saved books. Annotation sync is upload-only; downloading annotations into KOReader and firmware integration are not included.

Fixes the UI freeze in plugin 0.2.1: uploads now run in a separate background process with Turbo UI mode enabled or disabled. Slow requests no longer occupy the reading UI. Suspend cancels uploads, stuck jobs have a five-minute deadline, and acknowledged batches are checkpointed for retries. TLS certificate verification remains enabled.

Validated with Lua/LuaJIT sync checks and real-process responsiveness tests covering delayed work, cancellation, worker crashes, deadlines and checkpoint recovery. Full KOReader emulator and real-device testing are still needed.

[Setup and usage instructions](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/blob/v0.2.12/crosspoint.koplugin/README.md)

Use CrossPoint Sync server v0.2.0 or newer for this release. Plugin installation alone does not update the server.

# v0.2.11 · 2026-12-04

Install by extracting crosspoint-koreader.zip into KOReader's plugins folder and restarting KOReader. The plugin is now named **CrossPoint Sync**, with **Last sync result** in its menu. Existing account settings are preserved.

Fixes "Book file is missing" errors filling the **Sync all highlights and bookmarks** result (#130). Books that are still in KOReader's reading history but have been deleted from the device are now skipped without being reported. Unreadable, legacy or incomplete metadata is still listed.

Fixes "Could not create a sync result file" on some Android devices (#125), where Setup and Sync now failed before any network request. If the private result file cannot be reserved in KOReader's settings directory, the plugin now falls back to a plain file create there, then to KOReader's data directory. If every attempt fails, the message now includes the error number and reason for each directory. The cause of the original failure on the reporting Xiaomi/MIUI device is not yet known; the reporter confirmed an equivalent fallback let a full sync complete, and this exact build has not been verified on that device.

Adds **Sync all highlights and bookmarks**: background upload of saved annotations from books in KOReader's retained reading history, without opening each document or requiring Reading statistics. Uses live annotations for the open book and saved page numbers for other books. Missing, unreadable, legacy or incomplete metadata is skipped and reported. Saved files are read-only; the backfill never infers deletions, and acknowledged unchanged annotations are not resent on retry.

Sync results now show annotation books checked and acknowledged changes instead of claiming available annotations synced when none were inspected. Books removed from KOReader's reading history are outside the scan. Legacy annotation files require opening once in a current KOReader version to migrate.

Fixes missing TLS Server Name Indication (SNI) in Turbo's LuaSocket backend. The plugin now supplies the hostname before the TLS handshake, allowing reverse proxies to select the correct certificate. Reproduced the previous code -5 / 10-second connect timeout against an SNI-required local TLS server; the patched transport reached HTTP authentication with 100-byte, 100 KB and 500 KB requests. Certificate-chain verification stays enabled, and private CAs must still be added to cacert.pem. This addresses a possible cause of discussion #102; the reporter's device and network have not been verified.

Skips books with existing history-import conflicts (HTTP 409) and continues syncing the rest of the library. Last sync result lists skipped books. Automatic sync does not show a failure popup for these conflicts. Existing history is preserved; skipped books are not marked uploaded and can retry later. No re-import is required to sync other books. Progress and available annotations continue independently.

Retains the 0.2.6 transport fix. Fixes the HTTP 400 caused by Turbo appending four extra CRLF bytes beyond the declared Content-Length. The plugin now sends exactly the declared body length, preserving the payload and its own trailing newlines.

Reproduced with the real Turbo 2.1.5 / LuaSocket / LuaSec stack: 100 KB and 500 KB requests returned a proxy-level 400 before the framing fix. With the fix, 100-byte, 100 KB and 500 KB synthetic unauthenticated requests all reached the application's JSON 401 response. No credentials or reader data were sent. This verifies hosted transport/framing. Separate authenticated imports of 100, 1,000 and 5,000 synthetic page records passed against an ephemeral local server. A full sync on a physical KOReader device still needs verification.

Retains the 0.2.5 partial-write retries and background-process uploads. TLS settings and server data are unchanged.

Connection error codes and messages remain available under **CrossPoint Sync → Last sync result**.

Includes the 0.2.3 checkpoint compatibility fix and the CrossPoint Sync rename.

After one-time setup, reading statistics, highlights, notes and bookmarks upload automatically after successful Progress sync to the same CrossPoint server and account. Manual full-history sync is also available.

Automatic annotations upload from the open book, including edits and deletions. Use the new backfill action for saved books. Annotation sync is upload-only; downloading annotations into KOReader and firmware integration are not included.

Fixes the UI freeze in plugin 0.2.1: uploads now run in a separate background process with Turbo UI mode enabled or disabled. Slow requests no longer occupy the reading UI. Suspend cancels uploads, stuck jobs have a five-minute deadline, and acknowledged batches are checkpointed for retries. TLS certificate verification remains enabled.

Validated with Lua/LuaJIT sync checks and real-process responsiveness tests covering delayed work, cancellation, worker crashes, deadlines and checkpoint recovery. Full KOReader emulator and real-device testing are still needed.

[Setup and usage instructions](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/blob/v0.2.11/crosspoint.koplugin/README.md)

Use CrossPoint Sync server v0.2.0 or newer for this release. Plugin installation alone does not update the server.
