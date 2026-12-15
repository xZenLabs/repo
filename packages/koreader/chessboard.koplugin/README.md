# Chess Board (`chessboard.koplugin`)

A KOReader plugin for reading chess books: an interactive board that floats **over the page of the book**, so you can follow the games and try variations without leaving the reading.

> **Early version.** It is ready for reading chess books, and more features are on the way. Found a bug or want a feature? Open an issue at https://github.com/FelipeMarelli/chessboard.koplugin/issues — every report helps.

<img src="screenshots/game.png" width="300" alt="A big board over the page, with the moves played below it"/> <img src="screenshots/reading.png" width="300" alt="A small board in a corner, beside the text being read"/>

## Features

- **Floating board over the book**: it does not cover the reader; taps outside the window turn pages and follow links as always.
- **Legal moves only**: tap a piece and its targets are marked; castling, en passant, promotion, check, mate and stalemate.
- **The line of moves**: a strip under the board shows the moves played in book notation, with figurines and the current move in bold. Step back and forward, or jump to the start and the end.
- **Variations**: go back and play another move and it becomes a variation; the line played before is kept. At a fork, its moves show as chips to choose from; one button goes back to the last fork and another deletes the variation you are in.
- **The tree of moves**: in the split screen, the moves beside the board are written as in a book, every variation indented on lines of its own with a bar on its left.
- **Position editor**: set up any position from the book, with the side to move; castling rights are deduced from the pieces.
- **Play a line from the book**: select the moves of a line in the text and tap "Play on the board" in the selection's menu; they are played from the position on the board.
- **Load a diagram from the book**: in books whose diagrams or moves link to lichess, tap one and then "Load on the board" to set up its position, or the game up to that move.
- **Move and resize**: drag the window anywhere and make it as small or big as you like.
- **Peek behind the board**: hold the eye to read the text under the window; lift the finger and the board is back.
- **Analyze on lichess**: a QR code opens the game on the lichess analysis board, on your phone, at the position on the board.
- **Split screen**: the book on one half of the screen and a big board on the other, with big buttons beside it. The text reflows into its half, in EPUB, PDF and every format KOReader reads; drag the line between them to give the text more or less room.
- **Dark mode**: the window drawn in dark grays, for a book read in night mode or just for taste; one tap brings it back light.
- **Made for e-ink**: plain gray squares, sharp Merida pieces at any size, marks that differ by shape and not only by tone, and minimal screen refreshes.
- **Portrait and landscape.**
- **English and Spanish.**

<img src="screenshots/play.png" width="300" alt="A selected pawn and its targets"/> <img src="screenshots/editor.png" width="300" alt="The position editor"/>

<img src="screenshots/split.png" width="300" alt="The screen split: the book above; below, the board and the tree of moves, with the chips of a fork"/> <img src="screenshots/dark.png" width="300" alt="The split screen drawn dark"/>

<img src="screenshots/minimized.png" width="300" alt="The board minimized to a tile in the bottom right corner, the page free to read"/>

## Install

From Storefront or AppStore, searching for "Chess Board". Or by hand: copy the `chessboard.koplugin` folder to `koreader/plugins/` on the reader and restart KOReader.

Developed and tested on KOReader v2026.07.1, on a Kindle Paperwhite.

## Use

With a book open, the board opens and closes from the reader menu, under Tools › "Chess board".

- **Play**: tap a piece, then the target square.
- **Walk the line**: the arrows go back and forward one move; held down, they go to the start and the end.
- **Variations**: go back and play a different move to start a variation; the moves played before stay. Reaching a fork, its moves show as chips: tap one to follow it. The fork button, left of the arrows, goes back to the last fork. The scissors, under the three dots, delete the variation you are in, after asking.
- **More buttons**: the three dots show the buttons used less often, in two rows: edit, start over, delete variation, QR code, dark mode and settings above; flip, size and split screen below, next to back, with close on the right. Back shows the main row again.
- **Move and resize**: drag the move button, the cross of arrows, to take the window somewhere else; while the finger is on it, the window frame thickens. The size button, under the three dots, makes it smaller or bigger.
- **Undo**: the curved arrow, left of the fork button, takes back the last move of the line, one at a time.
- **Flip**: the arrows button, under the three dots, turns the board around.
- **Minimize**: the arrow pointing down to the right, before the three dots, leaves only a small knight in the bottom right corner of the screen, above the status bar, so you can read the page without the board in the way. Drag the knight anywhere else if it covers something; tap it to bring the board back where it was.
- **Peek**: hold the eye, first in the row, to hide the window and read what is under it; it comes back when you lift the finger.
- **Analyze on lichess**: the QR code button, under the three dots, shows the game full screen as a QR code; scan it with your phone to open the whole line on the lichess analysis board, at the position on the board. Tap to close it. Very long games do not fit in a QR code.
- **Set up a position**: the pencil, under the three dots, opens the editor, with the pieces (a tap on a piece like the one chosen takes it away), the side to move, an eraser and a trash can that puts the start position or empties the board. The check mark starts the game from the new position (it is lighter while the position cannot be played); back leaves the game as it was, after asking if the position was changed.
- **Play a line from the book**: select the moves in the text (in an EPUB, or a PDF or DjVu with a text layer) and tap "Play on the board": they are played from the position the board shows, as if played by hand, and the board shows the position after them. Numbers, annotations, figurines and variations between parentheses are understood or skipped; if one move cannot be played, none is, and a message names it.
- **Load a diagram from the book**: some books link each diagram to the lichess analysis board with its position, as Gambit's do; others, such as the PDFs made with chess-viewer, link every move and diagram to the game up to it. Tap one: KOReader's link dialog has "Load on the board", which starts a new game from that position, or with that game's moves at that move, the board turned as lichess would show it. If the game on the board has moves, it asks first.
- **Start over**: the trash can, under the three dots, goes back to the start position, after asking if there are moves.
- **Dark mode**: the moon, under the three dots, draws the window in dark grays; the sun draws it light again.
- **Split the screen**: the split button, under the three dots, puts the book on one half of the screen and the board on the other: the book above in portrait, on the left in landscape. Drag the line between them to move it. In the split screen the buttons are big, in a grid beside the board; those that do not fit wait behind three dots, and the swap button puts the book and the board the other way round, and the window button takes the board back over the page. Above the buttons, the tree of moves takes every line that fits. A PDF or DjVu page is shown whole in its half, and with its own zoom again when the board floats.
- **Settings**: the gear, under the three dots (in the split screen, in the drawer behind them), opens the settings. The top and bottom margins leave room, in the split screen, between the board and the edge of the screen it touches, for a status bar another plugin draws there, such as Bookends. Set each in pixels with - and + (hold for bigger steps), or tap the number to type it; Save applies and keeps them, Default values sets them back to 0.
- **Remembered**: split or floating, where the line between book and board is, the size of the window, dark or light, and the margins are kept for every book, also after KOReader restarts. Each book still opens with the board closed.

## Like it?

If you enjoy the project, leave it a star on [GitHub](https://github.com/FelipeMarelli/chessboard.koplugin): it is much appreciated.

## License

Copyright (C) 2026 Felipe Marelli.

This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License, version 3, the same as KOReader. It comes with no warranty. See `LICENSE`, also included in the plugin folder.

The files listed below keep the license of their origin.

### Third-party code and graphics

| What | Origin | License |
|---|---|---|
| `chessboard.koplugin/chess/rules.lua` | `ink_knight/chess.lua` from [Ink Knight](https://github.com/beater-studios/ink_knight.koplugin), commit `601acd2`, © 2026 Beater Studios. Modified: names, strict FEN reading, move number, notation with the piece letter apart, position validation; what was specific to Ink Knight games was removed. | GPL-3.0, version 3 only (`chess/LICENSE-GPL-3.0`). Combinable with AGPL-3.0 under section 13 of both. The names "Ink Knight" and "Beater Studios" are not licensed (section 7(e)). |
| `spec/inkknight_rules_spec.lua`, `spec/perft_spec.lua` | `tests/chess_spec.lua` and `tests/perft_spec.lua` from Ink Knight, same commit, adapted. Not in the package. | GPL-3.0, version 3 only. |
| `chessboard.koplugin/assets/pieces/merida/*.svg` | Merida pieces by Armando Hernandez Marroquin, taken unchanged from [lichess](https://github.com/lichess-org/lila), commit `8f16c30`, folder `public/piece/merida`. | GPL-2.0 or later according to lichess's `COPYING.md`; used under GPL-3.0, combinable with AGPL-3.0. |
| `chessboard.koplugin/assets/icons/*.svg` | [Lucide](https://lucide.dev), package `lucide-static` v0.460.0: `arrow-down-up`, `minimize-2`, `move`, `x`, `trash-2`, `arrow-left`, `chevron-left`, `chevron-right`, `minus`, `plus`, `eraser`, `eye`, `square-split-vertical`, `flip-vertical-2`, `flip-horizontal-2`, `picture-in-picture-2`, `qr-code`, `ellipsis`, `moon`, `sun`, `git-fork`, `scissors`, `check`, `undo-2`, `settings` and `arrow-down-right`. Modified: `stroke="currentColor"` becomes black. | ISC (`assets/icons/LICENSE-lucide`); parts from Feather, MIT. Compatible with AGPL-3.0. |
| `screenshots/*.png` | Taken in the KOReader emulator over *Chess Fundamentals* by José Raúl Capablanca (1921), from [Project Gutenberg](https://www.gutenberg.org/ebooks/33870). | The book is in the public domain. |
| `spec/perft/*.perft` | [scalachess](https://github.com/lichess-org/scalachess), commit `fbb8f2c`, via Ink Knight. Collected from chessprogramming.org and the Ethereal engine. | MIT (`spec/perft/LICENSE-scalachess`). |
