# v3.9.0 · 2026-12-20

# Release v3.9.0

## What's Changed / 变更说明

### 中文 (Simplified Chinese)
- **游戏式新手引导**：新增首次安装 / 首次升级到本版本时触发的交互式引导（`settings/onboarding.lua`），包含趣味「文笺高手/小白」问答与连点彩蛋、改动后预览教学、6 张分步技能卡片（支持跳过介绍与上下翻卡）、EPUB 对话样式批量处理引导（包含当前打开的书，重命名为「书名-作者.epub」，支持备份到隐藏文件夹 / 留在原处 / 删除原文件三选一，完成后一键重开）以及开局风格推荐。
- **批量设置记忆**：引导执行批量处理时自动将目录、输出模式、备份策略与命名规则同步至 `typefolio_batch_settings`，后续新导入书籍只需重新打开批量菜单即可增量处理（已标注图书自动跳过）。
- **未标注 EPUB 无副本轻提示**：打开尚未添加对话标记且已开启对话样式的 EPUB 时，自动弹出无副本处理提示（按偏好支持备份原书 / 直接覆盖 / 保留原书、批量处理所在文件夹、本书不再提示与稍后再说）；修改对话字体时亦切换为该弹窗，不再强制生成 `.tf_dlg.epub` 副本（原手动副本入口保留兼容旧书）。
- **重玩入口、弹窗安全与双语对齐**：在「使用指南」新增「重新体验新手引导」；统一管理引导弹窗栈与关书清理避免叠层卡死；抽取内置预设共用辅助函数并完成中英双语 1:1 对齐与 `README.md` 更新。
- **对话字体分页预览弹窗**：对话字体选择改用自定义分页弹窗（`settings/font_picker_dialog.lua`），按当前页懒加载字体并用字体本身渲染预览，支持自动定位当前字体页、滑动/翻页键翻页与加载失败回退。

### English
- **Game-style First-run Onboarding**: Added an interactive onboarding wizard (`settings/onboarding.lua`) triggered once on fresh install or first upgrade to this version (`typefolio_onboarding_version`). Includes a playful pro/newbie prompt with a hidden Easter egg, live preview tutorial, 6 step-by-step skill cards (with back/next/skip), guided EPUB dialogue batch tagging (includes the currently open book, renames to `Title-Author.epub`, offers backup / keep in place / delete source, and reopens the book when done), and a starter preset picker.
- **Remembered Batch Preferences**: Onboarding now saves chosen folder, output mode, backup policy, and naming options to `typefolio_batch_settings`, making incremental processing of newly added books one tap away (already-tagged EPUBs are skipped automatically).
- **Copy-free Untagged EPUB Auto-prompt**: Opening an untagged EPUB while dialogue styling is enabled now prompts to process it directly without cached `.tf_dlg.epub` copies (honoring saved preferences for backup / overwrite / keep original, plus batch folder, per-book mute, and defer options). Selecting a dialogue font on an untagged EPUB now uses the same copy-free prompt (manual copy menu entries remain for legacy compatibility).
- **Replay Entry, Safe Dialog Lifecycle & i18n Parity**: Added **Replay beginner guide** under **Help / user guide**; centralized dialog stack cleanup on `onCloseDocument` to prevent stacked or stuck modals; extracted shared built-in preset helpers and updated `zh_CN` / `en` locales (1:1 parity) and `README.md`.
- **Paginated Dialogue Font Picker**: Replaced the dialogue font list with a custom paginated dialog (`settings/font_picker_dialog.lua`) that lazy-loads fonts per page, renders each name in its own typeface, jumps to the active font page, supports swipe/page-turn keys, and falls back gracefully if a font fails to load.

# v3.8.0 · 2026-12-20

# Release v3.8.0

## What's Changed / 变更说明

### 中文 (Simplified Chinese)
- **对话底色彩色模式与中心对称高度**：保留默认灰阶，新增 10 档面向彩墨屏调校的荧光笔底色（暖黄、琥珀橙、薄荷绿、青碧、天蓝、靛蓝、樱粉、珊瑚红、淡紫、羊皮纸）及自定义 `#RGB` / `#RRGGBB` 十六进制色号；新增 `20%–120%` 底色高度调节（默认 `100%`）。横排在 `100%` 时继续由 CSS 原生绘制零额外开销；自定义高度由 `Painter` 以文本行中线上下对称绘制（支持跨行对话，彩色优先 `multiplyRectRGB` 正片叠底保持文字锐利）；竖排沿列水平中线左右对称缩放并保持列内连续。
- **预设校验与解析统一**：`.typefolio.json` 预设导入/导出同步支持校验 `tint_color` 与 `tint_height`；抽取共享函数 `TextNodes.extractDialogueSpans`（支持嵌套 `<span>`），统一横竖排对话标签解析。
- **对话字体显示中文名**：修复 `fontlist` 模块引入路径并懒加载字体元数据，对话字体列表及父菜单当前项支持优先显示中文字体中文名（即使 KOReader 全局语言为英文而插件为 `zh_CN` 仍生效）；实际保存值保持 crengine 内部字体名，重名项自动附加内部名消歧。
- **文档与多语言**：同步更新中英双语语言包、应用内帮助说明与 `README.md`。

### English
- **Dialogue tint color mode & center-symmetric height**: Keeps default grayscale and adds 10 color e-ink highlighter presets (Warm yellow, Amber orange, Mint green, Soft teal, Sky blue, Soft indigo, Blush pink, Coral red, Lavender, Parchment) plus custom `#RGB` / `#RRGGBB` hex colors, alongside adjustable tint height (`20%–120%`, default `100%`). At `100%` height, horizontal mode uses native CSS `background-color` with zero page-turn overhead; custom heights are painted symmetrically around the line center by `Painter` (multi-line spans supported, using `multiplyRectRGB` for crisp text on colored tints). Vertical mode scales tint width symmetrically along the column centerline continuously.
- **Preset validation & shared span parsing**: `.typefolio.json` presets now validate `tint_color` and `tint_height`; extracted shared `TextNodes.extractDialogueSpans` (with nested `<span>` support) for both horizontal and vertical rendering.
- **Localized Chinese dialogue font names**: Fixed the `fontlist` require path and lazily loaded font metadata so the dialogue font picker and summary row display localized Chinese font names (including when Type Folio is set to `zh_CN` under an English KOReader UI). Internal crengine font family names continue to be persisted, and duplicate display names are disambiguated automatically.
- **Docs & i18n**: Updated bilingual locales, in-app help text, and `README.md`.

# v3.7.0 · 2026-12-17

# Release v3.7.0

## What's Changed / 变更说明

### 中文 (Simplified Chinese)
- **自动检测更新与 `gh-proxy.com` 加速下载**：新增启动后每 24 小时已联网静默检查 GitHub Releases 新版本（离线不弹窗打扰），并在阅读器「文笺 → 插件更新」及文件管理器「工具 → 文笺：插件更新」提供手动检查、更新日志预览与跳过此版本功能；默认通过 `https://gh-proxy.com/` 加速代理请求 Release 接口与 `.zip` 安装包下载（支持自定义代理地址，代理异常时自动回退至 GitHub 直连），经 `ffi/archiver` 暂存校验与备份回滚原位安装后提示重启 KOReader。
- **兼容月读（Moon）的对话副本原书关系声明（PR #2 by `@AnkioTomas`）**：在生成单本缓存对话副本与批量导出副本时，在副本同目录写入/更新 `meta.json` 的 `editions` 映射（自动清理失效副本条目并保护已有非同格式文件），便于月读识别对话副本与原书的对应关系。
- **竖排直排引擎全面升级**：重构统一列排器，支持连续段落流 / 每段另起一列、0–2 字首行缩进、竖排避头尾、按 KOReader 实际行高校准列距、列网格水平居中、单列章题垂直居中、界行与单/双边版框（粗细与边框留白可调）以及对话斜体字体支持。
- **竖排侧边状态栏**：开启竖排时页眉/页脚自动移至页面右侧/左侧并正立竖排绘制，正文版心自动避让（计入内侧分割线宽度），新增「竖排仿古」状态栏预设并补充绘制异常 `pcall` 防护。
- **内置全局预设与状态栏精简校准**：将「竖排 · 仿古刻本」升级为完整独立的一级预设（含字体、字号、行距、边距、左右双边版框与侧边状态栏）；新增「番茄小说风格」全局预设及配套状态栏；按真机校准微信读书与 KOBO 原生风格（新增「首行缩进」「正文对齐」微调及章节首页隐藏页眉/页脚修复）；精简 Kindle 及多余竖排预设。
- **信笺线与正文彩色字体增强**：信笺线新增线条模式（逐行 / 整页单线）、线条长度（跟随文字 / 整行）、线条位置（自动 / 上 / 下 / 左 / 右）及文字间距调节；提亮 10 档护眼彩色字体预设，并按「阅读方向 → 正文排版 → 信笺线 → 对话/引用 → 章节」重排菜单分组。
- **全仓架构瘦身与核心缺陷修复**：清理冗余模块与死词条；修复竖排切换字体不立即生效、竖排高亮颜色 cdata 比较导致崩溃、`PresetCodec` 缺失 `encode/decode` 与 `PLUGIN_VERSION` 导致的预设导入/导出失败、`DocSettings` 字段读取兼容、跨预设切换残留状态栏字段、对话副本前缀误匹配、首次写 CSS 目录缺失及批量处理进度框「隐藏」失效等问题。
- **性能与墨水屏响应优化**：竖排高亮框定位改为 O(log N) 二分查找并新增字宽缓存；真正落实 `skip_persist`（新书不静默写 `style_tweaks` 且跳过多余 CSS 重载）；减少开书/关书的 ZIP 与缓存扫描，并将微调子菜单改为懒加载。

### English
- **Automatic Update Checker & `gh-proxy.com` Accelerated Downloads**: Quietly checks GitHub Releases once every 24 hours on startup when already online (without prompting to turn on Wi-Fi), and adds **Plugin updates** menus in both Reader and File Manager for manual checks, release notes preview, and skipping specific versions; routes Release API and `.zip` package downloads through `https://gh-proxy.com/` by default (with customizable proxy URL and automatic direct-GitHub fallback), validates staged packages via `ffi/archiver`, installs with backup/rollback protection, and prompts to restart KOReader.
- **Moon Reader Edition Manifest for Dialogue Copies (PR #2 by `@AnkioTomas`)**: Writes/updates an `editions` entry in `<copy dir>/meta.json` when creating cached single-book or batch-exported dialogue EPUBs (pruning stale entries and preserving non-matching files) so Moon can map dialogue copies back to their source books.
- **Upright Vertical Typesetting Overhaul**: Rebuilt the vertical column layout engine with continuous paragraph flow / per-paragraph columns, 0–2 character first-line indent, vertical kinsoku line-breaking, real CRE line-pitch column calibration, centered column grids, vertically centered single-column headings, column rules & single/double borders (adjustable thickness and padding), and italic dialogue font support.
- **Vertical Side Status Bars**: Automatically relocates the custom header and footer to the right and left page edges with upright vertical rendering in vertical mode, reserves body margins (including inner dividers), adds a "Vertical Classic" bar preset, and guards vertical rendering with `pcall`.
- **Built-in Global Presets & Status Bar Refinement**: Promoted "Vertical · Classic" to a full standalone top-level preset; added the "Fanqie Novel Style" global and status-bar presets; calibrated WeRead and Kobo Native styles (adding first-line indent, text alignment tweaks, and fixing hide-on-chapter-start); removed redundant Kindle and duplicate vertical presets.
- **Ruled Lines & Vivid Reading Palette**: Added ruled-line mode (every line / single line), extent (follow text / full line), position (auto / top / bottom / left / right), and text gap controls; brightened the 10 color font presets for color e-ink panels and reorganized the "Body & chapters" menu hierarchy.
- **Architecture Streamlining & Core Bug Fixes**: Removed redundant modules and dead i18n keys; fixed vertical font switching latency, vertical highlight Blitbuffer cdata crash, broken `.typefolio.json` preset import/export (`PresetCodec.encode`/`decode` and `PLUGIN_VERSION`), `DocSettings` `.data`/`.settings` compatibility, leftover status bar fields when switching horizontal presets, dialogue copy prefix collisions, missing `styletweaks/` directory on first write, and batch progress "Hide" behavior.
- **Performance & E-Ink Responsiveness**: Upgraded vertical highlight box lookup to O(log N) binary search with glyph-width caching; enforced `skip_persist` cleanly on untouched books without redundant CSS reloads; eliminated redundant EPUB ZIP and cache scans on book open/close and made tweak submenus lazy-loaded.

# v3.4.0 · 2026-11-25

# 文笺 (Type Folio) v3.4.0

本次更新重点围绕 **EPUB 对话版图书的批量处理、规范命名导出与安全原地覆盖** 展开，同时引入包内指纹标记，让导出或重命名后的对话版 EPUB 在任何目录下都能零延迟识别并直接应用对话排版。

---

## ✨ 新增功能

### 1. 文件管理器 & 阅读器双入口批量处理
- **文件管理器独立入口**：插件放开 `is_doc_only` 限制（[main.lua](file:///d:/code/typefolio.koplugin/main.lua#L350-L353)），无需打开书籍即可在 KOReader 文件管理器的 **工具菜单** 中打开 **「文笺：批量处理对话图书」**，同时支持直接在其中清理缓存的 `.tf_dlg.epub` 对话副本。
- **阅读器内快捷入口**：在 **「正文与章节 → 对话」** 菜单中新增：
  - **导出规范命名副本到文件夹…**
  - **覆盖当前书为对话版（自动备份）…**
  - **批量处理文件夹内的图书…**

### 2. 两种输出模式：规范导出 & 安全原地覆盖
- **保存到指定文件夹（导出模式）**：
  - 自动解析 EPUB 内部 `META-INF/container.xml` → `.opf` 的 `<dc:title>` 与 `<dc:creator>` 元数据，清洗非法文件名字符后按 **`书名-作者-文笺.epub`** 或 **`书名-作者.epub`** 规范命名导出（「文件名附加『-文笺』后缀」可自由开关）。
  - 支持 **包含子文件夹** 递归扫描与 **导出时保留子文件夹层级**，并自动将原书阅读进度与 `99_typefolio.css` 样式微调启用状态同步到导出副本（[.sdr](file:///d:/code/typefolio.koplugin/tools/epub_batch.lua#L261-L294)）。
- **覆盖原书（可自动备份）**：
  - 始终先生成临时工作文件 `.tf_work.epub` 并完整校验成功后再替换原书，避免中途出错损坏原文件。
  - 默认开启 **覆盖前备份原书**（自动备份至 `.typefolio_backup/`，支持自定义备份目录或关闭备份）。
  - 默认开启 **覆盖时保留原文件名**，完整保留 KOReader 原有 `.sdr` 阅读进度、划线笔记与合集记录；若关闭保留原文件名并按规范改名，也会自动迁移 `.sdr` 并清理旧路径 sidecar。

### 3. 墨水屏友好的异步分步批处理队列
- 通过 `UIManager:scheduleIn` 按本分步让出事件循环，保证墨水屏设备在批量加工期间界面可响应，实时显示 `处理进度 (X / Y)` 并支持中途 **取消**（当前书完成后安全停止）。
- 默认开启 **跳过已标注或已存在的图书**（同时自动跳过当前正在阅读的书籍、`.` 开头隐藏目录、`.sdr`、缓存目录及目标/备份目录）。
- 批处理完成后自动刷新文件管理器目录，并弹出包含扫描总数、成功/跳过/失败统计及逐本明细的 **批量处理报告**。

### 4. 包内指纹 `META-INF/typefolio.tag` 与免后缀识别
- 在生成对话版 EPUB 时同步写入轻量级包内标记 `META-INF/typefolio.tag`（记录版本号、类名 `tf-dlg`、语言及扫描/标注统计）。
- `BookContext` 与批处理扫描器同时支持识别 `.tf_dlg.epub` 文件名、`META-INF/typefolio.tag` 包内标记以及 `<span class="tf-dlg">` HTML 兜底探测：即使将导出或覆盖后的书籍重命名、移动目录，打开时仍可立即识别为已标注对话版并直接生效，避免重复加工。

---

## ⚙️ 新增配置与文档更新

- **新增全局设置键**：`typefolio_batch_settings`（记忆批量处理的源目录、输出模式、目标/备份目录、命名规则与扫描选项）。
- **文档与展示**：[README.md](file:///d:/code/typefolio.koplugin/README.md#L10-L33) 新增集成效果全景截图（`assets/typefolio_showcase.png`）及 3 步复现说明。

---

## 📦 安装与升级

1. 下载并解压发布包，将完整目录 `typefolio.koplugin` 覆盖复制到 KOReader 的 `plugins/` 目录下（如 `koreader/plugins/typefolio.koplugin`）。
2. 重启 KOReader 即可生效。

# v3.3.0 · 2026-11-24

# 文笺 (Type Folio) v3.3.0 Release Notes

> **版本定位**：智能对话副本无缝切换、对话深浅配色与专属字体、系统状态栏防误触锁定、界面去技术化全面收敛。

---

## 🌟 核心更新亮点

### 1. ⚡ 智能对话副本无缝切换与双向进度同步
* **开书自动探测与跳转**：打开未标注的原书时，插件自动检测是否存在对应的 `.tf_dlg.epub` 对话副本；若已开启自动打开，将直接无缝切入副本阅读，无需读者在文件管理器中手动翻找。
* **双向阅读进度实时同步**：
  * 打开或切换副本时，自动将原书的阅读进度（页码、百分比、书签与 XPointer 位置）同步至副本；
  * 在副本中退出或返回原书时，同样自动将最新进度无损回写至原书。
* **安全返回原书**：副本菜单提供「返回原书…」快捷操作，确认返回时自动暂停该书的自动跳转，保留随时切换自由。

### 2. 🎨 对话样式全面升级：字体深浅颜色与独立底色
* **字体颜色（5 档精选灰阶）**：支持将对话文字设为 `默认`、`纯黑`、`深灰`、`中灰`、`浅灰`，通过底层 CSS 高效注入，翻页零卡顿。
* **字体底色（独立调节）**：独立子菜单提供 `底色开启` 开关与 `浅灰` / `中灰` / `深灰` 3 档灰度选择，同时支持父菜单勾选框一键快速启闭。
* **对话字体、加粗与斜体**：自由指定设备已安装字体作为对话专属字体，勾选「字体斜体」，**人物台词自动呈现特色字效，而旁白叙述文字（如“他问我。”）严格保留原生宋体正文字形**！

### 3. 🛡️ 状态栏新增「禁用系统状态栏」防误触锁定
* **单手握持防误触**：在「状态栏」菜单中勾选 **「禁用系统状态栏」**，将一键隐藏 KOReader 原生底栏，并同步开启系统的「设置 → 状态栏 → 锁定状态栏」。
* **彻底告别误触弹窗**：在屏幕下边缘轻触翻页时不再触发系统底栏弹出；取消勾选时自动对称恢复原有状态栏模式并解除锁定。

### 4. 🧹 菜单全面「去技术化」与结构收敛
* **面向读者视角重塑术语**：彻底移除底层实现术语（如「按 class 标记着色」、「DOM 标记」等），全界面统一采用「对话样式」、「对话副本」等直观概念。
* **移除冗余选项**：精简正文与章节菜单，移除着重号与对话动态画笔入口，主菜单更加纯粹专注。
* **全新出版级展示大图**：README 迎来全新大字版 6 大排版特性全景示意海报，零文字遮挡、一目了然。

---

## 📋 详细更新日志

* **对话与副本管理**：
  * [新增] `tools/epub_dialogue_tagger.lua` 增加原书关联元数据，支持根据原书路径/哈希自动寻址对应 `.tf_dlg.epub`。
  * [新增] `main.lua` 增加 `onReaderReady` 钩子，开书自动探测副本并以 `UIManager:nextTick` 调度切换，避免阻塞主线程。
  * [优化] 阅读进度双向互通引擎：在开书与关闭时安全读取并写回 `ReaderSettings`。
  * [新增] 对话菜单精简为视觉样式（开关/字体/颜色/底色/加粗/斜体）与副本管理两段式结构。
* **状态栏**：
  * [新增] `core/koreader_settings.lua` 增加 `isSystemStatusBarDisabled` 与 `setSystemStatusBarDisabled` 接口。
  * [新增] 状态栏主菜单快捷项 `Disable system status bar`（禁用系统状态栏）。
  * [优化] `KOReaderSettings.syncNativeFooterBar` 适配：在锁定禁用状态下防止外部被动重绘。
* **正文与排版**：
  * [精简] 移除「正文与章节」中的着重号相关子菜单。
  * [优化] CSS 生成器支持 `color` 与 `background-color` 灰度变量精确渲染。
* **文档与多语言**：
  * [双语] `zh_CN.lua` 与 `en.lua` 补全所有新增对话参数与状态栏防误触词条。
  * [README] 重构排版特性展示图（超清大字版、避开文字零遮挡、页眉页脚合并说明）。

---

## 📦 安装与升级指南

1. 下载 Release 压缩包解压得到 `typefolio.koplugin` 文件夹。
2. 将其完整复制到阅读设备的 KOReader 插件目录（例如 `koreader/plugins/typefolio.koplugin`）。
3. 重启 KOReader 即可体验全新特性。
