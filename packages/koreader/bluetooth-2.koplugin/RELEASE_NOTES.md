# v1.7.0 · 2026-09-25

No change on the device. The simulations used to check each fix during
v1.3.0�v1.6.0, which lived only in working sessions, are now a test suite that
runs on every push.

### Added

- **`tests/`**, run with `sh tests/run.sh` (needs `luajit` and `busybox`). Two
  suites, each printing a transcript that must match `tests/expected/`:
  - **Lua**, against a fake KOReader: `device.conf` parsing, replays of real
    `evtest` captures through press pairing, invert and the third button,
    startup, resume, RePair and Reconnect outcomes, the preference for the
    Free3, the fd guard, a dead controller, the menu, and the Wi-Fi
    requirement.
  - **Shell**, under busybox against a fake Kobo: `lib.sh`'s exact name
    matching and bond wait, `connect.sh`'s outcomes and its hand-over to
    `repair.sh`, `repair.sh`'s scan rounds, retries and give-ups (including a
    Free3 that ignores pages for 45 s), `on.sh`'s bring-up and retry, `off.sh`
    and `info.sh`.
  `sh tests/run.sh --update` records a change after its diff has been read.
  Breaking press pairing or shortening RePair's window both fail the suite.
  (#57)
- **A Tests workflow** runs the suite on Ubuntu with busybox's applets first on
  `PATH`, so the scripts meet the same tools as on the Kobo. Lint covers the
  test scripts.

# v1.6.0 · 2026-09-25

The plugin now installs from a release zip into any KOReader plugins folder,
shows up properly in KOReader's plugin manager, and ships only what runs on the
device. Why Bluetooth needs Wi-Fi is now known and explained. Confirmed on the
Sage (KOReader v2026.03).

**Upgrading:** unzip `bluetooth.koplugin.zip` from the release into KOReader's
`plugins` folder, over the old one. Keep a copy of `device.conf` first if you
edited it. `uhid/` and `device.lua.patch` from older installs can be deleted.

### Added

- **A release zip**, `bluetooth.koplugin.zip`, built by CI when a release is
  published: the Lua and shell files, `device.conf`, `LICENSE`, `DISCLAIMER`
  and the readme, in a folder named exactly `bluetooth.koplugin`. GitHub's
  *Download ZIP* names the folder `bluetooth.koplugin-main`, which KOReader
  silently never loads. (#43)
- **`_meta.lua`**, so KOReader's plugin manager shows a name and description,
  and can disable the plugin and enable it again. Disabling it from the manager
  used to do nothing, since the plugin's name didn't match its folder. (#41)

### Changed

- **Any install location works.** The plugin finds its own folder instead of
  assuming `/mnt/onboard/.adds/koreader/plugins/`. Anywhere else, every script
  used to fail with "could not run". (#36, #39)
- **Toggle Bluetooth explains its Wi-Fi requirement.** Bluetooth shares the
  Sage's chip with Wi-Fi, and KOReader's Wi-Fi off powers the whole chip down,
  so the requirement is real. The check now asks KOReader whether Wi-Fi is on,
  instead of grepping `iwconfig`. (#42)
- **Bluetooth info says why** it can't read the controller or the chip, rather
  than claiming Bluetooth is off.

### Removed

- `uhid/` (a kernel module built for a Kobo Libra 2) and `device.lua.patch`,
  inherited from upstream and never used on the Sage, where uhid is built into
  the kernel. (#43)

### Internal

- `main.lua` is split into `bluetooth_config`, `bluetooth_buttons`,
  `bluetooth_stack`, `bluetooth_input` and `bluetooth_watcher`; `main.lua`
  keeps the plugin class, the menu and the handlers. Behaviour is unchanged,
  checked with a harness of 26 scenarios that gave the same transcript before
  and after. (#56)
- Lint checks every Lua file.

### Documented

- HANDOFF and the readme record that turning Wi-Fi off, or back on, drops the
  remote with nothing noticing. HISTORY records the attempt to run Bluetooth
  with Wi-Fi off: it worked by hand but not through the plugin, and was
  dropped.

# v1.5.0 · 2026-09-25

Bluetooth now goes off when the Kobo sleeps and comes back when it wakes, and
the remote reconnects on its own after a night's sleep. Holding a button turns
one page, and a quick double-tap turns two. Turning Bluetooth on no longer
needs a retry, and RePair works first time with the Free3. All confirmed on the
Sage (KOReader v2026.03).

**Upgrading:** copy the whole folder. Nothing to re-pair or reconfigure.

### Added

- **Bluetooth off for suspend, back on waking.** Left running across a
  suspend, the serial link to the chip died, and no remote worked until a
  manual toggle. The plugin now turns Bluetooth off as the Kobo sleeps and
  brings it back in the background when it wakes, the way KOReader treats
  Wi-Fi. A controller found dead anyway is restarted, at most every five
  minutes. Confirmed across a night's sleep. (#29)
- **Quick reconnects after Bluetooth comes up.** For two minutes after
  startup, waking, a restart or a toggle, a missing remote is dialled every
  10 s instead of every minute. After a night's sleep the Free3 was switched on
  just after the attempt made on waking, and waited another minute.
- **Bluetooth info** in the menu: the device, whether Bluetooth is on, the
  controller's manufacturer, Bluetooth version, bus and address, the chip as
  the Wi-Fi driver names it, and the BlueZ version. (#50)

### Changed

- **One page per press, however long it is held.** Both remotes send each
  press's code twice: the Free3 both at press, the Kobo Remote at press and
  again at release. The plugin acts on the first and ignores the second. The
  old 0.5 s debounce turned two pages for a Kobo Remote press held longer than
  that, and dropped the second page of a Free3 double-tap. (#31)
- **RePair leaves a working remote alone.** If the remote is connected, paired
  and delivering input, RePair says so and keeps the bond. To re-pair anyway,
  switch the remote off, wait 20 seconds, and choose RePair.
- **RePair waits for the Free3.** A connected Free3 dropped by a re-pair
  ignores the Kobo for about 45 s. RePair now scans for up to 20 s, gives the
  pair 20 s instead of 5, and retries for up to 90 s, so it no longer needs a
  second try.
- **Messages can be translated.** Popup and menu strings are built as whole
  sentences with placeholders. (#52)

### Fixed

- **`on.sh` failed on its first attempt** when Bluetooth was already on, and
  sometimes at startup. It checked `hci0` before `bluetoothd` had powered it,
  slept fixed times that a slow attach outlasted, started a new attach while
  the old one was still exiting, and held the radio off too briefly for a chip
  that had been running. It now waits for each step, and retries the whole
  bring-up once if `hci0` stays down. The attach log goes to `crash.log` when
  it does. (#49)
- **The reader froze for up to 5 s** while waiting for a remote's input device.
  The wait now yields to the UI. (#33)
- **The background reconnect could spoil a RePair.** It dialled the Free3 in the
  middle of RePair's scan, and the pairing that followed left no bond. The
  watcher now stands aside during a menu Reconnect or RePair.
- **A missing `device.conf` stopped the scripts** instead of falling back to
  both remotes.

### Internal

- Dead upstream code removed from `main.lua`, and its indentation evened out.
  (#51)
- `repair.sh`, `off.sh` and `lib.sh` tidied; `repair.sh` polls for the
  controller's power state instead of sleeping. (#53)
- The CI workflow's actions are pinned to commit SHAs. (#54)

### Documented

- HANDOFF is now the current design only, and a new `docs/HISTORY.md` holds the
  dead ends and how each fix was found. The readme's *What's different here*
  covers the two remotes, startup, suspend and press pairing, and CREDITS the
  Free3 and the KOReader internals the plugin relies on. (#55)

# v1.4.0 · 2026-09-24

A second remote: the Hanlinyue Free3 in P mode works alongside the official
Kobo Remote. Either one turns pages, and the Free3 is preferred when both are
around. Bluetooth now comes up by itself when KOReader starts and connects in
the background. Its menu moves up beside Network and gains options to invert
the buttons, to assign the Free3's third button, and to turn startup off. All
confirmed on the Sage (KOReader v2026.03).

**Upgrading:** copy the whole folder. `device.conf` now lists remotes as
`BT_DEVICE_NAMES="Free3-P|Kobo Remote"`. An old one naming a single
`BT_DEVICE_NAME` still works. Pair the Free3 once with **RePair → Free3-P**.

### Added

- **Hanlinyue Free3 support.** Set the switch to P and the mode to Up and
  Down. It then sends exactly the Kobo Remote's codes, so the top key turns
  back and the middle key forward. It is classic Bluetooth, keeps its bond
  through power-offs, and needs no re-pair after being switched off. (#45)
- **Both remotes at once.** `device.conf` lists remotes in order of
  preference, and every listed remote that is connected turns pages. *Reconnect
  to Device* and the background reconnect try them in order. While a remote
  earlier in the list is missing, it is dialled about once a minute even if a
  later one is connected — so switching the Free3 on takes over from the Kobo
  Remote without a menu tap. (#45)
- **RePair is a submenu** with one entry per remote, since a re-pair removes
  that remote's bond first. Success messages name the remote.
- **Bluetooth at startup**, on by default. *Turn on Bluetooth at startup* runs
  `on.sh` quietly a few seconds after KOReader starts, unless Bluetooth is
  already up, and the watcher then connects the first remote that answers. It
  never re-pairs by itself.
- **Invert page-turn buttons**, for any remote. Takes effect immediately.
- **Third button (Free3)** opens KOReader's own action picker, the one
  gestures use. The chosen actions run when the Free3's bottom key is pressed.

### Changed

- **The Bluetooth menu sits on the settings tab directly below Network**,
  instead of inside it.
- **Toggle Bluetooth connects instead of re-pairing.** It used to remove and
  rebuild the bond every time; a remote whose bond is really gone is still
  handed to a re-pair.
- **Messages are short.** The scripts print only outcomes. `bluetoothctl`'s own
  output goes to `crash.log`, tagged `[bluetooth]`. A failed re-pair used to
  fill the screen with scan results for every device in range. It now shows
  the first error and the bond state.

### Fixed

- **A late close could shut the other remote.** When a remote's input device
  vanished, KOReader closed its fd itself but kept the path → fd entry. The
  plugin's own close then hit whatever held that fd number by then, which on
  the Sage was the other remote: connected, and turning no pages until
  *Refresh Device Input*. The plugin now closes an fd only while it still
  refers to that device. (#48)
- **Background runs were cancelled by taps.** The unattended reconnect, and
  now the startup run, sat behind Trapper's invisible trap widget, which any
  tap dismisses. At startup both were cancelled together, and their scripts
  ran on unsupervised. They now cannot be dismissed, and taps go to the reader.
  This was the "one unexplained silent reconnect failure". (#30)
- **The watcher raced `on.sh`.** `hci0` appears partway through bringing the
  stack up, so the watcher started a reconnect while `bluetoothd` was still
  being restarted. It now waits for `on.sh`.
- **`device.conf` was read differently by `main.lua` and the scripts.** With an
  old name kept as a comment, the scripts paired one remote while `main.lua`
  opened the other. Both now skip comments and take the last assignment.

### Documented

- HANDOFF records the Free3's behaviour, confirmed on the device: its three
  names, classic HID, one input device, codes per mode, no auto-repeat, and no
  self-reconnect.
- HANDOFF also covers the Trapper and input-backend mechanisms behind #47, #48
  and #30. It corrects an old claim that `evtest` and KOReader report
  different scancodes: `70051` and `458833` are the same value in hex and
  decimal.

# v1.3.0 · 2026-09-23

The remote turns pages again after a fresh pairing, USB share works with
Bluetooth on, and toggling Bluetooth no longer leaves the screen stuck until
it is tapped. Underneath, the scripts now say "connected" only when the bond
really is there, pick the remote by its exact name, and are linted in CI. All
of it confirmed on the Sage.

**Upgrading:** copy the whole folder. `connect.sh` and `repair.sh` now source
a new `lib.sh` and fail without it.

### Fixed

- **Connected, but no page turns.** BlueZ creates two input devices named
  `Kobo Remote` on every fresh pairing, and only one of them delivers button
  presses. The plugin opened the first match, which on the Sage was the dead
  one, so the remote showed `Connection successful!` and did nothing. Every
  device with the remote's name is opened now; a dead one costs nothing to
  hold. The watcher reconciles them path by path, so a live device is not
  dropped when a sibling changes. Why BlueZ makes two is not established.
  (#46)
- **The screen stuck on toggle, off and on.** KOReader's `Trapper` treats a
  script as finished once output is waiting on the pipe, then reads the rest
  with a blocking read on the UI thread. `off.sh` prints nothing, so it never
  counted as finished and its message stayed up until tapped. `repair.sh`
  prints as it goes, so its first line counted as finished and the rest of
  the re-pair froze the reader. The shell now collects each script's output
  and hands it over in one piece at exit. (#47)
- **USB share refused to start** with `Filesystem is busy! Offending
  processes: rtk_hciattach, bluetoothd`. `on.sh` started both daemons from the
  plugin folder, so their working directory held `/mnt/onboard` busy. They
  start from `/` now. An open SSH session still blocks USB share, because
  KOReader's `dropbear` runs from `/mnt/onboard`. (#44)
- **`repair.sh` reported success on `bluetoothctl`'s word.** A connect says
  `Connection successful` in the `Connected: yes` / `Paired: no` state, and a
  failed pair or trust went unnoticed. On the path that has already removed
  the old bond, that was the least verified outcome of all. It now reports
  success only once `Paired: yes` and `Connected: yes` both hold, sharing
  `connect.sh`'s bond poll (now `wait_for_bond` in `lib.sh`). (#32)
- **The remote was picked by substring.** Any device whose name contained
  `Kobo Remote` matched, and two matches made a two-line address that
  `bluetoothctl` rejected with an unrelated-looking error. The scripts and
  `main.lua` now compare the whole name. (#35)
- `connect.sh` and `repair.sh` declared `#!/bin/bash`, which stock Kobo
  firmware lacks. They declare `/bin/sh`, which is what always ran them. (#37)

### Changed

- `bluetoothd` no longer runs with `-d`. Debug output wrapped `/var/log`, a
  16 KB tmpfs, within seconds, and cost wakeups for a log nobody could read.
  HANDOFF §8 has the command for a debug daemon logging somewhere with room.
  (#34)
- `repair.sh` uses a shell function instead of a command stored in a string,
  and a `for` loop instead of a piped `while read`. The `sleep 2` after its
  scan is gone: the scan was measured at the full 5 s, and discovery stops
  when `timeout` ends `bluetoothctl`, so the sleep ran with discovery already
  off. A re-pair is 2 s shorter. (#38)

### Added

- CI runs shellcheck (as `sh`, following sourced files) over the scripts and
  luacheck over `main.lua` on every push. (#40)
