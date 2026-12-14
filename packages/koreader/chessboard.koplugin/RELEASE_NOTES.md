# v0.20.0 · 2026-12-14

- **Settings**: a gear, under the three dots (in the split screen, in the drawer behind them), opens the settings.
- **Margins in the split screen**: a top and a bottom margin, in pixels, leave room between the board and the edge of the screen it touches, for a status bar another plugin draws there, such as Bookends (#1). Set each with − and + (hold for bigger steps), or tap the number to type it; Save applies and keeps them for every book, Default values sets them back to 0. The room left is cleared to the page's white.

Install: copy the `chessboard.koplugin` folder to `koreader/plugins/` and restart KOReader, or update it from Storefront or AppStore.

If you enjoy the project, a star on GitHub is much appreciated. Please report bugs at https://github.com/yayoikusama314/chessboard.koplugin/issues

# v0.19.0 · 2026-12-13

- **Play a line from the book**: select the moves of a line in the text and tap "Play on the board" in the selection's menu; they are played from the position on the board, and the board shows the position after them. It works in EPUB books, and in PDF or DjVu books with a text layer. If one move cannot be played, none is, and a message names it. The first time the board is opened, a tip shows how.
- **Undo**: the curved arrow, right of the move button, takes back the last move of the line. Flip moved under the three dots.
- **Editor**: the check mark starts the game from the position set up (lighter while the position cannot be played); back leaves the game as it was, after asking if the position was changed. A tap on a piece like the one chosen takes it away. The eraser is drawn as big as the pieces.

Install: copy the `chessboard.koplugin` folder to `koreader/plugins/` and restart KOReader, or update it from Storefront or AppStore.

If you enjoy the project, a star on GitHub is much appreciated. Please report bugs at https://github.com/FelipeMarelli/chessboard.koplugin/issues

# v0.18.0 · 2026-11-29

- **Variations**: go back and play another move and it becomes a variation; the line played before is kept, and every variation is saved with the book.
- **Chips at a fork**: reaching a position with more than one continuation, its moves show as chips; tap one to follow it. The fork button, left of the arrows, goes back to the last fork.
- **Delete a variation**: the scissors, under the three dots, delete the variation you are in, after asking. Starting over asks too when there are moves.
- **The tree of moves**: in the split screen the moves beside the board are written as in a book, each variation indented on lines of its own with a bar on its left; the floating strip marks the moves that have alternatives.
- **Split screen buttons**: big buttons in a grid beside the board; when the board grows they get smaller and keep their grid, and those that do not fit wait in a drawer behind three dots. The moves and the buttons line up, with a margin from the edge of the screen.
- The editor's palette always shows White's pieces; the color button sets the color placed and the side to move.
- In the split screen the moves go on a box, white in the light look and dark in the dark one.
- The close button moved under the three dots.

Install: copy the `chessboard.koplugin` folder to `koreader/plugins/` and restart KOReader, or update it from Storefront or AppStore.

If you enjoy the project, a star on GitHub is much appreciated. Please report bugs at https://github.com/FelipeMarelli/chessboard.koplugin/issues

# v0.17.1 · 2026-11-22

- Fixed: with the split screen, a PDF or DjVu in KOReader's reflow mode is now reflowed for the book's half, with the text as big as on the whole screen. Before, it was reflowed for the whole screen, so dragging the divider changed nothing and, with the book on the left or right, the page was cut.
- Fixed: with the split screen, dragging the divider keeps the place down a long page (a reflowed one) instead of going back to its top.

Install: copy the `chessboard.koplugin` folder to `koreader/plugins/` and restart KOReader, or update it from Storefront or AppStore.

If you enjoy the project, a star on GitHub is much appreciated. Please report bugs at https://github.com/FelipeMarelli/chessboard.koplugin/issues

# v0.17.0 · 2026-11-22

- **Split screen**: the book on one half of the screen and the board on the other (above or on the left, swappable). Drag the line between them to give either more room. Beside the board, every button at once and several lines of moves. A PDF or DjVu page is shown whole in its half.
- **Dark mode**: the moon button draws the window in dark grays; the sun brings it back light.
- **Analyze on lichess**: the QR code button shows the game full screen as a QR code; scan it to open the whole line on the lichess analysis board.
- **Remembered across books**: split or floating, the divider, the size of the window, and dark or light are kept, also after KOReader restarts.
- **Three dots**: the buttons used less often (size, start over, split, QR code, dark mode) are under a "more" button, so the floating window stays narrow.
- **Move button feedback**: while the finger is on the move button the window frame thickens; a short hint explains how to drag it.
- New look: buttons as cards on a light gray ground, a white frame around the board, rounded held buttons.
- Fixed: with the split screen, KOReader no longer reopens the book by itself after a few idle seconds.

Install: copy the `chessboard.koplugin` folder to `koreader/plugins/` and restart KOReader, or update it from Storefront or AppStore.

If you enjoy the project, a star on GitHub is much appreciated. Please report bugs at https://github.com/FelipeMarelli/chessboard.koplugin/issues
