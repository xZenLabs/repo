# v6.9.0 · 2026-12-11

## New

- **Untidy shelf**: add a little more character to your bookshelf. Instead of everything being perfectly aligned, it adds a bit of random lean or twist to your spines and stacks. It's off by default, and you can find it in your shelf's **View mode** settings
- Stacks of flat books can now pile up further, to the full height of the row
- **Search MangaDex** from any shelf's search, beside **Search my library**, while MangaDex is enabled
- New **Full screen animation**: switching between full screen shelves and the top panel display (by swiping up or down on the shelf) wipes up and down as a transition
- With Anti-ghosting set to **Ghostbusters**, page turns, full screen shelves and the start menu keep their animation instead of a plain flash
- Page turn animations are smoother on Kobo colour screens and lighter on recent greyscale Kindles (Paperwhite 5 and similar). **Slow** is now labelled **Smooth**
- **Shelf menu** > **Rounded corners** is on by default, and a selected currently reading or modules button keeps its bottom curve

## Fixes

- MangaDex downloads in the background no longer flash the screen on colour devices such as the Kobo Libra Colour
- On colour screens, the strip above the shelf no longer flashes after an animated page turn
- The status line's **Size** previews as you change it on the expanded shelf and in micro modules
- If MangaDex can't create its download folder, the message says which folder and why
- Spines shelf render glitches under a right-to-left UI fixed
- With a book picked from a flat stack, the shadow down the stack's side no longer breaks off under an overhanging book
- The close X in a module's settings stays its normal size when the title wraps
- A page turn's animation stops at the footer
- Performance improvement for page turns on Spines shelves

# v6.8.0 · 2026-12-06

## New

- **Arrange books** on any Spines shelf, from the shelf editor's **View mode** beside **Face out**. Pick a book on the shelf, then **Face out** or **Lay flat** it whatever the shelf's Face out says, so even a favourite can stand spine out, or **Add ornament…** beside it. The card counts the books set by hand, and its cross resets them
- On a sorted shelf the books keep the shelf's sort, which Arrange names (**Shelf sort: Title**). On a collection's shelf Arrange moves books as before
- **Choose for each book** is gone from the Face out page. Shelves that used it now read **All books** and keep the books you turned or laid flat
- New gesture action **Bookshelf: shuffle face-out books**, for a Spines shelf with Random face out (#626)
- A series box on a Spines shelf fades once every book in it is read, following **Fade finished books** > **Show on spine shelves** (#639)

## MangaDex

- New **Cover in the downloaded file** (Settings > MangaDex, on by default): each volume you download gets its cover as its first page, so it keeps it after Reset book data and in other apps
- If MangaDex refuses a sign-in (it does for API clients made since its 4 December sign-in change), **Sign in…** now says why instead of showing you signed in (#642)
- On the **Downloaded** shelf, a title opened from **Related**, **More like this**, an author, a tag or a search shows its chapters and volumes, instead of "Nothing downloaded yet"
- On the **Downloaded** shelf, each volume and chapter shows its own cover after a restart, not the title's
- Picking another list for a MangaDex shelf under **Source** no longer resets **Series boxes**, **Book sizes** or a **Face out** of **Favorites**

## Fixes

- Series boxes work again on shelves from third-party sources (#640)
- Searching an OPDS catalogue served by calibre 9.18 or later finds the matching books, not the whole library (#636)
- Refreshing an OPDS catalogue fetches its covers again, so a changed cover shows, and **Clear cover cache** clears catalogue covers too (#637)
- With %quote in the top panel, tapping a quote opens the highlight even when it fits, and on templates that show %description only when there is no quote (#599)
- On Android, Bookshelf's cached covers and pack pictures no longer show in the gallery or photo pickers (ones already listed go once the phone restarts)
- Unlocking with a PIN lock no longer leaves a patch of the sleep screen on the shelf (#641)
- With Anti-ghosting set to **Ghostbusters**, dialogs over the shelf flash clean as they close, and going into a series, group, folder or search and back clears the old menu tabs
- Counts in Russian, Ukrainian and Slovak use the right word form for every number (2 to 4 books, for example)
- Selecting a face-out cover on a Spines shelf no longer turns the wallpaper above it paler on colour screens such as the Kobo Libra Colour
- In Arrange, a tap beside a stack of flat books picks the book drawn there, a tap on a page's first book no longer opens an ornament from the next page, and **Add ornament…** on a stacked book puts the ornament after the stack

# v6.7.0 · 2026-12-04

## MangaDex

- **MangaDex shelves**: browse MangaDex from a shelf (Popular, Popular this month, Latest updates, Top rated, Seasonal, Staff picks, Featured by supporters, by tag, search, your follows and reading list when signed in). Volumes or chapters download as CBZ into a MangaDex folder in home, and Japanese manga read right to left. Reading syncs back to your MangaDex account. Turn it on under Settings > MangaDex. Content is Safe only until you change it, and a parent can lock the content level in `settings/bookshelf/mangadex.txt`
- A new MangaDex shelf stands every book face out at one height, with each title as a series box
- Books that aren't on your device yet show a cloud, which changes while one downloads. Download and open shows its progress, and tapping it lets you stop or carry on in the background
- Long-press a MangaDex book for Bookshelf's own book popup, with its description, tags, reading status and download buttons. Downloaded books keep a MangaDex tab beside Edit
- A title's dialog has its related titles, More like this and its authors
- Download ahead fetches the next volumes or chapters while you read
- Five MangaDex modules: **Continue reading**, **New chapters**, **Downloads**, **Reading list** and **Discover**
- The search button on a MangaDex shelf searches MangaDex, and tapping a tag on a MangaDex book opens MangaDex's list for it

## New

- Comics (CBZ, CBR, CB7) with a **ComicInfo.xml** show their own title, writers, series and number, summary and genres instead of the file name (#482)
- Manga are mirrored: comics and EPUBs marked as reading right to left stand as paperbacks with the spine on the right, face out the other way and open from the right, and so do their series boxes. Settings > Advanced > Detect manga turns it off
- Books can **lie flat** on Spines: on a hand-ordered shelf, choose Lay flat from a book's hold menu, and neighbouring flat books pile into a stack you can pick books from.
- A series box can keep its own **box style and colours** on every shelf, set from its hold menu
- Colour settings that go together (a background and its text) are now one row with a single picker and a preview (#386)
- The shelf menu can wrap onto **several rows** instead of turning pages, with optional rounded corners. "Edit shelves" is now "Edit shelf menu" (#514)
- New Settings > Advanced > Performance tweaks > **Anti-ghosting**: Off, Auto (follows KOReader's full refresh rate, as "Use E-ink refresh rate for shelf pages" did) or Ghostbusters, which flashes away ghosting on page turns, shelf switches, closing menus and changing theme
- Face out can pick books **at random** (about 1 in 4, 8, 12 or 20). The same books stay facing out from page to page until you tap Shuffle (#626)
- With %quote in the top panel, tapping a quote too long to show whole opens the whole highlight, with its chapter and page and a View in book button (#599)
- The shelf name dialog has a **Default** button that puts back the name the shelf would give itself
- Marks on face-out covers (bookmark, heart, rating stars) are the same size on every cover, wide ones included, and rating stars wrap onto a second row rather than overlapping

## Fixes

- Books copied over USB (from calibre, for example) show up on their own a few seconds after the shelf opens or you unplug, without a refresh or re-index
- The shelf no longer comes up over a lock screen such as screenlockpin's, or over any other dialog that should stay on top (#635)
- A book with no cover no longer shows a placeholder cover in its book popup, leaving the title and details the full width (#601)
- On Android, Extract page counts works again, where every book came back as "Could not be paginated" (#633)
- On shelves of Kindle Virtual Library books (or another plugin's library), a series box opened again after reading or a restart keeps all its books, not just those in your main library, including Kindle books converted since (#634)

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
