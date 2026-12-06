# v6.1 · 2026-12-06

Ink Variation: Fixed an issue that could cause pages to appear excessively dark and speckled on e-ink devices.

# v6.0 · 2026-12-05

## What's New

### Ink Variation
- Added **Ink Variation**, which introduces subtle variations to the appearance of the text ink for a more natural reading experience.

### Background Images
- Added support for custom background images, with adjustable opacity and blur.

**Note:** If a background image does not appear, enable the **Remove EPUB CSS backgrounds** option in settings. Some EPUBs use their own CSS backgrounds that can prevent the custom background from showing correctly.

### Warm Light
- Added **Warm Light** support for background images.

### Page-Turn Animations
- Added **"No animation (No Flash)"** as an alternative page turn mode.
- All PaperDots page turn modes are designed to reduce the flashing normally associated with page turns, especially when using background images.

**Recommendation:** I recommend trying the **"No animation (No Flash)"** mode. Theoretically, it consumes less battery than koreader's standard page turn refresh, although this has not been established through power measurements. It may cause more ghosting, especially in night mode or when reading manga.

### Margin Styles
- Added independent top and bottom margin positioning.

# v5.2 · 2026-11-21

**New margin styles**

# v5.1 · 2026-11-19

**Frame margins:** 
fixed the frame flashing (disappearing and redrawing) on every page turn on e-ink devices in day mode. Page turns now refresh with the same waveform the page animation uses, so the frame stays still. I didn't notice this happened as I only tested it with my own page animation turned on.


**Page animation:**
 removed the automatic step limits on e-ink (Wipe was capped at 5 steps and Blinds at 2). You can now choose any value up to 15 and decide what works best for your device, keep in mind that the higher the steps the higher the battery consumption (this is all in theory, you can do your own tests as I'm not really sure how much battery consumption each step will take).

# v5.0 · 2026-11-19

## What's new

**Margin styles:** Decorative frames drawn around the page margins while you read.

- 13 styles to choose from.
- Adjustable line thickness and distance from the edge.
- Custom frame color on color screens.
- Custom gesture to toggle it on/off (gestures/general/toggle paper dots margins)
