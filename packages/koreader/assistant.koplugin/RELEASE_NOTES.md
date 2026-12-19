# v1.22.2 · 2026-12-19

Bug fix release.

- Fixed: on e-ink devices (Kobo Color and friends), the stream dialog stopped responding to touch while the model was still answering - the Stop button and every other tap were ignored until the reply finished, even though the waiting animation kept ticking. The waiting spinner now repaints only the small status row and ticks once a second on e-ink, and streamed text is flushed less often, so KOReader gets back to reading input between repaints. Noticeable with long selections, where the wait is long enough to see it.

# v1.22.1 · 2026-12-19

Bug fix release.

- Fixed: on a fresh install with no configuration.lua, adding the first provider from the menu showed "No provider set up yet" even though the provider was saved. The plugin now sets up the AI runtime right away, so the new provider works without restarting KOReader.

# v1.22 · 2026-11-23

## v1.22

### Auto-annotated translation (Readlang-style)

- New "Translate as Annotation" switch (Other Settings): when the built-in
  KOReader Translate action is replaced by the Assistant, its answer is
  saved as the note of a fresh highlight and shown in a small floating
  overlay just above the selection (below it when there is no room above,
  centered when neither side fits), with the save status as the title line.
  Tap or Back dismisses it, and it closes itself after a few seconds.
- The Assistant's own Translate buttons keep the result window; any failure
  falls back to it, so nothing is lost. Built-in translation keeps the
  source formatting and offline availability; the plugin version gives the
  full AI answer in the configured response language.

### Flashcards and AnkiDroid

- New flashcard feature: build editable cards from a look-up, with AnkiDroid
  TSV export, so vocabulary moves into AnkiDroid in one step.
- Viewer closes after a successful Annotate; manual and automatic paths
  share one save function.

### Dictionary

- AI Dictionary output gains a pronunciation section.

### OTA / updates

- Updates download straight from codeload.github.com, and the OTA input
  accepts user/repo[@ref] so updates can come from a fork or a specific ref.
- Hardened flashcards preview fallback, trimmed reuse and menu truncation.
- ARMv7 softfp builds stay compatible with ARMv6 (Kindle K3); CPU
  instruction-set mismatches no longer crash.

### Fixes

- JSON schema auto-downgrade forgives reordered percent signs in translation
  placeholders.
- Translating a look-up no longer leaves the viewer open.

# v1.21 · 2026-10-22

## v1.21

This release adds Book Identify, recommended for TXT books that carry no
metadata by default.

### Book Identify

- New Identify (AI) button in the file manager long-press row, plus an
  Identify This Book reader action: title and author are inferred from the
  opening text, optionally verified with web search, and written to custom
  metadata so Book Information shows them.
- Books without metadata no longer get fabricated placeholders: answers
  follow the response language, and queries ground on percent progress with
  auto-attached surrounding text.

### Result viewer

- The streaming dialog shows Provider/Model as the title subtitle.

### Fixes

- Recap stays quiet for barely-started books: below 3% progress auto recap
  skips its prompt and the file manager entry suggests starting to read
  first.
- File manager AI buttons follow the active provider and web-search tool.
- Opening-text extraction no longer collapses to one character on short
  books.
- For unreadable formats, Identify sends the reader to the book instead of
  failing.

# v1.20 · 2026-10-13

## AI Assistant v1.20 - Bug fix release

### Fixes

- **Waiting animation kept running after a cancelled or failed request.** Closing the stream dialog before the first response text arrived, or any request that ended with an error, empty response, tool-only response, or exception before text, left the waiting animation scheduled. On Kobo devices this blocked suspend and drained the battery. The animation is now cancelled on close and on every exit path. Thanks to @fernandeslouro for the report and the patch in #215.
- **Slovak translation corrections.** Several Slovak strings were corrected after an audit.

### Upgrade notes

- If you are updating from v1.18 or earlier and an OTA download failed with an error such as `attempt to compare number with string`, the cause was an interrupted network transfer, just try again until the download finished. This is fixed from v1.19 onward. Use the current release to update.
