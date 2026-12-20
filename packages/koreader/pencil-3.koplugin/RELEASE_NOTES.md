# Koreader-plugin · 2026-07-03

Improvements & Fixes
-Stylus Selection:** Fixed an issue where text selection with the stylus would not automatically flip to the next page. It now works continuously across pages, just like finger selection.
*Special thanks to our community members for the feedback and feature suggestions! ❤️

How to Update
1. Download the latest release files.
2. Replace the old files in your plugin directory with the new ones.
3. Restart KOReader.

# koplugin · 2026-06-30

EPUB & PDF Improvements
Stroke Synchronization: Completely resolved the issue of strokes disappearing or shifting when the page layout changes or when panning in EPUB and PDF files.
The calculation infrastructure that ensures strokes remain in the correct position on the page has been revamped.
Badge System: Instead of strokes disappearing completely when the page layout changes drastically, a small colored badge now appears on the right margin of the line where your original strokes were located. You can tap this badge to view your previous notes.

New Tool: Accent Pen
Added a new, independent accent pen (highlighter) option to the toolbar.
Side Button Support: Holding down the side button on a physical stylus now seamlessly activates the accent pen with its selected color and thickness, regardless of the current mode you are in.

# v0.6.0 · 2026-06-30

📝 Changelog

Module: KOReader Pencil Plugin (pencil.koplugin)
This plugin is a fork of the original work by GitHub user mysticknits, and the following brand-new features have been built on top of it. It was developed using AI to meet my personal needs.

WARNING
This version has been tested on the Kobo Libra Colour device (with Kobo Stylus 2). There might be bugs on different devices or in different usage scenarios. Feel free to provide feedback if you encounter any issues.

🚀 New Feature: Pencil Toolbar
In the previous versions, there was no practical interface for switching pens, changing to the eraser, or selecting colors while drawing or taking notes on the device. With this release, a completely built-from-scratch, on-screen Pencil Toolbar has been added!

Fast Tool Switching: Thanks to a menu that stays in your preferred corner of the screen, you can instantly switch between the Pencil, Marker, and Eraser without navigating through menus. Stylish, high-resolution vector (SVG) icons have been designed for these tools.

Slider Thickness Selection: A practical slider system has been added so you can instantly switch between different tip thicknesses. Instead of multiple icons, you can precisely adjust the pen's thickness with a single swipe. The drawing sizes on the screen (raw pixel sizes) dynamically and accurately reflect your chosen thickness.

Quick Color Palette: You can select different color options for the pencil and marker—such as black, white, or gray tones—directly from the toolbar via an expandable color palette.

Dynamic Toolbar Sizing: You decide how much space the toolbar occupies on your screen. You can scale the panel up or down using the "Toolbar Size" options (Extra Large, Large, Medium, Small, Extra Small) in the settings menu.

E-Ink Optimizations: All interface components, such as FrameContainer and ColorPickerWidget, have been programmed from scratch to run performantly and naturally on the e-ink display architecture. Issues like shadows, thin lines, and transparency bugs have been entirely eliminated.

📖 How to Activate?
You can use two different methods to display the toolbar on your screen:

Method 1: Press and Hold with the Pen (Easiest Way)
While the Pencil or Marker mode is active on your device, simply press and hold on the screen with your stylus for a moment, and the Pencil Toolbar will appear automatically.

Method 2: Assigning a Gesture
If you prefer to show or hide the toolbar using finger gestures:

Open the top menu (tap the top edge of the screen).

Go to the touch and gestures tab (Gear / Hand icon).

Tap on Gesture manager.

Select a gesture to trigger the toolbar (e.g., Bottom left corner tap or Swipe up).

From the action list, follow this path: Reader -> Pencil: Show Toolbar.

Now, whenever you perform your assigned gesture, the Pencil Toolbar will instantly appear on the screen!
