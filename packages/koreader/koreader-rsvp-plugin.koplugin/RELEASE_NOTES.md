# v1.0.2 · 2026-12-02

## Installation

Download `fastreader.koplugin.zip` from Assets and extract it into KOReader's
`plugins/` directory. The ZIP contains the `fastreader.koplugin/` folder.
Restart KOReader and enable FastReader in Settings → More Tools → Plugins.

## Changes

- Rename the repository to `fastreader.koplugin` so a Git clone uses the
  directory name expected by KOReader (#12).
- Split the plugin into modules and add unit tests and native KOReader
  integration tests, including a test of the extracted release ZIP (#11).
