# v6.6.2 · 2026-12-01

- A Folder shelf on Spines shows books in folders the library scan skips, such as KOReader's own clipboard folder (#632)
- KOReader's "Go to page" action opens the shelf's page dialog when the shelf is showing (#631)
- With "Use E-ink refresh rate for shelf pages" on, a flashing page turn no longer flashes the edge of the shelf menu or top panel
- The Reading stats card counts reading time and pages the way KOReader's statistics do, and books you've since deleted still count as read
- Long series names in the top panel's pills are cut short but keep their number, and very long titles stop at three lines
- Long names in the breadcrumb are cut short to fit
- Swiping on the shelf editor turns its page instead of moving the window
- Opening Bookshelf from a gesture or another plugin's quick action brings the shelf forward when it was left under the file browser
- A rating or review added from the shelf or another plugin just after leaving a book is no longer lost when the book closes in the background

# v6.6.1 · 2026-11-25

## Fixes

- Fix potential crash using KOReader menu search when accented or non-Latin characters are truncated (#629, thanks @tku137)
- Search ignores capitals in accented and non-Latin text (#627, thanks @pgrekovich)
- A book that never finishes rendering no longer holds up the page-count scan

# v6.6.0 · 2026-11-22

## New

- **Vocab Word** module: a word from your Vocabulary builder list, with its dictionary definition and the sentence you looked it up in. Tap the word for KOReader's dictionary popup, or mark it "I know it" to drop it. If Vocabulary builder is off or has no words yet, the card says how to fill it (#263, thanks @xerraires)
- Extract page counts now counts unopened books at your Characters per page default, so their count no longer changes the first time you open them
- The see-through parts of a PNG wallpaper now show Color behind wallpaper instead of black (#612)
- Faded books stay readable over a busy wallpaper, and pick up the blur when Blur wallpaper behind panels is on
- New Settings > Advanced > Performance tweaks > **Compiled code cache** switch. Bookshelf turns it off by itself if it fails to start twice in a short time

## Fixes

- A start that froze right after the shelf appeared, until the cache folder was emptied by hand, now clears its own start-up caches (#621)
- Series boxes on a grouped spine shelf stay inside their author or folder group (#620)
- Countdown counts dates after 2038 correctly on Kobo and older Kindles (#616)
- A Kindle home folder set to /mnt or / no longer shows every book twice (#619)
- Opening the previous book from the file browser's menu or gesture while the shelf is open returns to the shelf on close
- Android: Restart after an update no longer shows KOReader's crash screen
- Hardcover: the edition list no longer crashes KOReader when the hardcoverapp plugin is installed (#624, thanks @will-darwin)
- Faster first load of the shelf for anyone who has ever used KOReader's hash sidecar location
- Translations: "Read now" and the single Series button now translate separately from the "Read" date and the Series group (#618, thanks @johannesbehr)

# v6.5.3 · 2026-11-19

## Fixes

- Taps made while a book is opening no longer turn pages once it appears, on devices where opening a book is slow (#610)
- Kavita: books downloaded over OPDS show their description instead of the file type (#613, thanks @Charliechin)
- The analog clock's date is no longer cut off in the top panel on high-resolution screens set to Auto DPI (#615)

# v6.5.2 · 2026-11-15

## Fixes

- Changing the favourite icon (heart, star or rating) or a cover mark's "Show on spine shelves" switch now updates spine shelves straight away, instead of after a restart (#605)
- Section and series labels on spine shelves no longer go missing or sit behind the books after turning a page (#606, thanks @tku137)
- Kindle library: books marked as read on the Kindle now show as finished, and title and author corrections made in KOReader are kept (#607, thanks @bezlant)
