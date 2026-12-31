# v0.10.1 · 2026-12-31


- On a color screen, the marks of the board are in color, on every board style: the last move, the piece picked and where it can go, a king in check, arrows and circles, the stars of Learn chess, and the inaccuracies, mistakes and blunders of a review and its chart. By @Kile in #8, tested on a Kindle Colorsoft.
- On a color screen, the time at the bottom and the clocks of a game no longer leave their old digits under the new ones, and a page closed over the board leaves less of itself behind. Also by @Kile in #8.

# v0.10.0 · 2026-12-29


- Zen mode in games, a new option of the board, off by default: only the board, with the last move marked, and the clocks. A tap outside the board shows the rest, and another one, or your next move, hides it, without redrawing the board. A draw or a takeback offered, a move to confirm, a lost connection and check still show, and the end of the game brings everything back. In games on Lichess, correspondence and offline games. Asked for by @dejalavidavolar in #1.
- In a live game with a clock, the plates keep the last move, whose turn it is and a draw or takeback offered. They were lost at each update of the clock, up to 10 seconds after they showed.
- Mark the last move in games, a new option of the board, off by default: the square the piece left gets its corners and the one it reached a frame, as in the review, in games on Lichess, correspondence and offline games. Asked for by @laurolima in #5.
- The frame of the last move goes under the piece. With the piece sets as large as the square, such as Cburnett and Merida, it cut the edges of the larger pieces, in the review, commented chapters and broadcasts. Also from @laurolima in #5.

# v0.9.0 · 2026-12-29


- Chinese, in traditional characters as used in Taiwan, for every text of the plugin, Learn chess and the names of the practice lessons, by Masaki (@masaki12214) in #7. Any Chinese setting of KOReader uses it. The texts of the practice chapters stay in English.
- A game against Stockfish, continued later, comes back against Stockfish at its level. Before, it came back against the small engine, at level 1 from level 5 up. Found by Lauro de Lima (@laurolima) in #6.
- On a Kindle, a live game or a running clock left without a touch for longer than KOReader's auto suspend time (15 minutes unless changed) no longer makes its auto suspend spin in a loop that could freeze the e-reader when it went to sleep. The loop is a bug in KOReader, already fixed for its next version.

# v0.8.0 · 2026-11-25


- Boards in color on color e-ink screens: Wood, Green and Blue, with colors made lighter and of a stronger hue than on Lichess, since color e-ink washes them out. On a color screen, Wood is the board of whoever never chose a style; a style you chose stays, gray or not. On a black and white screen they show in the list in gray, as they would only repeat Plain there. If color is turned off in KOReader, a colored board is drawn plain until it is turned on again.

# v0.7.2 · 2026-11-18


- The analysis by the plugin's Stockfish marks far fewer good moves as mistakes. Each move is now judged against the best move of its own position, since the engine on the e-reader favors the side to move, and comparing the position before a move with the one after it made almost every move look like a loss, opening moves included. On 6 games compared with the analysis of Lichess, the moves marked by mistake went from 66 to 15.
- The same game always gets the same marks: every position is searched to the same depth, in place of a fixed time for each.
- Analysis depth: Quick, Normal or Deep, each with about how long a game takes, chosen in the settings, in the offline menu and where the analysis is offered at the end of a game. A deeper analysis makes fewer mistakes and takes longer.
- Beside each player, the pieces that side has more than the other and "+n" for the side ahead, as on Lichess: in games on Lichess, correspondence, offline games, the review and broadcasts. With the same material nothing shows.
- Computer's time, in the offline menu: Normal, Long (5 s) or Very long (15 s) for each move of the strongest level, which plays better with more time. While it thinks for long, its plate says so and the buttons that do nothing meanwhile are drawn in gray. A move with no other choice is played at once.
