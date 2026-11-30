# v2.30.0 · 2026-11-30

CBDB comes with the plugin (#91)
- The CBDB dictionary (398 well-known people, 25,667 office titles, 33,323 book titles, 8.4 MB) is
  now in the release zip, in the plugin's `data/cbdb/`, so you no longer build it yourself. It is
  built from CBDB's standalone release CBDB_20250520 and licensed CC BY-NC-SA 4.0 (non-commercial,
  share-alike), not under the plugin's GPL; `data/cbdb/LICENSE.txt` credits CBDB (Harvard
  University, Academia Sinica, Peking University), names the release and its checksum, and lists
  what we changed. Status names the licence and the release.
- A `chinesehelper-cbdb.sqlite` you built before, in KOReader's data folder, is no longer read,
  and Status says you can delete it. The entries are the same as 2.29.1's.
- `tools/build_optional.py` no longer builds CBDB (`--all` is gone; `--only` takes `xinhua` and
  `moegirl`). `tools/build_cbdb.py` builds the bundled file and its `LICENSE.txt` for a release.
- README: CBDB is listed as bundled everywhere, with its licence and changes under
  [CBDB](https://github.com/scartoon/koreader-chinese-helper#cbdb).

# v2.29.1 · 2026-11-30

- `tools/build_cbdb.py`: office glosses that CBDB cut at 50 characters are completed from a longer
  gloss of the same title (or the only one in CBDB) where there is one (同中书门下平章事, Tang:
  "Jointly Manager of Affairs with the Secretariat-Chancellery", not "...Secretariat-Ch"), and
  end in "…" where they are visibly cut. Stray "=" and "/" at the end of glosses are gone
  (392 office titles change; rebuild the CBDB file to get them) (#89).
- `tools/build_cbdb.py` builds from CBDB's standalone release CBDB_20250520 (146 MB download,
  1.75 GB unpacked, into `build/sources/cbdb-standalone/`) instead of the newest weekly snapshot,
  because only data within the standalone release is CC BY-NC-SA 4.0 and may be adapted. It stops
  on any copy whose people count isn't the standalone release's (649,533), and the file's `meta`
  names the release, the licence and what the build changes. The file now has 398 people (was 381,
  none lost), 25,667 office titles (was 25,822) and 33,323 book titles (was 35,297); in the 52
  test books, 45 of 6,979 《》 book-title taps lose their entry. Rebuild the CBDB file to get
  it (#92).

# v2.29.0 · 2026-11-26


CBDB: well-known people, office titles of every dynasty, book titles (#87)
- `tools/build_cbdb.py` builds a new CBDB file (8.7 MB, still your own file, never shared): 381
  well-known people (dates, 字, 號, 諡, home town, 進士 year), 25,822 office titles of three or more
  characters from every dynasty (with CBDB's English), and 35,297 book titles. Until now it held
  2,900 Ming office titles. Rebuild it to get the new entries; Status says so for an old file.
- What is in it was decided by testing CBDB on 150,000 simulated taps in 50 books and judging
  1,358 matches in context (`tools/measure_cbdb.py`). People are those another dictionary also
  knows (69 of 70 right), office titles leave out modern ones like 副总裁 (93% right), and book
  titles show only when the tapped text is exactly a title in 《》 (109 of 109). Alternative names
  (字, 號), places and lesser-known people were left out: CBDB has ordinary words among them
  (知道 is somebody's 字), so they were mostly wrong.
- CBDB entries show only where the word fits the plugin's word segmentation (not 试百户 inside
  考试百户).
- Readings take their tones from CC-CEDICT, matched to CBDB's toneless pinyin (王安石 Wáng
  Ānshí; 单 Shàn as a surname); CBDB's own letters stay where nothing settles a tone.
- In menus and on Status, "CBDB office titles" is now just "CBDB".

CBDB on by default, right after CC-CEDICT, even for words CC-CEDICT has (#88)
- With the CBDB file installed, CBDB's entry now comes right after CC-CEDICT's for the same word,
  collapsed like MOE Always and before MOE's own Always entry: 王安石's dates, 字, 號, home town
  and 進士 year under CC-CEDICT's one line. With **Words first**, each word's CBDB entry follows
  its CC-CEDICT entry; in **Classical mode** the 文言 entry stays at the top.
- A new **CBDB** item under CBDB's switch in the **Dictionaries** menu: off / fallback (only words
  CC-CEDICT lacks, as before) / always (the default). Status shows the mode.
- CBDB is now first in the order after CC-CEDICT. **If you had saved your own order, CBDB is moved
  to its front once**; the rest of your order is kept, and you can move CBDB back with **Order**.
- About 6 taps in 1,000 get a CBDB entry in the books it was tested on.

# v2.28.0 · 2026-11-26


MOE's dictionaries come with the plugin, unmodified (#86)
- 教育部《重編國語辭典修訂本》 and 《成語典》 are now in the release zip (`data/moe/`): nothing to
  build. They come straight from MOE's own downloads (2026-09-29), not g0v/moedict-data, and hold
  every record and every field exactly as MOE publishes them. They ship with MOE's usage notes
  (使用說明) and a `LICENSE.txt` with the CC BY-ND 3.0 TW licence and MOE's attribution, which
  Status also shows.
- MOE's text is always shown as MOE writes it, in traditional characters. **Dictionary text:
  Simplified** no longer applies to MOE or the 成語典, since the licence doesn't allow changing
  them.
- A MOE definition now shows MOE's whole definition field, line by line: part-of-speech labels
  ([名]), sense numbers, examples and quotations (until now: the bare sense from g0v's copy).
  Collapsed to two lines under MOE Always, as before.
- A related idiom's short line keeps MOE's own punctuation: 即「胸有成竹」。比喻處事有定見。
  (it was 即「胸有成竹」：比喻…). A line of the 成語典 holding one of MOE's image codes
  (&25cd1.jpg;) is now left out instead of shown as code (31 idioms).
- MOE files you built yourself (`chinesehelper-moe.sqlite`, `chinesehelper-idioms.sqlite` in
  KOReader's data folder) are no longer read. Status says they can be deleted.
  `tools/build_idioms.py` is gone; `tools/build_moe.py` now builds the bundled folder.
- Sizes: release zip 23.4 MB → 57.7 MB; `data/moe/moe.sqlite` 78.6 MB unzipped (the two
  self-built files were 45.2 MB and 36.3 MB); the main database is unchanged.
- Entries: 重編國語辭典 163,909 records, all of them in the file (before: 153,041 rows kept from
  g0v's copy). The popup looks up 153,140, 90,519 of them for words CC-CEDICT lacks (before:
  90,501); everyday combinations and headwords that are not 1–8 Han characters stay in the file
  but are not looked up, as before. 成語典 5,489 records, 5,474 looked up, 3,705 for idioms
  CC-CEDICT lacks (before: 5,473 and 3,704).
- The reading tables are unchanged: MOE still never decides the pinyin drawn.

# v2.27.0 · 2026-11-25


Learner-mode accuracy on the reader's own books (#35)
- Measured: 300 random occurrences of characters with several readings, from 10 held-out
  books, judged by Claude. About 98.7% get the right letters and tone; 94.0% counting pairs
  (得 *de/děi*) and neutral-tone differences as wrong. The README's Accuracy section has the
  details.
- Fixed the four errors it found: 咳咳 (a cough) *ké ké*, adverb + 地点头 *de diǎn tóu*, the
  rank title 五大夫 *wǔ dà fū*, and the name 李泌 *Lǐ Bì*.
- g2pW (a neural model) was compared over 262,634 sampled occurrences. Most of its
  disagreements were its own Taiwan readings (和 *hàn*, 包括 *guā*), so no other fixes came from it.
