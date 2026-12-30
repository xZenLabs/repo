# v0.3.0 · 2026-12-25

Edit your notes on the e-reader and send the changes back to GitHub.

- **Edit, create and delete notes** right on the device: from the **Git Notes** menu or with a long press in the file manager.
- **Work offline.** Changes wait on the device and go to GitHub with the next synchronization.
- **Changes on both sides are kept.** If a note was changed on the device and on GitHub in different places, the changes are merged. If they touch the same place, the plugin asks which version to keep.
- **Unsent changes** in the menu of a repository shows what is waiting and lets you cancel a change.
- A repository renamed on GitHub keeps synchronizing under its new name.
- Only `.md` notes can be edited. Images, PDF, EPUB, FB2, DjVu, DOCX and HTML files are downloaded and opened as before.

**To send changes,** the token needs the **Contents: Read and write** permission. You can change it in the settings of your current token on GitHub, there is no need to enter the token again. Reading works as before.

**Install or upgrade:** download `gitnotes.koplugin.zip` below, unpack it into the `plugins` folder of KOReader, replacing the old version, and restart KOReader. Settings, notes and bookmarks stay. Requires KOReader v2026.07.1 or newer.

# v0.2.1 · 2026-12-23

Fixes for notes, links and interrupted syncs.

- Notes keep all their text: a note that starts with `---` no longer loses its beginning, `%%` comments are hidden in lists and quotes, and formulas stay whole.
- Code blocks inside lists and inline code that spans several lines are shown as code.
- More links work: links with encoded characters, links to headings inside lists and quotes, and links to anchors written by hand.
- Notes and the list of synchronized files are better protected from a power loss during a sync. Notes that an earlier power loss left empty are downloaded again.
- When the device runs out of space, the old note is kept.
- Syncs use less traffic, and public repositories without a token no longer run into the GitHub request limit so soon.
- When GitHub denies access, the message explains that the token may be the reason. Repository owners with `_` in the name are accepted.

**Install or upgrade:** download `gitnotes.koplugin.zip` below, unpack it into the `plugins` folder of KOReader, replacing the old version, and restart KOReader. Settings, notes and bookmarks stay. Requires KOReader v2026.07.1 or newer.

# v0.2.0 · 2026-12-21

Git Notes now syncs several GitHub repositories.

- Add as many repositories as you need: each one gets its own subfolder in the notes folder, its own branch and its own token.
- Tap **Synchronize all**, or **Synchronize** in the menu of one repository. The summary shows each repository separately.
- Links between files work within one repository.
- When GitHub has few requests left for you, a sync with many changes downloads one archive instead of single files.
- Besides `.md` notes, images, PDF, EPUB, FB2, DjVu, DOCX documents and HTML pages are downloaded and opened, as before.

**Upgrading from v0.1.0:** the repository, the branch and the token move over by themselves. The notes downloaded by v0.1.0 lie right in the notes folder and open as plain `.md` from now on. To keep their bookmarks and highlights, move them into the folder of the repository before the first sync: **Open notes folder** in the repository menu creates it, and **Status** shows its exact name. Then tap **Synchronize all**: files that did not change are kept and not downloaded again. Or delete the old notes and sync from scratch.

**Install:** download `gitnotes.koplugin.zip` below, unpack it into the `plugins` folder of KOReader and restart KOReader. Requires KOReader v2026.07.1 or newer.

**Not yet:** notes are read-only; formulas and diagrams are shown as text.

# v0.1.0 · 2026-12-19

First release. Git Notes brings Markdown notes from a GitHub repository to KOReader and shows them the way they look in Obsidian.

- One tap syncs only the changed files; a large first sync comes as a single archive.
- Wikilinks, links to headings, embedded images, callouts, properties, checkboxes, highlights, footnotes and tables are shown.
- Not only notes: images, PDF, EPUB, FB2, DjVu, DOCX documents and HTML pages from the repository are downloaded too, and documents open from a link in a note.
- Notes stay plain `.md` files and are read offline; KOReader keeps your bookmarks and highlights.
- Public repositories work without a token; a private one needs a read-only token, set from the menu or as a file.
- The interface is in English and Russian.

**Install:** download `gitnotes.koplugin.zip` below, unpack it into the `plugins` folder of KOReader and restart KOReader. Requires KOReader v2026.07.1 or newer.

**Not yet:** notes are read-only; formulas and diagrams are shown as text.
