# v1.0.3 · 2026-12-02

## Changes

- Set any whole-number reading speed from 1 to 1000 WPM. Tap an arrow for a 1 WPM adjustment or enter the speed directly.
- On e-ink, test speeds of 250 WPM and above with a 10-second reading sample. Choose **Keep this speed** to save it. **Back** and the timeout return to the speed picker.
- Round previously saved fractional speeds to the nearest whole WPM on load.

## Installation

Download `fastreader.koplugin.zip` from Assets and extract it into the KOReader `plugins/` directory. Restart KOReader and enable FastReader in **Settings → More Tools → Plugins**.

[Issue #5](https://github.com/karpushchenko/fastreader.koplugin/issues/5)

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
