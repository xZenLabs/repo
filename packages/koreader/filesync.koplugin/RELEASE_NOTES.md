# v1.11.4 · 2026-12-25

- Safe mode now also covers uploads and renames: only books, documents and images are accepted. To upload other files, such as a plugin's folder, turn safe mode off. - Thanks to Ugur Celik (@ucsurf) for privately reporting the metadata vulnerability fixed in v1.11.3.

# v1.11.3 · 2026-12-25

- Security fix: reading book metadata no longer runs KOReader sidecar files as code. Updating is recommended.

# v1.11.2 · 2026-12-17

- Bug Fixes and support for SimpleUI customization

# v1.11.1 · 2026-10-12

- Updates health endpoint to read device modal and color support

# v1.11.0 · 2026-09-27

## In-browser text editor

- New **Edit** button in the web UI opens text and config files in a full-screen editor with syntax highlighting for 30+ languages (Lua, JSON, YAML, Markdown, shell, Python, and more). Save in place with the Save button or `Ctrl+S`.
- Files up to 256 KB are editable. Binary files are detected and stay download-only.
- Backup files such as `bookshelf.lua.old` and `notes.lua~` are recognised by their base type.
- Safe mode stays strictly read-only: the Save button is hidden and saves are refused server-side.
- Editor UI strings are machine-translated for the 10 supported languages. Corrections welcome.

Thanks to @imsudip for the contribution (#43, closes #42).
