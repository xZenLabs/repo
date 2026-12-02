# v2.2.6-beta1 · 2026-12-02

Pre-release for testing the fix for #4: keyboard letters bound to a controller in keyboard mode could no longer be typed on a real keyboard.

When you set up a button, Bluetooth Configurator now notes what kind of device you pressed it on:

- **Page turners and gamepads**: a button set up from one works from all of them, so several page turners share one set of bindings.
- **Devices that act as a full keyboard** (such as the 8BitDo Micro in keyboard mode): the button works only from that one device. The same key from a real keyboard, scrcpy included, keeps typing normally. These bindings show the device's name in the list.

Bindings set up before this version still work from any device. To tie one to its device, tap it and press the button again. This applies on Android; elsewhere nothing changes.

This is a pre-release, so the in-plugin updater won't offer it. To try it, download the zip below and replace the `bluetoothconfigurator.koplugin` folder in your KOReader `plugins` folder.
