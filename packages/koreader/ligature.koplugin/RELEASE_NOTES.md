# v1.0.3 · 2026-12-08

A new Undo box and two fixes for Ligature 1.0.2.

- after a slide left from ⌫ deletes words, the middle of the suggestion
  row shows Undo, and a tap puts the words back
- after a swipe, a flick or a hold on ⌫ followed by a tap on ⌫ no longer
  deletes the wrong text
- the suggestion row no longer shows old suggestions when the keyboard
  opens again

### Installing

Unzip `ligature.koplugin.zip`, copy the `ligature.koplugin` folder into KOReader's `plugins` folder (`koreader/plugins` on a Kindle over USB) and restart KOReader.

# v1.0.2 · 2026-10-29

Fixes for Ligature 1.0.1.

- the dictionaries of the ten languages besides English no longer suggest
  English words, which came up in Portuguese as "the" and "you"; update
  them under Manage dictionaries
- loads when another plugin has changed KOReader's keyboard first, as
  Appearance before 1.9.0 did; Ligature fell back to KOReader's own
  keyboard then
- swipes are a little quicker on the Kindle, with less memory used for
  each one

### Installing

Unzip `ligature.koplugin.zip`, copy the `ligature.koplugin` folder into KOReader's `plugins` folder (`koreader/plugins` on a Kindle over USB) and restart KOReader.

# v1.0.1 · 2026-10-12

Fixes for Ligature 1.0.0.

- no longer crashes KOReader when typing in another plugin's text box,
  such as Ink-Away's: a space after a swiped word closed KOReader
- swipes use every touch point, not every other one
- moving the cursor with the arrow keys or a slide along space after a
  swipe no longer makes backspace delete the wrong text

### Installing

Unzip `ligature.koplugin.zip`, copy the `ligature.koplugin` folder into KOReader's `plugins` folder (`koreader/plugins` on a Kindle over USB) and restart KOReader.

# v1.0.0 · 2026-10-05

Swipe typing for KOReader, tuned for e-ink and one-handed use. Learns your words and where your thumb lands.

First release as Ligature, which supersedes Tapless 0.4.0.

- far more swipes recognised: long words by the shape of the whole swipe, swipes that start on the next key, cut corners and double letters
- learns the words you use, word pairs for each language and where your thumb lands
- word completions while tapping
- one-handed keyboard that moves, resizes and remembers its place
- languages picked on first run: English comes with the plugin, the other 10 are downloaded
- thin grey swipe trail that also shows in night mode
- hold a suggestion to block it; offensive words ranked down
- contractions typed with their apostrophes
- backspace after a swipe deletes the whole word; slide left to delete more
- a second finger no longer cuts a swipe short

### Installing

Unzip `ligature.koplugin.zip`, copy the `ligature.koplugin` folder into KOReader's `plugins` folder (`koreader/plugins` on a Kindle over USB) and restart KOReader.
