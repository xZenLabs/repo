# experimental1.1 · 2026-12-22

Second pre-release for v2.0:

1. Option to change day/night mode 
2. Switch the active panel quickly by tapping the separator bar. 
3. Session names

# experimental1.0 · 2026-12-21

## Changes: 

- **Improved divider gestures:** resizing now requires a long press followed by dragging, preventing accidental resizing during page turns. Releasing without moving swaps documents or opens Ink Away, depending on the pressed half.
- **Default orientation:** select an orientation to set as the default. Parallel Reader restores the file manager's original orientation when closed.
- **Saved sessions:** save, reopen, and delete sessions. Up to 30 sessions can be stored (no cover thumbnails).
- **Automatic session recovery:** the last session now resumes automatically on startup, with an option to disable this in settings. Empty panels no longer overwrite the saved session.
- **Open from inside a book:** launch Parallel Reader from the Tools menu. The current book opens in panel 1, followed by the file chooser for panel 2.
- **Cache management:** temporary book copies now live in `cache/parallelreader/` and are cleaned up when closing panels or windows, and on startup.
