# 2.0.0 · 2027-01-01

- (feat) **Full-screen ShelfSync dashboard**: ShelfSync now opens as a full-screen dashboard directly from **Tools > ShelfSync** (moved out of **More tools**) or via the new **ShelfSync: Open dashboard** gesture. When a book is open, the dashboard shows its cover, title, author, reading progress, linked services, last known status, and automatic tracking summary, along with quick access to **Sync progress**, **Edit progress**, **Reading status**, **Link or relink**, **Write a review**, **Automatic tracking**, **Book options**, **Connections**, and **Settings**.
- (feat) **Tabbed book linking and unlinking**: **Link or relink** now opens a single full-screen dialog with tabs for each enabled service so you can search, link, and relink the current book across all services in one place. Linked services show a checkmark on their tab, display the linked title/edition in the footer, and include an **Unlink** action to remove the local link without removing the book from the service.
- (feat) **Unified Reading status menu**: View and update the current book's reading status across all linked services, a chosen subset of services, or a single service from one menu (jumping straight to the status list when only one service is linked). Opening **Reading status** refreshes remote statuses when online and offers to mark services with no status as Currently Reading.
- (feat) **Unified Edit progress picker**: Replace the old per-service progress editors with a single **Edit progress** picker that lists each linked service alongside its current progress. Update all eligible services together or one service at a time using a local page number, an edition page number, or a percentage, with a preview of each service's target value and warnings before moving progress backward or overwriting an unknown position.
- (feat) **Task-based Connections, Tracking, Book options, and Settings menus**: Replace the old per-service **Providers** submenus with shared menus organized by task:
  - **Connections** lists all services with their current state (`Connected`, `Sign in`, or `Disabled`) to enable services and manage accounts in one place.
  - **Automatic tracking** toggles automatic syncing for the current book across all linked services at once or per service.
  - **Book options** brings together **Remove reading status from services** (for one or more selected services at once), **Change edition** (StoryGraph and Hardcover), **Jump to a service's position**, and **Service-specific book actions** (StoryGraph notes/dates/private toggle, Hardcover actions, Goodreads notes, and Pagebound forum notes).
  - **Settings** groups shared tracking, auto-link, and update settings with **Service-specific options** (LibraryThing read collection and book source, plus Hardcover's book suggestions).
- (feat) **Inline QR code for Hardcover sign-in**: Signing in with Hardcover (OAuth) now shows the QR code directly alongside the link and verification code in one dialog.
- (feat) **Half-star rating display**: **Write a review** now renders half-star icons accurately for half-star ratings.
- (fix) StoryGraph: identify requests as ShelfSync instead of impersonating a browser, avoiding Cloudflare challenges that blocked searching, linking, and syncing.
- (fix) Goodreads: improve book search and auto-linking so real editions appear first and aren't matched to "Unknown Author" entries.


---

Full changelog: [CHANGELOG.md](https://github.com/Lyfts/ShelfSync/blob/main/CHANGELOG.md#200)

# 1.9.1 · 2026-12-29

- (fix) Include the device's time zone when checking Fable reading progress, fixing rejected requests.
- (fix) On Kobo, send session-end reading progress before the device sleeps and turns Wi-Fi off. Sleep continues after the sync finishes or after 30 seconds.
- (fix) Pagebound: keep the original finish date and reading-goal year when a book finished offline is synced later.


---

Full changelog: [CHANGELOG.md](https://github.com/Lyfts/ShelfSync/blob/main/CHANGELOG.md#191)

# 1.9.0 · 2026-12-27

- (feat) Record Fable reading streaks when reading a linked book, including when another device is further ahead. If the device's time zone cannot be detected, use UTC. Same-day failures can be retried while the book is open; earlier days cannot be backdated.
- (feat) Check Fable's current reading position before sending progress, including updates from other devices. If the position can't be checked, keep automatic updates for a later retry.
- (feat) Add a Private toggle under StoryGraph’s Update status menu.
- (feat) When a status is chosen from the "Update status" menu with Wi-Fi off, turn Wi-Fi on, wait for the connection, save the status and turn Wi-Fi off again, even without "Enable wifi on demand". On devices where ShelfSync can't control Wi-Fi, ask to turn it on instead, and say so if that's declined or it doesn't connect (all providers).
- (feat) Opening "Update status" when the book has no known status (e.g. it was opened with Wi-Fi off) now checks the book's status, turning Wi-Fi on if needed. If the book has no status, it's marked as Currently Reading. With "Confirm changes to book read status" on, you're asked first. A status the book already has is kept and ticked. This doesn't happen when KOReader has marked the book as finished or you've just removed its status (all providers).
- (feat) Show each step of a status change from the "Update status" menu: turning on Wi-Fi, checking or updating the status, the result, and turning off Wi-Fi. Each message stays on screen until the next one replaces it. Before, nothing said that a status had been saved (all providers).
- (feat) Once a status change from the "Update status" menu is done, the last message closes by itself after a few seconds, along with KOReader's menu, so you're back in the book. The same happens when opening "Update status" sends your reading position. If it changed nothing and there was no new position to send, only the message closes, so you can choose another status. If something failed, the message stays until you tap it and the menu stays open (all providers).
- (feat) Send your current reading position as soon as the open book is marked, or found to be, Currently Reading, before Wi-Fi is turned off again. Opening "Update status" while connected also sends it when the book is already Currently Reading, so you don't have to choose Currently Reading again. A position behind the one already saved there isn't sent. Goodreads doesn't say which position it has, so there it's compared with the last one ShelfSync sent from this device. A position that couldn't be sent is kept and sent later. With "Sync only when a reading session ends" on, the position is still only sent at the end of the session. Each step is shown on screen: that the book is already Currently Reading, sending the position, and whether it was updated, already up to date, or couldn't be sent. Before, pages read while the status was unknown (e.g. after opening the book with Wi-Fi off) weren't sent until the next page turn, and not at all if the book was closed first (all providers).
- (feat) Goodreads: when a status change, a status check or a progress update from the menu fails, the message now says why: Goodreads' bot check blocked it (try again in a few minutes), or Goodreads didn't answer.
- (fix) Sync progress for private StoryGraph books and read their current progress correctly.
- (fix) Keep the book's known status when looking it up again fails, e.g. when Goodreads answers with its bot check. Before, the status was forgotten and reading progress stopped being sent until a later lookup worked (all providers).
- (fix) Keep the book's known status when a status chosen from the "Update status" menu can't be saved. Before, the failed change made the book look like it had no status, so nothing was ticked in the menu and reading progress stopped being sent (all providers).
- (fix) Goodreads: when Goodreads accepts a new shelf but the book page can't be read back afterwards, treat the book as being on that shelf. Before, a book just marked Currently Reading could still be seen as having no status, so its reading progress was never sent.
- (fix) Goodreads: progress stopped by Goodreads' bot check is no longer counted as sent, so it's kept and sent again later.
- (fix) Goodreads: the log now says why a status lookup or update failed (no network, a cancelled request, the bot check, or a book page without your shelf), instead of only "Could not extract CSRF token".
- (fix) Goodreads: show the "session expired" message when the cookie is rejected. Goodreads usually sends an expired session to its sign-in page rather than refusing it outright, which went unnoticed, so updates just failed silently.
- (fix) Keep the book's known status ticked in the "Update status" menu, with "Remove" available, when the menu is opened with Wi-Fi off. Opening it offline used to clear the status until Wi-Fi came back on (all providers).
- (fix) Leave Wi-Fi on after a status chosen from the "Update status" menu is saved while Wi-Fi is on. If "Enable wifi on demand" had turned it on in the background, it used to be turned off again once that finished.
- (fix) Goodreads: a status change, removal or progress update that ends up on the sign-in page, as the session has expired, is no longer counted as saved.
- (fix) Don't send a position saved to be sent later once the book has been finished and started again from the "Update status" menu, as it's from the earlier reading (all providers). Hardcover and Pagebound: nor if the book was started again on their site.
- (fix) Goodreads: when the homepage shows that the session has expired, try Cookie Auto-Refresh, if it's set up, before reporting it and turning Goodreads syncing off.
- (fix) When a book is finished and started again from the "Update status" menu without closing it, record where the new reading was left off, even if that's before the last position sent in the earlier one (all providers).
- (fix) Goodreads: the log no longer shows which books were looked up or updated in the addresses it lists, unless verbose logging is on.
- (fix) Include books finished through ShelfSync in the Pagebound reading goal for the year they were finished.


---

Full changelog: [CHANGELOG.md](https://github.com/Lyfts/ShelfSync/blob/main/CHANGELOG.md#190)

# 1.8.6 · 2026-12-26

- (fix) Send the page you're on, not the one the book was opened at, when pages were turned before the book's status was known, e.g. while reading offline. This affected "Sync immediately when opening a book" and the "Update progress" gestures.
- (fix) Storygraph not working and returning a 403 unconditionally.


---

Full changelog: [CHANGELOG.md](https://github.com/Lyfts/ShelfSync/blob/main/CHANGELOG.md#186)

# 1.8.5 · 2026-11-23

- (feat) Add "Sync only when a reading session ends" to record one final progress update when a book is closed or the device sleeps, instead of at every time, percentage or page threshold. Progress is recorded without needing to reach a threshold, and no entry is added if the recorded position hasn't changed since the last sync.
- (fix) Keep the highlight "Add note" action available while a book's remote status is still loading, or when it is Read, Did Not Finish or To Read. It no longer greys out after reopening a book or connecting Wi-Fi until the status lookup succeeds.
- (fix) Retry StoryGraph requests after yielding briefly to KOReader's UI when a subprocess is dismissed, so the same tap doesn't immediately cancel the retry too.


---

Full changelog: [CHANGELOG.md](https://github.com/Lyfts/ShelfSync/blob/main/CHANGELOG.md#185)
