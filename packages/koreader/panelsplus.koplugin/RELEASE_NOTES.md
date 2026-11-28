# v1.7.0 · 2026-11-28

> For the great doesn’t happen through impulse alone, and is a succession of little things that are brought together.
>
> — **Vincent van Gogh**, *Letter to Theo van Gogh* (1882).

This update *took a lot more* than usual because this was more of a collaborative update between me and other KOReader plugin developers, a work of art built together as long as other Quality of Lifes improvements, panel refresh new settings, Ink-away native compatibility + zooming improvements 'n more I've added this time.

Let's see what's new:

# Main Features

## 1. Native Compatibility with many KOReader plugins! 🎉 | @KristanLaimon @EmirErtorer @Craftwork2720

To enable these additional integration features, just install them along with Panels+, PanelsPlus will recognize them automatically. It works out of the box.

<div align="center">
  <table>
    <thead>
      <tr>
        <th width="50%" align="center" valign="middle">
          <img width="100%" src="https://raw.githubusercontent.com/Craftwork2720/meguru/main/docs/meguru-logo.png" alt="Meguru plugin" />
          Version v1.7.0 or greater
        </th>
        <th width="50%" align="center" valign="middle">
          <img width="100%" src="https://github.com/user-attachments/assets/13c2a05f-c210-4653-8558-7d6049fe9630" alt="LiveLight plugin" />
         Version v1.2.0 or greater
        </th>
      </tr>
      <tr>
        <th align="center" valign="middle">
          <a href="https://github.com/Craftwork2720/meguru">Craftwork2720/meguru</a>
          <br>
          A fast manga reader + OPDS streaming
        </th>
        <th align="center" valign="middle">
          <a href="https://github.com/ironicsans/livelight.koplugin">ironicsans/livelight.koplugin</a>
          <br>
          Intuitive brightness and warmth gestures (QoL)
        </th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td width="50%" align="center" valign="middle">
          <video src="nothing" controls width="100%"></video>
        </td>
        <td width="50%" align="center" valign="middle">
          <video src="nothing" controls width="100%"></video>
        </td>
      </tr>
      <tr>
        <td align="left" valign="top">
          <p>
            Meguru is a manga reader plugin for KOReader, designed to make reading manga smoother and more enjoyable.
            It lets you stream manga directly from Komga, Kavita, and Suwayomi, with auto-cropping, double-page viewing, and panel-by-panel reading.
            Aaaaaanndddd, if you have Panels+ installed, it'll use it instead of its internal panel reader!
          </p>
          <p>
            <strong><em>Why?</em></strong>: This one has some funny lore.
            He originally <a href="https://www.reddit.com/r/koreader/s/ZgibZptsZZ">added native support on his side without me even knowing about it</a>.
            He was essentially reinventing my plugin, and some of the features I had originally planned for v1.7.0 were already covered by his plugin, soooo... why not collaborate?
            Both plugins now support each other.
            This was also the very first plugin I added support for!
          </p>
          <div align="center">
            <video src="https://github.com/user-attachments/assets/c78b06ce-66c8-45f0-a2fe-cb0789cea982" controls></video>
          </div>
           <em>Meguru's double page rendering working out of the box with panel zooming. Kinda cool.</em>
        </td>
        <td align="left" valign="top">
          <p>
            LiveLight makes adjusting your screen lighting more intuitive.
            Inspired by Kobo's native gestures, it lets you control brightness and warmth by sliding your finger along the screen edges.
            What I particularly liked was that the lighting changes in real time, so... why not make this possible while zoomed in Panels+ too?
          </p>
          <p>
            <strong><em>Why?</em></strong>This one has some slightly more boring lore.
            I found this plugin online, started using it on my e-reader, and then realized it didn't work while using Panels+.
            Well, now it does!
            This integration was mostly done on my side, since it's a fairly simple plugin.
            <div align="center">
             <video src="https://github.com/user-attachments/assets/19405e8a-a689-4c62-b89a-57713d915f91" controls width="100%"></video>
            </div>
           <em>As you can see works pretty well as a QOL while zooming. Previously you needed to have a custom shortcut to open light/warm config or simply close Panels+, change it then zoom in again.</em>
           <br></br>
            <strong>Wait, wasn't this in previous 'Moonlight' release?</strong>: Yes, but I didn't have it tested with the rest of plugins here, just alone by itself. And, I wanted to group all of them together in 1 release notes, kill 2 birds with 1 stone.
          </p>
        </td>
      </tr>
    </tbody>
  </table>
</div>

<div align="center">
  <a href="https://github.com/EmirErtorer/ink-away.koplugin">
    <img width="100%" alt="Ink Away plugin" src="https://github.com/user-attachments/assets/797e863e-2b8f-4803-80f7-55658606295d" />
  </a>
  <br>
  <strong><a href="https://github.com/EmirErtorer/ink-away.koplugin">EmirErtorer/ink-away.koplugin v4.5.0 or greater</a></strong>
  <br>
  <strong>Draw, annotate, add stickers 'n a lot more while zooming in your panels!</strong>
</div>

Ink Away turns your e-reader into a creative space for drawing, note-taking, and book annotations.
Besides offering a variety of brushes and drawing tools, it lets you create notebooks and convert handwriting into digital text.
You can also write directly on your books, with annotations that adapt to changes in text layout aaaannndd you can now draw
while zoomed in Panels+!

***Why?***: Definitively this has lore and it's a special case. I started to work in this integration 1+ month ago. I realized that, to make this work, it would require to modify Ink-Away internal code as well as Panels+ (obviously), so I started a small demo like 2-3 weeks ago, design, implement, [start the discussion with ink-away developer](https://github.com/EmirErtorer/ink-away.koplugin/discussions/69), open the [Pull Request](https://github.com/EmirErtorer/ink-away.koplugin/pull/80) and exchange some messages here and there. It was a shared effort between @EmirErtorer and [@Me](https://github.com/KristanLaimon). The result is the following:

<div align="center">
  <table>
    <tr>
      <td width="50%" align="center" valign="middle">
        <video src="https://github.com/user-attachments/assets/b9ecf13b-3a98-4a4b-b54a-0c16c556eac0" controls width="100%"></video>
      </td>
      <td width="50%" align="center" valign="middle">
        <video src="https://github.com/user-attachments/assets/defd423d-d626-4b63-8f35-8f92949a793f" controls width="100%"></video>
      </td>
    </tr>
    <tr>
      <td align="center" valign="top">
        <em>Panels+ v1.6.0 with Ink-Away &lt;= <a href="https://github.com/EmirErtorer/ink-away.koplugin/releases/tag/v4.4.0">4.4.0</a></em>
      </td>
      <td align="center" valign="top">
        <em>Panels+ v1.7.0 with Ink-Away &gt;= <a href="https://github.com/EmirErtorer/ink-away.koplugin/releases/tag/v4.5.0">4.5.0</a></em>
      </td>
    </tr>
    <tr>
      <td width="50%" align="center" valign="middle">
        <video src="https://github.com/user-attachments/assets/fdf3ef83-c7df-48f4-bb30-ca32a2305b90" controls width="100%"></video>
      </td>
      <td width="50%" align="center" valign="middle">
        <video src="https://github.com/user-attachments/assets/1bfb705a-fcf1-46d1-810a-e29d7db35618" controls width="100%"></video>
      </td>
    </tr>
    <tr>
      <td align="center" valign="top">
        <em>It handles smooth transitions and fancy animations for android and desktop users.</em>
      </td>
      <td align="center" valign="top">
        <em>This demo features no transitions and fast panel switching, which works well in low-end-devices</em>
      </td>
    </tr>
  </table>
</div>

> If you're .MOBI, .KEPUB, .EPUB user: Ink-Away integration is disabled because the implementation is way harder for those formats and it requires more intensive testing (my free time is getting smaller lately). I'd recommend you to convert your mangas to .CBZ, .CBR or .PDF as a workaround so you can take advantage of this. In a future release I'll be adding support for this, just.... not now; otherwise the release would've taken forever to be released. (Probably this would require to create another PR to Ink-Away repo)

Of course it still has tested functionality with: 

<div align="center">
  <img width="100%" alt="image" src="https://github.com/user-attachments/assets/2d566afb-ee21-47d1-964a-9886a870b532" />
</div>

---

## 2. [Zooming Reworked + Zoom Widget](#18) | @simonetagliaferri & @KristanLaimon

<div align="center">
  <video width="60%" src="https://github.com/user-attachments/assets/8463f29d-eb82-479a-ae1b-a8de40d32161" controls></video>
</div>

### Zoom Widget

You can now easily adjust the zoom factor by simply dragging a floating widget, without having to open the configuration menu every time.

And, of course, it's entirely optional and highly customizable!

<div align="center">
  <table>
    <tr>
      <td width="50%" align="center" valign="middle">
        <img width="100%" src="https://github.com/user-attachments/assets/548aecd3-9e11-4976-966b-42f4d0e1776c" />
      </td>
      <td width="50%" align="center" valign="middle">
        <img width="100%" src="https://github.com/user-attachments/assets/c40fd977-a7b2-4383-8f21-de3244e54756" />
      </td>
    </tr>
    <tr>
      <td align="center" valign="top">
        <em>Not a fan of floating widgets? You can always switch back to the in-config zooming mode.</em>
      </td>
      <td align="center" valign="top">
        <em>Size? Position? Min/Max zoom factor? Transparency? Plenty of options to make it yours!</em>
      </td>
    </tr>
  </table>
</div>

You can find all these options under **More Config > Zoom Settings > Zooming Mode**.

### More Gestures to Trigger Zooming

Pinching is no longer the only way to trigger zooming! You can now choose between:

- Two-finger pinch
- Two-finger tap
- Long press

<div align="center">
  <img width="65%" src="https://github.com/user-attachments/assets/f779cf70-163a-4f2f-9ad8-a6e6f0319642" />
  <br>
  <em>Choose whichever gesture feels most natural to you.</em>
</div>

And if you're wondering what happens to OCR when **Long Press** is assigned to zooming, you can still trigger word detection by simply holding down your finger and then dragging it in any direction.

This alternative OCR gesture only applies when Long Press is configured as your zooming gesture.

---

## 4. Smart & Safe algorithm improved beyond benchmarks | @KristanLaimon

> Context: As you may know or not, in Panels+ repo I have automatic testing for Smart and Safe mode against 1500+ panels hand-made by me across 3+ differente mangas/comics/documents.

After trial and error, I've improved the internal algorithm for these datasets:

Before = v1.6.0
After = v1.7.0

| Mode | Volume | Detection score before → after | Complete pages in order before → after |
| --- | --- | ---: | ---: |
| Safe | Bloom Into You Vol. 8* | 95.77% → **100.00%** | 178 → 213 of 213 |
| Safe | Komi Can't Communicate Vol. 1 | 96.22% → **99.41%** | 151 → 184 of 190 |
| Safe | Scott Pilgrim Vol. 5 | 97.81% → **99.22%** | 203 → 214 of 218 |
| Smart | Komi Can't Communicate Vol. 1 | 98.25% → **99.03%** | 178 → 180 of 190 |
| Smart | Miss Kobayashi's Dragon Maid Vol. 2 | 98.63% → **98.89%** | 135 → 137 of 143 |
| Smart | Chainsmoker Cat Vol. 1 | 98.01% → **98.05%** | 189 → 190 of 214 |

> Note: The panel detection score (F1) accounts for both missed panels and extra detections. A page counts as correct when all its panels match and appear in the expected reading order. Each mode uses its own reviewed annotations.

This means that, every other manga/comic will be better detected by Panels+. Of course, it could probably fail to detect some panels, but now is less often. 

And a fix with safe mode, that for some reason, was splitting panels as smart as smart mode, it wasn't intended behavior, but now should group more panels than smart mode when its hard to tell if those panels should be splitted in first place.

I know its a "trust me bro benchmark" and probably its not a lot for you but I don't have infinite time to test against a more variated dataset. Maybe in a future I'll add more datasets to Panels+.

---

## 5. Panel Refresh Customizable Settings | [Requested](https://github.com/KristanLaimon/PanelsPlus/issues/17) by @moozhub | @KristanLaimon

<div align="center">
  <table>
    <tr>
      <td width="50%" align="center" valign="middle">
        <img width="100%" alt="Panel refresh settings" src="https://github.com/user-attachments/assets/7e5e2000-52d0-4a7e-865c-e9b99e720d65" />
      </td>
      <td width="50%" align="center" valign="middle">
        <img width="100%" alt="Panel refresh configuration" src="https://github.com/user-attachments/assets/c3b5ffd6-699c-4259-99b0-846e70f86918" />
      </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
        <em>Customize how often your e-ink screen gets fully refreshed while reading with Panels+.</em>
      </td>
      <td align="center" valign="middle">
        <em>Choose the refresh frequency that best suits your device and reading preferences.</em>
      </td>
    </tr>
  </table>
</div>

In your e-reader, now you can select how frequent KOReader does a full refresh of your e-ink screen (therefore cleaning ghosting & artifacts) while reading with Panels+, by default it follows your KOReader settings, but now you can customize it to trigger on every panel, only on page change, every 'N' panels, etc...

---

## 6. No refresh artifacts while moving between pages (.MOBI, .KEPUB, .EPUB & text-based formats) | @KristanLaimon 

For my text-based format users, I know I stopped releasing features related to them since v1.4.0, that's because this format is more complicated to give support as they're not meant to be used with mangas/commics, imgs usually doesn't have a "constant" size, and other similar problems.

Despite that. In this update I removed the "refresh screen" artifact KOReader produces when moving between pages, it was a little annoying.

***Fun fact***: I knew this update was ready, when reading in my e-reader, it opened the manga from the showcase below, and started reading it (for the 5th time), and never noticed I was in a .MOBI file instead of the standard .CBZ file. Now Panel navigation looks exactly the same in all formats supported (.cbz, .cbr, .pdf, .mobi, .epub, .kepub).

<div align="center">
    <video src="https://github.com/user-attachments/assets/f378d734-a221-4da4-b108-d05e6bbf6068" controls></video>
<div>
<em>The first think you could probably notice, now smooth mode works between pages in text-based formats. In e-readers, now it doesnt render a "refresh" animation for each page between your actual page/img and the next one (usually 1, but worse if you have a lot of standard text between 2 images/pages</em>

---

<h1 align="center">Panels+ (Rebranding)</h1>

<div align="center">
  <img width="70%" alt="PanelsPlus_Cover" src="https://github.com/user-attachments/assets/06bda505-6c5f-4110-8b47-380e686d8e33" />
</div>

This was the kind of image I wanted to give when someones thinks "Panels+". I tried in the past many other "Logos" and "Identities", but I never liked them 100%. I think this time, I've finally reach the exact sweet spot for Panels+ identity.

> I've made https://www.panelsplus.site! | The official website, it includes an interactive demo of the plugin in case you want to test how it works/looks before installing Panels+ in your e-reader/KOReade. | Surprisingly, it reaches top 5 in google SEO when looking for 'panelsplus' and other similar keywords, amazing.

---

## Downloading

Panels+ has **two different builds/flavors**, choose the one that best fits your needs.

| | **Vanilla / Standard Build** | **OCR-Embedded Build** |
|:---|:---|:---|
| **Description** | The classic Panels+ experience, with all the improvements introduced in this update. | Everything from the standard build, plus **two specially fine-tuned OCR models** designed for manga lettering. |
| **Installation size** | Lightweight (~192KB) | Little larger, due to the included OCR models (~4.09MB) |
| **Native OCR** | ✅ Supported | ✅ Supported |
| **Included OCR models** | None (uses your existing KOReader Tesseract models) | ✅ English and Spanish, fine-tuned for manga lettering |
| **OCR accuracy** | Standard Tesseract recognition | Approximately **10–15% better accuracy** compared to generic Tesseract models for Spanish and English OCR models only. |
| **Custom OCR models** | ✅ Supported | ✅ Supported |
| **Default OCR language** | Depends on your installed models and configuration | English |
| **Switch OCR models** | ✅ Supported | ✅ Supported |
| **New features & QOL improvements** | ✅ All included | ✅ All included |
| **Download** | `panels_plus.koplugin.zip` | `panelsplus_with_ocrmodels.koplugin.zip` |

> **Which version should I choose?**
>
> Choose **Vanilla** if you prefer a lightweight installation and already have your preferred OCR models.
>
> Choose **OCR-Embedded** if you want the additional manga-optimized English and Spanish OCR models included out of the box.

Both versions are available in the **Assets / Downloads** section below.

For more ***information*** and the answer for ***why I'm making 2 different builds of same plugin?***, you can read [this update release notes](https://github.com/KristanLaimon/PanelsPlus/releases/tag/v1.5.1). It was the first update when this build strategy was introduced to Panels+.

SHA256 Hashes:

```text
panelsplus_with_ocrmodels.koplugin.zip -> 23108A6E2D1AE47102A252F5F4272B33BDD3CAEA08265F9D603241BF1089D71A
panels_plus.koplugin.zip -> EC13ECE58D74811378102591CCFCB613989422DAE4515F5D951FEAAE8AD354C6
```

# v1.6.0 · 2026-11-07

<div align="center" style="margin-bottom: 15px">
  <img width="98%" height="auto" alt="moonlight-cover-release" src="https://github.com/user-attachments/assets/9f196d96-1805-400e-b082-c1f51403a854" />
  <em>Me greeting the moon. Small and beautiful moon...</em>
</div>

> "Moonlight is sculpture; sunlight is painting."
> -- **Nathaniel Hawthorne**, *The American Notebooks* (1838)

Welcome to another update, let's see what's new:

# Main Features
<div align="center">
  <table>
    <thead>
      <tr>
        <th width="50%" align="center">Feat 1: Dark mode Improved (Based on bug report from @Nabistay</th>
        <th width="50%" align="center">Feat 2: LiveLight Plugin Support</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/f3725241-478a-4a0e-9afa-7ef4b0affc6a" controls width="100%"></video>
        </td>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/19405e8a-a689-4c62-b89a-57713d915f91" controls width="100%"></video>
        </td>
      </tr>
      <tr>
        <td align="left" valign="top">
          <strong>Now you can invert dark colors for panels, and keep the rest of UI in dark mode.</strong> 
          <br></br>Tbh, this feature was already built-in in KOReader! but Panels+ was ignoring it (skill issue of mine)<br></br>I didn't know that until someone <a href="https://github.com/KristanLaimon/PanelsPlus/issues/15"> reported this bug</a> so I took the bug fix and I converted it into a feature. 
        </td>
        <td align="left" valign="top">
           A little QOL. Now LiveLight joins to Panels+ plugin's native support family. If you're interested, you can download it <a href="https://github.com/ironicsans/livelight.koplugin">here</a>. Neither it's paid advertising, nor I'm affiliated with the original author. I just found this plugin very useful for me and wanted to integrate it with Panels+.
        </td>
      </tr>
    </tbody>
  </table>
</div>

## Feat 3 | New official translation: Brazilian Portuguese <- Translated by @MatheusLope
<div align="center">
  <img width="80%" height="auto" alt="image" src="https://github.com/user-attachments/assets/8b23e029-15e3-4b3f-909c-61c1e3feb605" />
</div>



---
#### Releasing Schedule Change:
Starting with this version, I'll be releasing smaller updates more frequently. 🦊 

I've decided to make this change because keeping up with increasingly large updates for each new minor version, as I've done over the past four releases (v1.2.0, v1.3.0, v1.4.0, and v1.5.0), has become difficult to sustain.

It's not sustainable for me in the long run, and it also means that Panels+ receives updates less frequently...

I believe this is a win-win: you'll get updates faster, and I'll be able to keep developing Panels+ without burning myself out in the process.

And...

I planned v1.6.0 to be the manhwa update, but its getting more complicated to implement than I thought .... I plan to release it in v1.7.0 or v1.8.0

---
## Downloading

Panels+ has **two different builds/flavors**, choose the one that best fits your needs.

| | **Vanilla / Standard Build** | **OCR-Embedded Build** |
|:---|:---|:---|
| **Description** | The classic Panels+ experience, with all the improvements introduced in this update. | Everything from the standard build, plus **two specially fine-tuned OCR models** designed for manga lettering. |
| **Installation size** | Lightweight (~192KB) | Little larger, due to the included OCR models (~4.09MB) |
| **Native OCR** | ✅ Supported | ✅ Supported |
| **Included OCR models** | None (uses your existing KOReader Tesseract models) | ✅ English and Spanish, fine-tuned for manga lettering |
| **OCR accuracy** | Standard Tesseract recognition | Approximately **10–15% better accuracy** compared to generic Tesseract models for Spanish and English OCR models only. |
| **Custom OCR models** | ✅ Supported | ✅ Supported |
| **Default OCR language** | Depends on your installed models and configuration | English |
| **Switch OCR models** | ✅ Supported | ✅ Supported |
| **New features & QOL improvements** | ✅ All included | ✅ All included |
| **Download** | `panels_plus.koplugin.zip` | `panelsplus_with_ocrmodels.koplugin.zip` |

> **Which version should I choose?**
>
> Choose **Vanilla** if you prefer a lightweight installation and already have your preferred OCR models.
>
> Choose **OCR-Embedded** if you want the additional manga-optimized English and Spanish OCR models included out of the box.

Both versions are available in the **Assets / Downloads** section below.

# v1.5.1 · 2026-10-24

<p align="center">
<img width="95%" height="auto" alt="image" src="https://github.com/user-attachments/assets/e71d0930-f028-4949-b15e-99134e12a244" />
</p>

<div align="center">
  <table>
    <tbody>
      <tr>
        <td width="20%" align="center" valign="top">
<a href="https://github.com/user-attachments/assets/00a8d58c-fd3d-4006-82c2-4ecbdc7f183e">Comic in HD here.</a> 
        </td>
        <td width="40%" align="center" valign="top">
           Art made by: <a href="https://www.instagram.com/tomateranci0?exln=NGRtNXpieHZ3Ymo0">@tomateranci0 (Tumblr)</a> | <a href="https://www.tumblr.com/tomateranci0?source=share">@tomateranci0 (Instagram)</a> | <a href="https://madebyhuman.iamjarl.com"><img src="https://madebyhuman.iamjarl.com/badges/made-white.svg" alt="Made by Human" width="80" height="auto"></a>
        </td>
        <td width="40%" align="center" valign="top">
             Comic layout & dialogs: By me <a href="https://github.com/KristanLaimon">@KristanLaimon</a>
        </td>
      </tr>
    </tbody>
  </table>
</div>


Hello, **Panels+ users**. This update is mainly about taking OCR support to the next level and finally removing the **[Experimental]** tag.

Panels+ now features significantly improved, faster, and more reliable native OCR support. Whether you're reading a PDF with an embedded text layer or a manga made entirely of images, **Panels+ can now recognize text directly from the page.**

This release also brings a redesigned configuration menu, improved panel detection algorithms, new quality-of-life features, and several bug fixes. Let's get into what's new.

---

# Main Features

## 1. Significantly Improved OCR

<p align="center">
  <em>No PDF text layer required. Just images, and it works</em>
</p>

Panels+ can recognize words directly from images and send them to your dictionary for lookup, far better than before. **No preprocessing, no embedded text layer, and no extra steps required**

<div align="center">
  <table>
    <thead>
      <tr>
        <th width="50%" align="center">Native OCR — Images Only</th>
        <th width="50%" align="center">Force PDF Text Layer</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/f9c2908d-21ad-4fbd-a528-8db51af4ddc6" controls width="100%"></video>
        </td>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/7742d6a0-c2dd-4f9f-822c-c9b81871cf2c" controls width="100%"></video>
        </td>
      </tr>
      <tr>
        <td align="left" valign="top">
          <strong>Native OCR:</strong> Recognizes text directly from manga images with no embedded text layer.
        </td>
        <td align="left" valign="top">
          <strong>PDF text-layer option:</strong> Uses the PDF's existing text layer instead of native OCR (opt-in).
        </td>
      </tr>
    </tbody>
  </table>
</div>

These improvements applies for all supported formats: .CBZ, .CBR, .PDF, .EPUB, .MOBI, .KEPUB.

As long as you have the appropriate Tesseract language model installed in KOReader, you can use OCR with different languages

- **English:** For English manga and comics.
- **Spanish:** For Spanish-translated manga.
- **Other languages:** Depending on the Tesseract language models installed on your device.
- etc...

Simply select the appropriate OCR language model in the Panels+ configuration menu.

Panels+ includes OCR models fine-tuned for manga & comics, for English and Spanish (You can read more about this at the very end of these release notes):

Why only English and Spanish? you may ask. Those are the only languages I dominate myself so I can test the quality of those models natively. I don't feel confident to train italian, russian, chinese, etc -> models if I don't know how to read them in first place, probably they could be made with AI tools, but I don't like slop translations/lang related features. Despite that, I don't ignore the possibility to gradually add them in the future.

---

## 2. Redesigned Panels+ Configuration Menu

<p align="center">
  <img width="49%" alt="Panels+ Redesigned Configuration Menu - View 1" src="https://github.com/user-attachments/assets/717bf138-e21d-46a5-8f63-04bcb76f0379" /><img width="49%" height="auto" alt="image" src="https://github.com/user-attachments/assets/6bcae9e4-9358-41c0-801d-8955a6bd22a6" />

  <img width="99%" alt="Panels+ Redesigned Configuration Menu - View 2" src="https://github.com/user-attachments/assets/36aec568-6a5f-435f-adb3-9a8763f13c9a" />

</p>

With so many new configuration options introduced in this release, the old menu was starting to feel a little overcrowded.
To address this, I've **redesigned the Panels+ configuration interface** to make it cleaner, easier to navigate, and more comfortable to use (I hope so).

- **Improved navigation:** Less clutter and fewer unnecessary buttons.
- **Responsive interface:** Buttons automatically adjust their layout depending on whether your device is in portrait or landscape orientation.
- **Iconofied:** Added icons for settings in "More Config..." button.

The goal was simple: **more features without sacrificing usability.**

---

## 3. Improved Panel Detection Algorithms — Introducing `Smart(er)`

<div align="center">
  <table>
    <thead>
      <tr>
        <th width="50%" align="center">Safe mode (Default)</th>
        <th width="50%" align="center">Smart mode (Opt-in config)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/87c7670e-67ee-4bd2-bae7-856d0dc2c6ec" controls width="100%"></video>
        </td>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/4aac4f57-0d1e-4805-b466-f628b83ae81e" controls width="100%"></video>
        </td>
      </tr>
      <tr>
        <td align="left" valign="top">
          <strong>Safe Mode: Prioritizes stability</strong> <br></br> It's the previous version (v1.4.0) improved but kept the phylosophy to keep panels together if neccesary. <br></br>As you can see in the demo, it takes the entire panel as one single panel, it has sense since almost all the panels are connected by the main character in that page.
        </td>
        <td align="left" valign="top">
          <strong>Smart Mode: Prioritizes to find every panel possible</strong> <br></br> It's an alternative algorithm (an aggresive overhaul of Safe Mode) to find every panel, even those that are interconnected a little by a character or bubble dialog. <br></br>if the bubble dialog is really in the middle of 2 panels, it fallsback to Safe Mode behavior for that panel, thanks to this is capable to recognize panels that Safe mode prefer not to show you. <br></br> But, due to the aggresive nature of it, sometimes it could find false positives, some blank panels, but looks cool though. Optional to set. By default Panels+ uses Safe Mode. <br></br> As you can see in the demo, it finds all the panels taking into account that is a hard layout manga page.
        </td>
      </tr>
    </tbody>
  </table>
</div>


---

## 4. Smooth Transitions "ease" styles

<div align="center">
  <video
    src="https://github.com/user-attachments/assets/81d1e9e2-f607-4c24-8af1-6371b057a770"
    width="25%"
    controls>
  </video>
</div>

This is a small addition to Smooth transition. It looks way better on android + desktop/linux devices, not that great in e-ink based ones like Kindle, but still available. I took inspiration from CSS transitions values. In case you're frontend dev, I've added the CSS equivalent just to make clearer how it works.

| Style | Timing | Description | CSS equivalent |
| --- | --- | --- | --- |
| `linear` | Progress changes evenly throughout the transition. | Steady movement without deliberate acceleration or deceleration. | `linear` |
| `ease` **(default)** | Starts slowly, accelerates early, then slows down toward the destination. | A quick movement with a gentle landing; the acceleration and deceleration are not symmetrical. | `cubic-bezier(0.25, 0.1, 0.25, 1)` |
| `ease-in` | Starts slowly and accelerates toward the end. | Builds momentum as it approaches the next panel. | `cubic-bezier(0.42, 0, 1, 1)` |
| `ease-out` | Starts quickly and decelerates toward the end. | Responds quickly, then settles gently onto the next panel. | `cubic-bezier(0, 0, 0.58, 1)` |
| `ease-in-out` | Accelerates through the first half and decelerates through the second half. | A balanced slow start and slow finish, with faster movement in the middle. | `cubic-bezier(0.42, 0, 0.58, 1)` |
| **Classic** | Uses linear timing with the earlier fixed-zoom camera pan. | Slides between panels at the destination's zoom instead of gradually zooming in or out. | No direct CSS equivalent: Classic changes the rendering approach, not just the timing curve. |


---

## 5. Profile Settings

<div align="center">
  <video
    src="https://github.com/user-attachments/assets/d590f554-23ce-45e2-a19a-99577f40cd40"
    width="25%"
    controls>
  </video>
</div>

I realized there are combos of "settings" that worked better together specifically, but I needed to remember them every time i wanted to switch a group of settings. 

> Why not creating stored profile settings?. Create them, edit them, break them, or never use them. 

By default Panels+ includes some recommended Profiles by me, for e-readers and android/desktop. You'll see them the first time you download this update, otherwise, use the option: "Add defaults" to add them.You can found this option in the button "Profile Setting: ####" at the end of options. It's not in the video because I'm too lazy to update it just to add that new button in the showcase.

--- 

`Probably there are other little features related to those, but it will make this release too "texty". Discover them by your own!.` 

---

# Secondary Features & Quality-of-Life Improvements

## 1. New Two-Finger Tap Gesture | Made by @Pixxel123 

Panels+ now supports an alternative activation gesture: **double-finger tap**. Previously, the plugin relied on long-press interactions a l w a y s, which could conflict with gestures used by other KOReader plugins of yours.

With this new option, you can choose a different way to trigger Panels+ without interfering with your existing setup. Completely optional and configurable.

<div align="center">
  <table>
    <thead>
      <tr>
        <th width="50%" align="center">Demo (Recorded)</th>
        <th width="50%" align="center">How to configure it</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/46cfb6a1-3f66-48fc-a8eb-0ecc5a7a6921" controls width="100%"></video>
        </td>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/8b774ac0-1d66-46f5-8052-d5b99cf21e84" controls width="100%"></video>
        </td>
      </tr>
      <tr>
        <td align="left" valign="top">
            Testing it with two-fingers. Can't be made in desktop/android for obvious reasons, only clicks there.
        </td>
        <td align="left" valign="top">
          Configure path
        </td>
      </tr>
    </tbody>
  </table>
</div>

---


## 2 & 3. Auto-Rotate Double-Page Spreads & Remove Fold Lines | Made by @Pixxel123

Panels+ now supports **automatic rotation for double-page illustrations**, alongside a feature to remove those annoying black fold lines that some manga scans have in the middle. Added double-page spread automatic orientation, and return to your previous orientation when you move to a normal page. No need to manually rotate your device every time.

You can configure this behavior to work:
- **Off:** No automatic rotation.
- **Panel Viewer only:** Rotates double-page illustrations when using Panels+.
- **While reading:** Rotates your screen directly in KOReader's normal reading view.
- **Both:** Enables rotation in both cases.
- **Rotation direction**: clockwise, counter-clockwise, or follow KOReader's default orientation.

<div align="center">
  <img width="75%" alt="Double-page spread fold strip removal example" src="https://github.com/user-attachments/assets/61ef544c-b595-4b5d-9d4b-7415bf739563" />
  <p><em>Example of the black fold strip between two manga pages.</em></p>
</div>

This works directly while reading or inside Panels+ Panel Viewer. Fold removal is **enabled by default**, but you can disable it whenever you want.

**NOTE:** This feature works with double-page illustrations stored as a single wide page/image. It doesn't combine two separate physical pages into one illustration (yet). Also, if the original manga scan lost some artwork at the fold, removing the black strip obviously won't magically recover it.

All of these features are configurable from the Panels+ menu, under the rotation settings in "More Panel Viewer Settings".

> If you use [KCC](https://github.com/ciromattia/kcc) to pre-process your mangas/comics, this won't be an issue for you at all.

---

## 4. Better PDF Text-Layer OCR Support | Made by @MartinoAichner

He made the first OCR improvement which I based my following work until make the current OCR support today. OCR Recognition improved for PDF documents containing embedded text layers.
These changes help Panels+ handle text-based PDF content more reliably, improving the overall dictionary lookup experience.

<div align="center">
  <table>
    <thead>
      <tr>
        <th width="50%" align="center">Demonstration provided by @MartinoAichner</th>
        <th width="50%" align="center">How to configure it</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td width="50%" align="center" valign="top">
            <img width="800" alt="PDF Text-Layer OCR Improvements" src="https://github.com/user-attachments/assets/2a72596c-efb5-48bc-9d1c-caa8eb33b2d4" />
        </td>
        <td width="50%" align="center" valign="top">
          <video src="https://github.com/user-attachments/assets/a5d0da55-79d3-4c7e-8410-ce942f333aa4" controls width="100%"></video>
        </td>
      </tr>
      <tr>
        <td align="left" valign="top">
            Demo. What else can I say?
        </td>
        <td align="left" valign="top">
          Configure path
        </td>
      </tr>
    </tbody>
  </table>
</div>

---

## 5. Simplified Chinese Translation added | Translated by @IMJXXL

<img width="49%" alt="image" src="https://github.com/user-attachments/assets/0cad18fe-b526-4b03-a0f1-cfa44217d17f" /> <img width="49%" alt="image" src="https://github.com/user-attachments/assets/e34333a0-15f1-4cbb-8c7d-60881df1c1be" />
<em>You can access this by simply changing your KOReader language.</em>

And many overall bug fixes here and there.

# New Contributors

Thanks to everyone who made their first contribution to Panels+:

- **@Pixxel123** — Made their first contribution in [Pull Request #7](https://github.com/KristanLaimon/PanelsPlus/pull/7).
- **@MartinoAichner** — Made their first contribution in [Pull Request #9](https://github.com/KristanLaimon/PanelsPlus/pull/9).
- **@IMJXXL** — Contributed a **Simplified Chinese translation**.
- **@TomateRan**  — Artist who made the art cover for this release, also a developer sometimes.

---

## Panels+ downloading

Starting from now, Panels+ comes in **two different builds/flavors**, allowing you to choose the one that best fits your needs.

| | **Vanilla / Standard Build** | **OCR-Embedded Build** |
|:---|:---|:---|
| **Description** | The classic Panels+ experience, with all the improvements introduced in this update. | Everything from the standard build, plus **two specially fine-tuned OCR models** designed for manga lettering. |
| **Installation size** | Lightweight (~192KB) | Little larger, due to the included OCR models (~4.09MB) |
| **Native OCR** | ✅ Supported | ✅ Supported |
| **Included OCR models** | None (uses your existing KOReader Tesseract models) | ✅ English and Spanish, fine-tuned for manga lettering |
| **OCR accuracy** | Standard Tesseract recognition | Approximately **10–15% better accuracy** compared to generic Tesseract models for Spanish and English OCR models only. |
| **Custom OCR models** | ✅ Supported | ✅ Supported |
| **Default OCR language** | Depends on your installed models and configuration | English |
| **Switch OCR models** | ✅ Supported | ✅ Supported |
| **New features & QOL improvements** | ✅ All included | ✅ All included |
| **Download** | `panels_plus.koplugin.zip` | `panelsplus_with_ocrmodels.koplugin.zip` |

> **Which version should I choose?**
>
> Choose **Vanilla** if you prefer a lightweight installation and already have your preferred OCR models.
>
> Choose **OCR-Embedded** if you want the additional manga-optimized English and Spanish OCR models included out of the box.

Both versions are available in the **Assets / Downloads** section below.

**If you enjoy Panels+, consider giving the repository a ⭐ on GitHub. It helps more people discover this project.**

---

v1.5.1: This release patch fixes an error with OCR Model Selection, that, for some reason it wasn't recognizing your hand-installed teserract OCR models.

# v1.5.0 · 2026-10-18

<p align="center">
<img width="1566" height="237" alt="image" src="https://github.com/user-attachments/assets/0ea9d2b0-c6f6-41fc-9c17-6424c0753139" />
</p>

If you don't use any OCR related feature, you can download this release without any problems, otherwise...

Prefer the newer version, with bug fixes here: https://github.com/KristanLaimon/PanelsPlus/releases/tag/v1.5.1

# v1.4.0 · 2026-09-12

<img width="1578" height="840" alt="image" src="https://github.com/user-attachments/assets/a0765887-4b37-4169-8588-902db0aecd89" />

# Panels+ | The format-verse (& improved panels finding)

Built from tag: `v1.4.x`

Hi Panels+ users, this new update brings some of the biggest improvements to Panels+ yet, added support for more file formats, panels finding better accuracy, animations, added more customizable options, new navigation mode, translations/localizations, removed useless butttons and more.

This time I wanted to provide support for text-based formats like `.epub`, `.kepub` and `.mobi` & improve a lot the panels finding internal algorythm because I found many false panel positives and some broken panels and weird panel ordering in v1.3.0.

## Main Features

### (1) .MOBI, .EPUB, .KEPUB Officially supported (and any other format that includes embbeded images)

These 3 new formats are joining in to the family of Panels+ (Previously only: `.cbr`, `.cbz`, `.pdf`), due to popular demand from my reddit users.

https://github.com/user-attachments/assets/675111ac-779e-44a6-a209-b42c876c91af

### (2) Complete overhaul to internal panel finding algorythms

In v1.3.0, some users and myself, found weird panels ordering. Sometimes it could be from bottom to top?, other times it just skips panels!. So I've started to work on this, with better testing, and manually mapping over 1200+ panels by hand then comparing Panels+ to the previous hand-made panels. (Took a while to do)

https://github.com/user-attachments/assets/28a43edc-22e8-4d71-a236-5fb3b2a87815

#### Button "Smart | Quick | Deep" mode removed.

Originally I made these changes to the "deep mode" button, but it got so good (more performant and faster) than quick and smart mode, so there wasn´t any sense keeping the old ones. I removed the button, now is always "deep mode" but works better and for comics and mangas equally.

<img width="1881" height="413" alt="image" src="https://github.com/user-attachments/assets/51d3b7e9-b709-45f5-b621-339229c0790b" />

#### Benchmarks

I did some benchmarks:

<table>
  <thead>
    <tr>
      <th>Metric</th>
      <th align="center">Legacy (v1.3.0)</th>
      <th align="center">Now (v1.4.0)</th>
      <th align="center">Improvement</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Global Precision</td>
      <td align="center">78.2%</td>
      <td align="center">95.8%</td>
      <td align="center">+17.6%</td>
    </tr>
    <tr>
      <td>Global Recall</td>
      <td align="center">80.5%</td>
      <td align="center">93.8%</td>
      <td align="center">+13.3%</td>
    </tr>
    <tr>
      <td>Global F1 Score</td>
      <td align="center">79.4%</td>
      <td align="center">94.8%</td>
      <td align="center">+15.4%</td>
    </tr>
    <tr>
      <td>Average Matched IoU</td>
      <td align="center">0.89</td>
      <td align="center">0.95</td>
      <td align="center">+0.06</td>
    </tr>
    <tr>
      <td>Perfect Reading Order Pages</td>
      <td align="center">358 / 764 (46.9%)</td>
      <td align="center">626 / 764 (81.9%)</td>
      <td align="center">+35.0%</td>
    </tr>
  </tbody>
</table>

<h3>Per-manga dataset made by hand</h3>
Why these specific mangas/comic?, because they're my favorite and I had to use some files anyways. But these improvements affects any other comics/manga as well.

<table>
  <thead>
    <tr>
      <th>Volume</th>
      <th>Metric</th>
      <th align="center">Legacy (v1.3.0)</th>
      <th align="center">Now (v1.4.0)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Bloom Into You Vol. 8</td>
      <td>F1 / Precision / Recall</td>
      <td align="center">79.9% / 74.6% / 86.1%</td>
      <td align="center">93.4% / 96.8% / 90.2%</td>
    </tr>
    <tr>
      <td>Komi Can't Communicate Vol. 1</td>
      <td>F1 / Precision / Recall</td>
      <td align="center">87.6% / 89.8% / 85.5%</td>
      <td align="center">96.4% / 97.3% / 95.6%</td>
    </tr>
    <tr>
      <td>Miss Kobayashi's Dragon Maid Vol. 2</td>
      <td>F1 / Precision / Recall</td>
      <td align="center">66.2% / 70.2% / 62.6%</td>
      <td align="center">92.9% / 95.0% / 91.0%</td>
    </tr>
    <tr>
      <td>Scott Pilgrim Vol. 5</td>
      <td>F1 / Precision / Recall</td>
      <td align="center">80.4% / 77.2% / 83.8%</td>
      <td align="center">95.9% / 94.4% / 97.4%</td>
    </tr>
  </tbody>
</table>

## (3) New navigation mode. `Nav. Animated`
I realized e-ink devices have specific hardware for swiping and exclusive animation transitions (no surprise I guess) so, why not giving that to Panels+!? (This is only available in Kindle, Kobo, and supported e-ink devices, doesn´t work in Android and Desktop/Linux)

https://github.com/user-attachments/assets/091835ec-11c5-48a3-a22b-60d60e2700b0

## Secondary features
Not only the previous ones, I've added many other qualities of lifes features!
<div align="center">

<table>
<thead>
<tr>
<th align="center">Feature</th>
<th align="left">Description</th>
</tr>
</thead>
<tbody>

<tr>
<td align="center"><strong>Per-Document Settings Persistence</strong></td>
<td>
<strong>Remember preferred settings for every individual manga or comic</strong>
<br><br>
Panels+ now remembers your reading preferences on a per-book basis. You can read a Western comic in <strong>Comic mode</strong> with <strong>Margin crop</strong>, then switch to an action manga using <strong>Manga mode</strong>, <strong>Strict crop</strong>, and <strong>Animated navigation</strong>.
<br><br>
As soon as you reopen a title, Panels+ automatically restores its previous configuration, so you no longer need to reconfigure your preferred reading setup every time you switch between books.
</td>
</tr>

<tr>
<td align="center"><strong>Invert Tap &amp; Swipe Controls</strong></td>
<td>
<strong>Fine-grained customization for touch navigation and gesture flow</strong>
<br><br>
Default swipe gestures and tap zones now naturally mirror the selected reading direction: <strong>Manga mode</strong> advances to the right, while <strong>Comic mode</strong> advances to the left.
<br><br>
If you prefer the opposite behavior, the new <strong>Invert tap screen direction</strong> and <strong>Invert panel swipe direction</strong> options let you customize taps and gestures independently.
</td>
</tr>

<tr>
<td align="center"><strong>More Config... Menu</strong></td>
<td>
<strong>A dedicated place for advanced Panels+ configuration</strong>
<br><br>
Important Panels+ settings have been moved out of the main KOReader menu and consolidated under the new <strong>More Config...</strong> button, keeping the primary interface cleaner while making advanced options easier to find.
<br><br>
This menu includes configuration for <strong>per-document settings persistence</strong>, <strong>tap direction inversion</strong>, and <strong>panel swipe direction inversion</strong>.
<br><br>
<div align="center">
<video src="https://github.com/user-attachments/assets/9df75a2c-696e-4c73-8ac9-f67889a0b5ff" alt="Panels+ More Config menu" width="520">

</div>
</td>
</tr>

<tr>
<td align="center">
<strong>Keyboard Navigation</strong><br>
<code>A</code> / <code>D</code> &amp; Arrow Keys
</td>
<td>
<strong>Navigate panels using physical keyboards</strong>
<br><br>
Readers using devices with built-in hardware keyboards or paired Bluetooth keyboards can now navigate panels without reaching for the touchscreen.
<br><br>
Use <code>A</code> for the previous panel and <code>D</code> for the next panel, or use <code>ArrowLeft</code> and <code>ArrowRight</code>.
<br><br>
</td>
</tr>

<tr>
<td align="center"><strong>Device Rotation Zoom Retention</strong></td>
<td>
<strong>Maintain panel framing and zoom across screen rotation</strong>
<br><br>
Rotating the device while zoomed into an image or reflowable book now properly recalculates and preserves the current panel framing and zoom level.
<br><br>
Previously, rotating the screen could reset the zoom or allow KOReader's global document settings to overwrite the active Panels+ view.
<br><br>
</td>
</tr>

<tr>
<td align="center">
<strong>Spanish Translation</strong><br>
<code>i18n</code>
</td>
<td>
<strong>Full localization architecture with a hand-crafted Spanish translation</strong>
<br><br>
Panels+ is now fully localizable through a new <strong>internationalization (i18n)</strong> system.
<br><br>
Version 1.4.0 includes a complete Spanish translation covering viewer buttons, menus, dialogs, settings, and configuration descriptions. A contributor guide is also available for anyone interested in bringing Panels+ to additional languages.
<br><br>
<div align="center">
<img width="670" height="1042" alt="image" src="https://github.com/user-attachments/assets/b5c54d61-cf2f-4312-baf6-8d4ccd10f800" />
</div>
</td>
</tr>

<tr>
<td align="center"><strong>Package Manager Integration</strong></td>
<td>
<strong>One-click installation through KOReader package managers</strong>
<br><br>
Installing and updating Panels+ is now easier than ever. With a standardized <code>manifest.json</code> and stable release assets, Panels+ can now be discovered and installed through both the <strong>KOReader Plugin Appstore</strong> (<code>appstore.koplugin</code>) and the <strong>ZEN Package Manager</strong> (<code>zen_ui.koplugin</code>).
</td>
</tr>

</tbody>
</table>




</div>

## Fixes

- Fixed reading flow sequencing where panels in complex or irregular Western comic layouts were visited out of narrative order.
- Fixed stacked vertical panels in Manga mode causing erratic jumps instead of following top-to-bottom reading order within columns.
- Fixed device orientation being reset or overwritten by KOReader's global document configuration when changing orientation inside Panels+.
- Fixed panel zoom level not being restored properly when rotating the screen while reading embedded images in reflowable books.
- Fixed reversed swipe directions in Manga and Comic modes so that swipe gestures naturally align with reading flow (with an option to invert if preferred).
- Fixed "Smooth" navigation ignoring the "With margin" crop setting and losing panel margin during camera pans.
- Fixed smooth navigation options not being available for embedded images in reflowable formats (.epub, .mobi, .kepub).
- Fixed physical page-turn button navigation regressions on Kobo hardware and Bluetooth page-turner devices.
- Fixed sudden viewer close / crashes when a document was closed or modified by external plugins by adding safe-guards.
- Shortened and cleaned up verbose menu labels (e.g. `[Text Selection]: Touch & hold`).
- Fixed potential memory leaks and redundant page rasterizations when navigating across consecutive embedded images.
- Reduced CPU overhead and added reusable scratch buffers to keep panel detection snappy on low-RAM e-ink readers.

## Upgrading

Copy `panels_plus.koplugin` over your existing folder and restart KOReader. Your settings and reading progress are kept. All new navigation options (including Nav. Animated and inverted tap/swipe controls) can be configured directly from the panel viewer's "More config..." menu.

## Author

- KristanLaimon

---

Update: 13th October 2026 
## New Supported Language: `Chinese Simplified` thanks to @IMJXXL from ["PR"](https://github.com/KristanLaimon/PanelsPlus/issues/12)
<img width="40%" alt="image" src="https://github.com/user-attachments/assets/0cad18fe-b526-4b03-a0f1-cfa44217d17f" /> <img width="40%" alt="image" src="https://github.com/user-attachments/assets/e34333a0-15f1-4cbb-8c7d-60881df1c1be" />
<em>You can access this by simply changing your KOReader language.</em>
Available in `panelsplus_1-4-0-with-chinese-simplified.zip` release.

You can download any zip, both are Identical. The canonical zip is `panels_plus.koplugin.zip`, but kept `panels_plus-1.4.0.zip` for compatibility in ZenPM database's plugin metadata.
