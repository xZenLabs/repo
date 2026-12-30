# v2.2.8 · 2026-12-30

Fixes buttons set to **Back**, reported in #7.

### Fixed

- **A Back button now closes pop-ups and menus.** Pressing it while a message or menu was open did nothing. It now acts exactly like KOReader's own Back key.
- **Back now works in the file manager.** You could bind it there, but pressing it did nothing.

### Upgrading

Existing Back buttons pick this up automatically; there's no need to set them up again. If you mapped a button to Back in KOReader's `event_map.lua` to work around this, you can remove that line and bind the button in Bluetooth Configurator instead.

A button that does Back together with another action works as before, so it won't close pop-ups.

Thanks to @druss67 for the report.

# v2.2.7 · 2026-12-25

Three fixes for remotes and controllers with a lot of buttons, reported in #5.

### Fixed

- **The mute button can now be bound.** You could set it up, but pressing it never ran your action. If you haven't bound it, mute works as it did before. Volume buttons had the same problem when KOReader was set to ignore volume keys, and that is fixed too.
- **No more 16-button limit.** Reader bindings past the 16th were saved and listed but did nothing. Every binding you add now works.
- **Long binding lists scroll.** Once the list was taller than the screen, you couldn't swipe to the rest of it. It now scrolls, and the delete icons stay fully visible beside the scrollbar.

### Upgrading

Your existing bindings are kept. Any past the 16th start working without setting them up again.

Thanks to @qwerty12 for the report and for tracking down the causes.

# v2.2.6 · 2026-12-03

## Bindings now know which device they belong to

Bluetooth Configurator now remembers what kind of device each button was set up on, and only fires a binding from the right devices. This fixes controllers in keyboard mode taking over letters on a real keyboard (#4), and lets several page turners share one set of bindings.

### What changed

When you set up a button, the plugin notes which kind of device you pressed it on:

- **Page turners and gamepads.** A button set up from one works from all of them. Use more than one page turner? Set the buttons up once on any of them and every turner follows the same bindings.
- **Devices that act as a full keyboard.** This covers real keyboards and controllers in keyboard mode, such as the 8BitDo Micro's K mode. The binding works only from that one device, recognised by its name and model. The same key from any other keyboard keeps doing what it normally does. These bindings show the device's name next to the button in the list, for example `Key 35 · 8BitDo Micro`.

### Fixed

- **Keyboard letters blocked while typing (#4).** With an 8BitDo Micro in keyboard mode bound to letter keys, those letters (G, K, L and O in the report) could no longer be typed on a physical keyboard, for example through scrcpy. Previously a binding took over that key code from every device. Now the controller's key runs your action and the keyboard's key types the letter, so a controller and a keyboard can be used together.

### Upgrading from v2.2.5 or earlier

- **Your existing bindings keep working exactly as before**, from any device. Nothing needs redoing unless you have a conflict.
- **If a controller in keyboard mode blocks letters on a real keyboard, set up its buttons again.** Open Bluetooth Configurator, tap each affected button in the binding list, and press it on the controller. The controller's name appears next to the button, and the keyboard types those letters normally again.
- Buttons you set up again from a page turner or gamepad start working from all your page turners and gamepads.

### Under the hood

- The plugin's input handler now decides for each key press, including D-pad and trigger presses from gamepads, whether it belongs to a binding. Bound keys no longer replace KOReader's own key mapping globally, so a key you haven't bound, or one sent from a different device, reaches KOReader unchanged.
- Devices are matched by name, vendor ID and product ID, not by Bluetooth address. A remote that reconnects under a new address keeps its bindings.

Thanks to @druss67 for the detailed report and for testing the pre-release.

# v2.2.4 · 2026-07-27

Restores the Reflowable documents and Fixed layout documents categories in the Bluetooth action picker.\n\nThe release archive uses the updater-compatible single bluetoothconfigurator.koplugin/ wrapper layout.

# v2.2.3 · 2026-07-13

Adds controller input diagnostics. Fixes the in-plugin updater on current KOReader versions by using ffi/archiver, with staged validation, backup, and rollback. Normal key handling no longer performs diagnostic device lookups unless diagnostics are active.
