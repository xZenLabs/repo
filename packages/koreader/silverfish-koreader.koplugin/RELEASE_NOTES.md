# v2.0.2 · 2026-11-29

- Fixed: **slow page turns** (#8). Silverfish was saving its whole memory during the page turn, and with the sleep
  screen off it did it on almost every page. It now saves in the pause after the page appears. Thanks to tmvu1.
- Books you stopped reading take less room: they keep their main characters and drop the rest of the clues, and
  pick up from there if you go back to them.
- Fixed: after an update, Silverfish could run old and new files together and trip on every screen (thanks to the
  Kobo reader who sent the log). Now it only loads its own files, tells you when KOReader needs a restart or a
  reinstall, and ignores older copies of itself.

**After updating, restart KOReader** (Storefront's "Restart now"), so the old and new files don't run together.

Your creatures keep their progress: the save lives in `koreader/settings/traca.lua`, outside the plugin folder. To update, replace the `silverfish.koplugin` folder (see "Updating and backups" in the README), or update from Storefront.

**Install:** download `silverfish-v2.0.2.zip` below, unzip it, and copy the `silverfish.koplugin` folder into KOReader's `plugins` folder.

# v2.0.1 · 2026-11-28

- New: **Spanish.** The silverfish is now also *la Polilla*, and the Ash Cat *el Gato de Ceniza*: everything they
  say and every screen, in neutral Latin American Spanish. It follows KOReader's language, or choose **Español** in
  the settings. They read books in Spanish too: themes, events, characters, memorable words and the mood of each
  page, tuned on 31 public-domain books. If Spanish is your language and something sounds off, please open an
  issue.
- New: **BookBrood** at the end of the settings (the gear). A lot of you asked for Silverfish on a phone: this page
  tells you about BookBrood, the reading pet I'm building for iPhone and Android, with a QR code to join the
  waitlist from your phone.
- New: **33 niche obsessions.** Besides the big themes (love, war, the sea…), the creature can now fall for
  something narrower: pirates, sermons, robots, the frontier and 29 more, each with its own vocabulary. It also
  reads books more fairly: a niche counts towards its parent theme, and genre tags no longer get lost.
- New: a **fairy-tale influence.** Read Grimm, Andersen or Perrault and the creature starts talking like a
  fairy tale: witches, curses, giants, a third son. Both species have their own lines.
- New: **the blend.** Besides its obsession, the creature carries a theme from the last few weeks of
  reading. The Brood card shows both as tags, **OBSESSION [SPACE] [SERMONS]**, and the Diary shows
  "OBSESSED WITH SPACE + SERMONS".
- The creature writes in its Diary when the company arrives, changes or leaves, and says things only the
  two themes together would make it say: 14 pairs have lines of their own (family + childhood, love + politics…),
  every other pair has mixed lines. About one bubble in ten, on every screen, the Home included.
- Every trait label is now one word, so they fit side by side: **NOCTURNAL** and **DAYTIME** instead of
  NIGHT OWL and EARLY BIRD, and the cat is **UNAFRAID**, **WARY**, **LOYAL**…
- In English, the silverfish is **it**: ITS MEMORIES, *What it noticed*, *in its sleep*, the stage notes
  and the Lineage message. Its mother, grandmother and sisters, and the characters in your books, keep "she".
- Fixed: with **Simple UI**, the Silverfish tab in the bottom bar disappeared after every restart. If you lost it,
  add it once more and it stays.
- Fixed: the counter under the stage says **1 PAGE EATEN** (and **1 PAGE FILED** for the cat), not "1 PAGES".
- Fixed: in English, the sleep screen footer was in Portuguese ("letras comidas"). It now says **letters eaten**.
- Fixed: in **night mode** the creature kept KOReader's inversion and came out in the opposite colours (the lilac
  silverfish turned olive). It now shows its real colours, and, since the page is dark, it gets the white border
  below. The sleep screen keeps its colours as before. Thanks to **titandrive** for the fix (#5).
- Drawings on a background that isn't white, like the Bookshelf shelf: the shadow under the creature darkens what
  is behind it instead of being a gray patch, and the white inside the drawing (eyes, a muzzle, white paws) stays
  white instead of showing the wood. On a very dark background the creature gets a thin white border, so its
  outline doesn't vanish.
- Fixed: "He" at the start of a sentence counted as a character ("I survived He. Barely."). So did short words,
  contractions like *I'd* or *It's*, and words of address like *Friend* or *Stranger*. They no longer do.
- Fixed: with **Simple UI**, the clock in its top bar showed up over the creature's name every minute.
  The creature's screen now repaints itself, so a stray clock lasts a few seconds at most.
- Fixed: a quote that ends its sentence no longer takes a second full stop (“…as I am.”. Noted). The
  Diary summary breaks into two lines when a long theme makes it too wide.

Your creatures keep their progress: the save lives in `koreader/settings/traca.lua`, outside the plugin folder. To update, replace the `silverfish.koplugin` folder (see "Updating and backups" in the README), or update from Storefront.

**Install:** download `silverfish-v2.0.1.zip` below, unzip it, and copy the `silverfish.koplugin` folder into KOReader's `plugins` folder.

# v2.0.0 · 2026-11-07


The silverfish has company. This version brings the brood (more than one creature in the same save, one awake at a
time) and the first new species, the Ash Cat.

The brood and the Ash Cat:

- New: the **brood** (the ☰ menu on the creature's screen → **BROOD**). Your silverfish can share the save with
  other creatures, one awake at a time. A sleeping creature's clock stops: no hunger, no ageing. Your reading
  memory (books, bookshelf, streaks) goes with whoever is awake, and each creature keeps its own stage, mood,
  personality, diary and lineage.
- New: the **Ash Cat**, the second species. Its egg is ready from the start: tap it on the brood screen to hatch
  it, and your silverfish goes to sleep until you wake it again. The cat descends from cats who pulled pages out
  of the furnaces, one at a time, in their teeth. It doesn't eat your pages; it keeps them. It has its own stages
  (egg, kitten, adult, elder), its own stash bar, diary (CELLAR NOTES), achievements, last words and lineage, and
  its own voice for everything the silverfish says: everyday lines, reactions to how you read, the 16 literary
  influences, its temper, the lines it puts together on its own, dreams, chapter comments, comments on your
  highlights and a vocabulary for each theme. It quotes the Rules of the Cellar, which its grandmother taught it.
- New: the **brood screen** shows the awake creature's life (name, species and stage, obsession and marked
  traits, the book you're reading, days, books and generation) and the crew: sleeping creatures, eggs ready to
  hatch and locked slots.
- New: **names.** Give each creature a name (up to 14 characters, or shuffle a suggestion) on the welcome screen,
  after it hatches, or in the settings (**Name…**). The name is the title of its screen.

Screens:

- New drawings for the silverfish and the cat, in black and white and in colour. On a colour screen, the drawings
  and the sleep screen are in colour.
- The **ARCHIVE** button is now a menu (☰): the creature, the brood, the notebook, the diary, achievements and
  the lineage.
- New: a **gear** button at the top of the creature's screen opens the settings. Long-pressing the creature still
  opens them too.
- New: **Open at startup** and **Gesture shortcut** can now be turned on or off in the settings. Before, they
  could only be chosen on the welcome screen.

Home screen:

- New: with Bookshelf 6.1 or newer, the welcome screen's **Home screen card** option also puts the creature on
  Bookshelf's home shelf, so there are no manual steps.
- Bookshelf card, by [AndyHazz](https://github.com/AndyHazz)
  ([pull request](https://github.com/theusmaoliveiras/silverfish-koreader/pull/2)): ready for Bookshelf 6.1.
  The card is drawn once at its own size, refreshes only when the creature or its thought changes (no needless
  e-ink flashes), and sits centred among the covers on a cover shelf. Older Bookshelf versions still work.

Fixes:

- Fixed: with Simple UI 3, the welcome screen's **Home screen card** option didn't put the card on the home
  screen. Now it adds it at the end of the first page, or takes it off.
- Fixed: Silverfish kept counting pages with KOReader's reading statistics turned off (for example by a
  profile). Now it follows that setting.

Your silverfish keeps its progress: an older save opens as a brood with your silverfish awake. To update, replace
the `silverfish.koplugin` folder (see "Updating and backups" in the README), or update from Storefront.

**Install:** download `silverfish-v2.0.0.zip` below, unzip it, and copy the `silverfish.koplugin` folder into KOReader's `plugins` folder.

# v1.1.0 · 2026-10-31

- New: a Silverfish card for the [Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin) plugin. Put it in the top panel or stand it on a shelf among your books. Narrow, it's just the silverfish; wider, it gets a speech bubble with what it's thinking. Tap it to open its screen. Tested with Bookshelf 6.0.4.

Your silverfish keeps its progress: to update, replace the `silverfish.koplugin` folder (see "Updating and backups" in the README), or update from Storefront.

**Install:** download `silverfish-v1.1.0.zip` below, unzip it, and copy the `silverfish.koplugin` folder into KOReader's `plugins` folder.

# v1.0.0 · 2026-10-30

**Lives in your e-reader. Eats what you read. Judges your taste.**

First public release of Silverfish, a KOReader plugin.

### Install

1. Download `silverfish-v1.0.0.zip` below and unzip it.
2. Copy the `silverfish.koplugin` folder into KOReader's `plugins` folder (Kindle: `koreader/plugins/`, Kobo: `.adds/koreader/plugins/`, Android: `koreader/plugins/`).
3. Restart KOReader.

If you tested the beta (`traca.koplugin`), delete that folder first. Your silverfish keeps its progress.

### What's in it

- A silverfish that hatches, eats the pages you read and grows through four stages (nymph, young, adult, elder), with generations and a family lineage.
- A personality shaped by your reading: 16 literary influences, picked up from the text of your books and from their EPUB genre tags, plus traits from your habits.
- It notices characters, words, places and events, comments on chapters and reviews the books you finish.
- Diary, notebook of your highlights, achievements, bookshelf and lineage.
- Sleep screen with dreams about your reading, and a sleeping pose for each stage.
- Optional card and button for the Simple UI plugin.
- English and Portuguese. No AI, no internet.

Tested on KOReader 2026.07.1 on a Kindle Paperwhite 11. Reports from other devices are welcome in Issues.

Full list of changes: [CHANGELOG.md](https://github.com/theusmaoliveiras/silverfish-koreader/blob/main/CHANGELOG.md).
