# v6.2.0 · 2027-01-02

**New**

- **Author name formatting**, in **Bookends settings**: show authors as **First Last** or **Last, First**, or leave them **Unchanged**. It works with any preset. A name stored surname first needs its comma to be recognised (#141)
- More book details work in conditions, such as `[if:rating>=4]`, `[if:status=finished]` and `[if:file_count>1]`. The [full list](https://andyhazz.github.io/bookends-docs/reference/conditions/) is in the docs

**Fixed**

- If you send books from Calibre wirelessly, sending one no longer loses the custom columns saved on your device for the whole library (KOReader 2026.07 and later). Any that have already gone come back for a book when you send it again. If you also use Bookshelf, update it to 7.0.3 too, once that's out
- Presets are only saved when something has changed, and a crash or flat battery while saving shouldn't lose one

Ready for **Abandoned**, the reading status coming in the next KOReader release (already in nightly builds).

Performance improvement for presets with a lot of conditions.

# v6.1.0 · 2026-12-29

**New**

- **An image for one book**: the image browser now has **All books** and **This book** at the top. Choose **This book** to give the open book its own page background, or none at all
- **Image quality**: set it to **High** in **Bookends settings** > **Page background** for cleaner images, mainly on colour screens. Page turns are a little slower, so **Fast** is the default. Only shown on e-readers where it makes a difference (thanks @mikachu06)
- KOReader's own page numbers in the margin now let the background image show through, instead of sitting in white boxes. If they're hard to read on a dark or busy image, set **Page numbers in the margin** to **Solid**

**Fixed**

- Page background images no longer flash on every page turn. Only the parts of the page that change are redrawn. KOReader's own full refreshes still happen as often as you've set them

# v6.0.1 · 2026-12-26

- Page background changes made in the phone or computer builder show on your e-reader as you make them, and Send saves them with the preset
- If pairing times out, the page no longer keeps showing changes you hadn't sent

# v6.0.0 · 2026-12-26

## New

- **Page backgrounds**: an image behind the text of the page. Eight are included (pressed ferns, a star chart, old paper and more), each with a dark version for night mode, or use a picture of your own. Find it in **Bookends settings** > **Page background**. For EPUB and other books whose text reflows, not PDF or comics
- **Build on a phone or computer**: edit the preset you're using, or start a new one, in your phone's browser. Changes show on your e-reader's page as you make them, over Wi-Fi, and Send saves them. **Preset** > **Build on a phone or computer…** shows a QR code to scan
- **Auto-hide**: Bookends can clear itself off the page after a few seconds. Choose what shows it again: a page turn, a tap, or only the visibility gesture. Off by default, in **Bookends settings** > **Auto-hide overlay after inactivity** (thanks @ferorborja)
- **Presets fit your screen**: a preset now records the screen it was made on, and its margins, bars and nudges are scaled to match yours when you open it. Presets you already have aren't rescaled
- **Scale spacing…** in the **Preset** menu changes all of a preset's margins, bar sizes and nudges at once, handy for older gallery presets that look cramped or too loose
- New windows throughout: sliders and steppers for sizes and margins, a new colour picker, and one page of settings for a line's progress bar
- Swipe to turn the pages of the preset, token and icon libraries
- KOReader's own gestures, such as the swipe for the menu or brightness, keep working while a Bookends window is open
- Arrow keys and page-turn buttons work in every Bookends window
- `%published` shows the book's year of publication
- `%chap_num_1`, `%chap_count_1` and so on number the chapters at one level of the contents, so a book in parts can show "Part 2, chapter 14"
- **Bottom center long-press gesture** in **Bookends settings** replaces the long-press to skim switch: open the skim dialog, toggle Bookends, cycle presets, open the preset library, or do nothing. It works below the text without needing a progress bar (#137). Progress bars along the top and sides no longer respond to a long-press
- There's now a [user guide](https://andyhazz.github.io/bookends-docs/), with the preset gallery and a preset builder you can use in any browser

## Fixes

- With KOReader's stable page numbers on, conditions now use the same numbers as the page: `[if:page_num<10]`, `page_count`, `pages_left` and time left ones such as `[if:chap_time_left_h>0]` (#134)
- Presets from the gallery that use an older way of storing bar colours show their colours instead of plain grey
- Moving a line to another position keeps its odd or even pages setting and its bar markers
- A top or bottom background colour is no longer drawn behind a row with nothing to show
- A long-press gesture set for a corner of the screen works where a progress bar runs through that corner, instead of opening the skim dialog
- `%chap_title_4` to `%chap_title_9` work on their own and in conditions
- `%chap_time_left_1_eta` works without a format in braces
- `%chap_pages_left` shows in a book's last chapter when it's the only page token on the line
- Without a touch screen, the font picker can be used and closed
- On Android, finishing an update offers to close KOReader instead of trying to restart it
- Fewer full-screen flashes when opening windows and typing in the line editor

# v5.31.0 · 2026-10-18

**New**

- Conditionals can now check what another plugin is showing in the status bar. `[if:plugin_content{readtimer}]` is true while Read Timer has a countdown running, so a line like `[if:plugin_content{readtimer}]%plugin_content{readtimer}[else]%time[/if]` shows the timer while it runs and the clock the rest of the time. `[if:plugin_content]` on its own checks any plugin.
- Traditional Chinese translation, and corrections to Simplified Chinese, thanks to @GOSENGWONG.

**Fixed**

- `%calibre{}` found nothing when no home folder had been set, on devices where Calibre puts `metadata.calibre` in KOReader's default home (e.g. Kobo).
- Book descriptions that write accented letters as HTML codes (`P&aacute;nfilo`) now show the letters.
