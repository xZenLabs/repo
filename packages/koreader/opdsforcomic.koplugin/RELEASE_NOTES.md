# 0.1.10 · 2026-12-30

## 0.1.10 (2026-12-30)

### 中文

面向全分辨率漫画阅读的系统性零卡顿优化与可视化状态透视版本（在 Kobo Aura One LE 512 MB 单核 ARMv7 实机完成 8 档分辨率压测验证）：

- **全档位中大图后台预解码 + 后台 LUT 加黑**：
  - 将后台低优先级子进程预解码扩展至所有中大图（PNG/WebP ≥ 1 Mpx、JPEG ≥ 1.5 Mpx），消除 `1600×2400` 等常见单页在主线程 `320–450 ms` 的预热卡顿；
  - 关闭自动裁剪时，Gamma LUT 加黑直接在后台子进程完成，主线程 `prewarm: warmed` 中位数从 `364 ms` 降至 **`1 ms`**；
  - 超大黑白 WebP 自动按预算降采样，避免超过 10 MiB 准入上限而跳过预解码和缓存。
- **全比例流式 `k×k` 盒滤 + 两趟 FFI 双线性协作式分片预缩放**：
  - 新增 `k = 1 / 2 / 4` 流式行缓冲抗锯齿降采样 + 定点双线性缩放（覆盖 `0.125×–0.99×` 全比例），无需整张中间图，比 MuPDF 快 `1.7–3.2×`；
  - 空闲预缩放按每帧 ~40 万像素分片执行，Kobo 实测 `1600×2400` 至 `6000×4000` 全档位**单帧主线程峰值稳控在 `16–23 ms`**，片间及时响应触控与遥控翻页；若提前翻到该页自动接力算完剩余行。
- **6 槽 / 16 MiB 预缩放 LRU & 修复 `learnSlots` 误清缓存**：
  - 预缩放 LRU 从 3 槽 / 8 MiB 扩容至 **6 槽 / 16 MiB**（对齐 `STASH_DEPTH = 6`）；
  - 修复拆页模式下学到单页（`learnSlots(page, 1)`）时清空整个预缩放缓存的问题，改为保留前页并仅偏移后续槽位，往返翻 1–5 页及开关底栏稳稳命中 **`~8 ms`**。
- **前景快速翻页半路接力正在下载的预取页（`Worker:join`）**：
  - 快速连翻恰好追上正在下载的页时，不再强杀重下，而是仅取消无关通道并直接接力收完，减少弱网/连翻重复等待。
- **长按底栏页码弹出单页状态卡**：
  - 平时底栏保持极简 `当前 / 总页`；**长按页码**按需弹出清晰状态卡，直观展示分辨率、加载来源与耗时（已解码缓存 / 预取接力 / 磁盘 / 网络 / 内存）、渲染方式与耗时、预缩放与原图缓存槽位及实时内存占用，无需开调试日志即可一键定位慢点。

**安装**：下载下方 `opdsforcomic.koplugin.zip`，解压出 `opdsforcomic.koplugin` 文件夹（共 11 个 `.lua` 文件）整体覆盖到 KOReader 的 `plugins/` 目录，完全退出再重启 KOReader。

---

### English

All-resolution zero-stutter paging, streaming cooperative downscaling, in-flight prefetch handoff, and on-demand page telemetry (stress-tested across an 8-tier resolution matrix on a 512 MB single-core ARMv7 Kobo Aura One LE):

- **Format-aware background pre-decoding & off-UI-thread Gamma LUT**:
  - Extends low-priority background subprocess pre-decoding to medium-to-large pages (PNG/WebP ≥ 1 Mpx, JPEG ≥ 1.5 Mpx), removing `320–450 ms` UI-thread decode stalls on common `1600×2400` chapters;
  - Applies FFI LUT gamma darkening inside the background child process whenever Auto-crop is off, cutting UI-thread `prewarm: warmed` median from `364 ms` to **`1 ms`**;
  - Downscales oversized monochrome WebP images to fit decode/stash budgets (≤ 10 MiB) so they benefit from Predecode and caching just like PNG/JPEG.
- **Streaming `k×k` box (`k=1/2/4`) + 2-pass FFI bilinear cooperative chunked scaling**:
  - Covers all reduction factors from `0.125×` to `0.99×` using only a ~2 KB scratch row (no full intermediate allocation, `1.7–3.2×` faster than MuPDF);
  - Yields to touch/remote events every ~400k output pixels (**`16–23 ms` max UI tick** measured across `1600×2400` through `6000×4000` on Kobo), resuming remaining rows seamlessly if the user turns early.
- **6-slot / 16 MiB prescaled LRU & non-destructive `learnSlots` shift**:
  - Expands `prescaled_cache` from 3 slots / 8 MiB to **6 slots / 16 MiB** (matching `STASH_DEPTH = 6`);
  - Preserves all earlier cached pages (and shifts later slots) when `learnSlots` learns a single-page sheet in Split mode instead of wiping the cache on every new page, keeping 1–5 page back-turns and toolbar redraws at **`~8 ms`**.
- **In-flight prefetch lane join (`Worker:join`)**:
  - Rapid flips catching up to an active download now join the matching prefetch lane (cancelling only the unrelated lane) instead of killing and restarting the HTTP request from byte 0.
- **Long-press toolbar page counter for on-demand page stats**:
  - Keeps the toolbar counter minimal (`current / total`); **long pressing the page counter** opens an on-demand card displaying image resolution, load source & timing, render/scale timing, prescaled/raw cache usage, and live RAM (RSS / available).

**Installation**: Download `opdsforcomic.koplugin.zip` below, extract the `opdsforcomic.koplugin` folder (11 `.lua` files), overwrite it in KOReader's `plugins/` directory, and fully restart KOReader.

# 0.1.9 · 2026-12-29

## 0.1.9 — 漫画单格长按放大、后台预解码极速翻页与超大彩页/巨型 PNG 秒开

本版围绕 512 MB 黑白墨水屏的流畅阅读与极端大图抗压进行了全面升级：新增漫画单格长按放大（支持横长格自动横转）、独立低优先级后台子进程预解码与预缩放管线、512 Mpx 子进程隔离分带流式 PNG，以及针对 100–160 Mpx 超大渐进式彩页的 HTTP 流式提前截断 + 100% 无分支 ARMv7 JIT 秒解方案。

### 更新内容

- **漫画单格长按放大（Panel Zoom，新增 `opdsforcomic_panel.lua`）**：
  - 长按漫画画面自动识别并弹窗放大所在漫画格，采用自适应亮度直方图（兼容加黑页面、深色出血页与裁边页）及同页缓存复用。
  - 跨格出血或无框画面自动以长按点为中心裁出 2× 局部区域兜底，保证每次长按都有用。
  - 横长条漫画格在竖屏下自动旋转 90° 撑满屏幕；「显示方式」面板新增「分格放大」与「分格横转」两个独立开关（均默认开启）。
  - 弹窗内**单击任意处**或按**遥控翻页键**即刻关闭回到整页；全刷清残影继续由长按底栏「适屏」图标触发。
- **后台子进程预解码与极速翻页（新增 `opdsforcomic_predecode.lua`）**：
  - 大图在低优先级子进程（`nice +5`）中后台预解码，采用 2 槽 LRU `ready_list` 与匿名 `/tmp` 零拷贝传输；翻页恰好命中正在解码的页时自动升优至 `nice 0` 半路接力（`joined inflight`），零重复算力。
  - 新增 3 槽空闲预缩放 LRU（横竖屏往返不清空）并与后台预解码错峰调度避免单核 CPU 争抢；实机连续 24 页测试实现 **100% ≤ 30 ms** 翻页准备（中位 `12 ms`，预缩放显示 `9 ms`）。
  - 灰度 Gamma 加黑升级为 256 字节无分支 4 像素 `uint32_t` FFI LUT（与 MuPDF `fz_gamma_pixmap` 逐像素 0 误差），显著降低 UI 线程耗时。
  - 前景缺页下载完成后、进入同步 PNG 解码前立刻异步拉起下一页预取（网络 I/O 与解码并行），拆页模式预取跑道放宽至前方 3 跨页，并支持 Wi-Fi 断网重连后自动恢复预取；`STASH_DEPTH` 放宽至 6 槽（仍受 20 MiB 总上限约束）并在内存充裕时免误清。
- **超大彩页与巨型 PNG 全格式抗压（512 MB 黑白屏零卡死）**：
  - **超大渐进式彩页 JPEG（`SOF2`）**：对全图 DCT 系数超过 `180 MiB` 且尺寸 `>= 5600×4000` 的超高清渐进彩页，在 HTTP `sink` 层通过增量状态机 `createEarlyDcWatcher()` 实时扫描并在 DC 扫描完成（`Al <= 2`）立刻断开连接（仅下载前 1–4 MB，节省 90%+ 流量），再交由 100% 无分支单 Trace ARMv7 JIT 解码器以 1/8 原生屏分辨快速出图——实机上 `6071×8598` YCCK 与 `14998×9743` YCbCr 等 100–160 Mpx 怪兽彩页从原数十秒/爆内存降至 **`~1–2 秒` 开图（预取命中后 `6–177 ms`）**，常规尺寸彩页与基线 `SOF0` JPEG 零误伤。
  - **原生 CMYK / YCCK 灰度转换与动态内存上限**：`libturbojpeg` 按实时物理内存动态设定 `TJPARAM_MAXMEMORY`（32–240 MB 留足 ≥ 96 MB 物理余量），原生支持 CMYK / YCCK 与 RGB 转灰度。
  - **巨型 PNG 分带流式解码（最高 512 Mpx / 65536）**：超过 64 MiB 工作预算的非交错 PNG 自动走子进程隔离的 `libpng` + Leptonica `pixScaleSmooth` 4 MiB 水平分带流式解码（实机 288 Mpx 测试峰值总内存仅 ~29 MB，损坏流绝不拖垮主进程）；大尺寸 RGBA 自动铺白转灰度；当「自动裁剪」与「分格放大」均关闭时自动切换 `exactFitTarget` 1:1 视口原生解码免除二次缩放。
  - **实时物理内存护栏与防误触修复**：通过 `/proc/meminfo` 与 `VmRSS` 实时防 OOM 冻结；修复单页在拆页模式下被重复预解码的问题；修复右/左边缘点击时拇指轻微外滚被误判为反向滑屏翻回上一页的问题。
- **文档**：同步更新中英文 README 与 [GitHub Wiki](https://github.com/hugo1120/opdsforcomic.koplugin/wiki) 全部页面。

### 安装与验证

1. 从本页 Assets 下载 **`opdsforcomic.koplugin.zip`**，解压出 `opdsforcomic.koplugin` 文件夹。
2. **完全退出 KOReader**，将整个文件夹覆盖到设备 KOReader 安装目录的 `plugins/` 下（Kobo 通常为 `.adds/koreader/plugins/`，Kindle 通常为 `koreader/plugins/`）。
3. 重新启动 KOReader。开启调试日志时应可见 `[perf-fixes 0.1.9]`。

**本版新增 2 个模块，共包含 11 个 Lua 文件，请整体覆盖安装**，不要只替换单个文件。

验证涵盖 11/11 Lua 文件的真实 LuaJIT 2.1 编译加载及 `streamPages = 60/60` upvalue 上限检查、全部 9 套自动化回归测试套件，以及 512 MB Kobo Aura One LE（KOReader v2026.07.2）多轮实机压测与 11/11 MD5 部署校验。

---

## 0.1.9 — Comic panel zoom, background pre-decoding, 512 Mpx streaming PNG & early-stop progressive JPEG DC

This release upgrades both reading ergonomics and extreme-image resilience on 512 MB monochrome e-ink readers: adding long-press comic panel zoom with wide-panel auto-rotation, low-priority background subprocess pre-decoding & idle prescaling, isolated 512 Mpx banded streaming PNG, and HTTP early-stop DC streaming + branchless ARMv7 JIT decoding for 100–160 Mpx progressive colour JPEGs.

### What changed

- **Long-press comic panel zoom (`opdsforcomic_panel.lua`)**:
  - Long press anywhere on a page to detect and pop up the comic panel under your finger, using adaptive histogram thresholding (handling darkened, dark-gutter, and auto-cropped pages) with per-page cached detection.
  - Bleed or borderless pages automatically fall back to a centered 2× crop around the press point so long press always works.
  - Wide horizontal panels auto-rotate 90° to fill portrait screens; independent `Panel zoom` and `Auto-rotate` toggles are available in the Display panel (both enabled by default).
  - Dismiss immediately with a **single tap anywhere** or a **remote page turn**; instant full refresh stays bound to long pressing `Scale` on the toolbar.
- **Background subprocess pre-decoding & ultra-fast paging (`opdsforcomic_predecode.lua`)**:
  - Decodes oversized sheets in a low-priority (`nice +5`) child process with a 2-slot LRU `ready_list` and zero-copy anonymous `/tmp` transfer; turning onto a page mid-decode promotes the child to `nice 0` and joins it (`joined inflight`) with zero wasted work.
  - Added a 3-slot idle prescaling LRU (preserved across rotate-and-back) staggered against pre-decoding to prevent single-core contention — measured on device at **100% ≤ 30 ms** turn prep (`12 ms` median, `9 ms` prescaled display) across 24 consecutive turns.
  - Upgraded grayscale gamma darkening to a branchless 256-byte 4-pixel `uint32_t` FFI LUT matching MuPDF `fz_gamma_pixmap` bit-for-bit with lower UI latency.
  - Overlaps next-page background prefetching during synchronous foreground decodes, keeps a 3-sheet forward prefetch runway in split mode, auto-resumes prefetch on `NetworkConnected`, raises `STASH_DEPTH` to 6 (within the 20 MiB total cap), and skips unnecessary stash drops when physical RAM is plentiful.
- **Giant colour cover & oversized PNG resilience (512 MB monochrome screens)**:
  - **Oversized progressive colour JPEGs (`SOF2`)**: progressive JPEGs whose full DCT coefficient buffer exceeds `180 MiB` (`>= 5600×4000`) trigger `createEarlyDcWatcher()` inside the HTTP `sink` to close the socket cleanly as soon as DC scans (`Al <= 2`) finish (downloading ~1–4 MB, saving 90%+ bandwidth), decoded via a 100% branchless single-trace ARMv7 JIT 1/8 DC decoder — turning 100–160 Mpx YCbCr/YCCK covers from 24–73 s / OOM stalls into **~1–2 s opens (`6–177 ms` when prefetched)** while leaving normal pages and baseline (`SOF0`) JPEGs untouched.
  - **Native CMYK / YCCK grayscale conversion & dynamic memory bounds**: sets `TJPARAM_MAXMEMORY` (32–240 MB) from live available RAM (preserving >= 96 MB headroom) and converts CMYK/YCCK/RGB directly to grayscale.
  - **Banded streaming PNG up to 512 Mpx / 65536**: non-interlaced PNGs exceeding the 64 MiB working budget stream in ~4 MiB horizontal bands inside an isolated child process using `libpng` + Leptonica `pixScaleSmooth` (measured at ~29 MB peak total RSS on a 288 Mpx PNG, crash-isolated against corrupt streams); flattens oversized alpha PNGs onto white; switches automatically to 1:1 `exactFitTarget` viewport sizing when both Auto-crop and Panel zoom are off.
  - **Physical RAM guards & gesture/cache fixes**: live `/proc/meminfo` + `VmRSS` OOM protection; fixed duplicate pre-decoding of single-page sheets in split mode; fixed outward bezel thumb-rolls near the left/right edges being misread as reverse swipes.
- **Docs**: updated bilingual README and all [GitHub Wiki](https://github.com/hugo1120/opdsforcomic.koplugin/wiki) guides.

### Installation and validation

1. Download **`opdsforcomic.koplugin.zip`** from Assets and extract the `opdsforcomic.koplugin` folder.
2. **Quit KOReader completely**, then overwrite the plugin folder inside KOReader's `plugins/` directory (`.adds/koreader/plugins/` on Kobo, `koreader/plugins/` on Kindle).
3. Restart KOReader. Debug logs should show `[perf-fixes 0.1.9]`.

**This release ships 11 Lua files (2 new modules) — overwrite the whole folder.**

Validated under LuaJIT 2.1 (all 11 files + `streamPages = 60/60` upvalue ceiling check), all 9 automated regression suites, and multi-session on-device Kobo Aura One LE (KOReader v2026.07.2) benchmarks & 11/11 MD5 deployment verification.

# 0.1.8 · 2026-12-24

## 0.1.8 — 全方向旋转、图标化交互升级、阅读后自动刷新与渠道快捷方式

本版聚焦日常墨水屏阅读交互与多书库效率：补全 4 向全方向旋转并全面图标化显示/跳页/章节/菜单弹窗，加入退出阅读后自动刷新「阅读历史」等目录页，并推出设备端一键创建的渠道与子目录 `.opdscomic` 快捷方式。

### 更新内容

- **阅读后自动刷新目录与阅读历史**：退出章节后等待后台进度上报队列空闲，再以非阻塞子进程绕过 ETag/304 异步刷新当前 OPDS 目录（覆盖 Suwayomi `History`、Komga `Keep Reading` / `On Deck` 等），返回目录即见最新进度；章节内切换时自动跳过无谓刷新。
- **全方向 4 向旋转与图标化显示面板**：
  - 长按工具栏「旋转」打开极简图标化「显示方式」面板：顶部一排按 KOReader 标准顺序提供 **4 向全方向图标**（左转 90° CCW / 0° 正向 / 右转 90° CW / 180° 倒置），下接单页 / 双页 / 拆页、从右到左 / 从左到右、封面单页与反转翻页。
  - 左右 90° 互切直接复用当前已解码缓冲，不重解图片也不拆双页；90° 方向采用插件独立设置，不污染 KOReader 全局旋转偏好。
  - 全部图标状态指示升级为**图标下方短黑指示条**并去除冗余竖分隔线；跳页弹窗精简为单排 4 图标（首页 / 末页 / 取消 / 确认）；明暗调节去除多余说明并增加 `1.0` 一键重置；章节导航改用 `▶`/`◀`/`●` 与单排 3 图标底栏。
- **手势与工具栏交互升级**：
  - 适屏状态支持左右滑动翻页，屏蔽屏幕中部向下滑误关阅读器（保留两侧 1/8 区域缩放手势）；新增「反转翻页」可同步反转点按与横滑方向。
  - 底部工具栏状态栏精简为 `当前 / 总页`；长按「适屏」手动全刷清残影，长按「关闭」直返章节列表。
  - 书库目录右侧新增右对齐进度列（`5/20` / `✓`）；返回目录自动恢复上次停留页码；子目录菜单新增手动刷新与 Suwayomi 章节长按 4 图标菜单（系列章节表 / 从头阅读 / 选页阅读 / 详情）。
- **渠道与子目录 `.opdscomic` 快捷方式（设备端一键创建）**：
  - 根书库列表长按某书库新增「创建快捷方式」，进入任意子目录（如「阅读历史」/ `Keep Reading` / 某漫画）后点击左上菜单顶排 **`bookmark` 书签图标**，可直接在 KOReader 当前文件目录生成直达快捷方式（自动过滤非法字符、同名二次确认覆盖、保存后自动刷新书架）。
  - `.opdscomic` 绝不保存明文密码；打开时按 `server` 书库名 → 精确 URL → 最长前缀 → 含端口同源（`scheme://host:port`）复用插件内已存账号，同域名多端口不串号、跨设备可直接复用。
  - 100% 兼容原有空文件（未命中书库名的空文件继续打开总列表；与书库同名的空文件直达该书库）；打开阅读历史类快捷方式自动绕过缓存拉取最新记录。
- **文档**：更新中英文 README，补充详细使用文档入口（[GitHub Wiki](https://github.com/hugo1120/opdsforcomic.koplugin/wiki)）。

### 安装与验证

1. 从本页 Assets 下载 **`opdsforcomic.koplugin.zip`**，解压出 `opdsforcomic.koplugin` 文件夹。
2. **完全退出 KOReader**，将整个文件夹覆盖到设备 KOReader 安装目录的 `plugins/` 下（Kobo 通常为 `.adds/koreader/plugins/`，Kindle 通常为 `koreader/plugins/`）。
3. 重新启动 KOReader。开启调试日志时应可见 `[perf-fixes 0.1.8]`。

**本版包含 9 个 Lua 文件，请整体覆盖安装**，不要只替换单个文件。

验证涵盖 9/9 Lua 文件的真实 LuaJIT 2.1 编译加载及 60 upvalue 上限检查、全部本地回归套件、4 向旋转全状态机测试与 10 项多端口快捷方式行为测试，以及 512 MB Kobo Aura One LE（KOReader v2026.07.2）实机部署校验（9/9 MD5 一致）。

---

## 0.1.8 — 4-way rotation, icon-first UI, post-reading auto refresh & catalog shortcuts

This release focuses on daily e-ink ergonomics and multi-server workflows: full 4-way orientation support, a streamlined icon-first reader UI, automatic catalog/History refresh after reading, and one-tap per-catalog / subcatalog `.opdscomic` shortcuts.

### What changed

- **Automatic post-reading catalog & History refresh**: after closing the reader and letting the background progress-report queue drain, the current OPDS feed (including Suwayomi `History`, Komga `Keep Reading` / `On Deck`) refreshes asynchronously in a worker bypassing ETag/304 so updated progress appears right away; chapter-to-chapter switches skip redundant refreshes.
- **Full 4-way rotation & icon-first Display panel**:
  - Long pressing `Rotate` opens an icon-first Display panel with KOReader's standard **4-way orientation row** (90° CCW / 0° upright / 90° CW / 180° upside-down), followed by Single / Two-page / Split, RTL / LTR, Cover-first, and Flip-tap.
  - Switching 90° CW ↔ 90° CCW reuses the current decoded buffer without re-decoding or leaving two-page mode, stored under a plugin-local setting so KOReader's global rotation preference stays untouched.
  - Replaced heavy full-cell inversions with subtle bottom underline indicators and removed redundant vertical dividers; streamlined `Go to` into a 4-icon row, added one-tap `1.0` reset in Tone, and modernized the chapter navigator (`▶`/`◀`/`●` + 3-icon footer).
- **Gestures & toolbar upgrades**:
  - Added fit-to-screen horizontal swipe page turns and center south-swipe accidental-close protection (preserving side 1/8 zoom strips); added a "Flip tap" toggle that inverts both tap and swipe directions.
  - Simplified the toolbar status line to `current / total`; long press `Scale` for an instant full refresh; long press `Close` to return straight to the chapter list.
  - Added a right-aligned progress column (`5/20` / `✓`) in catalog lists, automatic page restoration on `Return`, manual catalog reload, and a 4-icon Suwayomi chapter hold menu (series list / start from page 1 / choose page / details).
- **Per-catalog & subcatalog `.opdscomic` shortcuts (one-tap device creation)**:
  - Long press any root server (`Create shortcut`) or tap the **`bookmark` icon** in any subcatalog menu (History, Keep Reading, a library, or a series) to create a `.opdscomic` shortcut directly in your current FileManager folder (with FAT32 filename sanitization, overwrite confirmation, and automatic folder refresh).
  - Never writes plaintext passwords; resolves saved credentials by server name → exact URL → longest prefix → normalized `scheme://host:port` origin so multi-port hosts never mix accounts and shortcuts work cleanly across devices.
  - Fully backwards-compatible with empty `.opdscomic` files; opening History / Keep Reading / On Deck shortcuts bypasses stale feed cache.
- **Docs**: updated bilingual README and added links to the [GitHub Wiki](https://github.com/hugo1120/opdsforcomic.koplugin/wiki).

### Installation and validation

1. Download **`opdsforcomic.koplugin.zip`** from Assets and extract the `opdsforcomic.koplugin` folder.
2. **Quit KOReader completely**, then overwrite the plugin folder inside KOReader's `plugins/` directory (`.adds/koreader/plugins/` on Kobo, `koreader/plugins/` on Kindle).
3. Restart KOReader. Debug logs should show `[perf-fixes 0.1.8]`.

**This release ships 9 Lua files — overwrite the whole folder.**

Validated under LuaJIT 2.1 (all 9 files + 60-upvalue ceiling check), full regression suites, 4-way rotation transition checks, 10 multi-port shortcut scenarios, and on-device Kobo Aura One LE deployment (9/9 MD5 verified).

# 0.1.7 · 2026-12-24

## 0.1.7 — 面板级低内存 PNG 提速、双通道预取与全模块稳定性加固

本版在 0.1.6 低内存阅读的基础上，按设备屏幕面板尺寸重新定尺超大 PNG 解码目标以缩短翻页等待，升级双通道并行预取与缓存配额，并完成了一次覆盖全部模块的内存、异步状态机与边界条件加固。

### 更新内容

- **按面板尺寸缩放超大 PNG（仅黑白屏）**：低内存 PNG 解码目标由固定 8 MiB 改为**屏幕面板 × 1.15**（拆页模式自动保留 2 倍预算以防半页发糊，无法读取屏幕尺寸时回退 8 MiB）；Leptonica 缩图改为缩小比例低于 `0.55` 才走面积平均、以上走双线性，减少无谓像素计算与显示前二次缩放耗时。JPEG 因 TurboJPEG 仅支持离散档位，刻意保留独立 8 MiB 预算以避免缩过头。
- **双通道并行预取与缓存调优**：后台预取升级为双通道并行（带在飞去重，避免重复下载），进章后的首次翻页预取零延迟启动；解码缓存上限由 8 / 16 MiB 调整为单张 **10 MiB**、合计 **20 MiB**，压缩字节缓存目标提升至 **12 MiB**。支持按阅读方向优先准入、大图软回收保留最新一条缓存且不再中途打断后台预取，以及内容等价时的旋转缓存复用。
- **撤销进章节自动横屏旋转**：无条件撤销 KOReader `ImageViewer` 在进入章节时对跨页图或双页合成图触发的自动旋转，同时省去一次多余重解码。
- **内存安全与稳定性加固**：
  - 为带透明通道的 PNG（color type 4/6）及 WebP 补齐解码像素倍率判定与预算护栏，防止大图绕过低内存保护导致 OOM；黑白屏 MuPDF 解码跳过无用的 BGR 转换。
  - 补全 `Blitbuffer`、原生 pixmap、子进程 FD、待机锁与进度弹窗在异常分支、快速切模式和关闭阅读器时的释放逻辑。
  - 隔离过期异步回调，采用单调时钟计算耗时与超时（不受系统校时跳变影响），修复子进程管道读边界与熔断清理，快速连翻或弱网下不再串页或卡死。
  - 修复拆页/双页/旋转/跨章组合边界、OPDS XML 实体与异常字段解析；收紧 `.opdscomic` 快捷方式提供器注册条件，避免干扰 KOReader 全局菜单并确保与内置 `opds.koplugin` 互不冲突。
- **文档更新**：README 补充 MangaAlpha 服务端地址、说明与友链。

### 安装与验证

1. 从本页 Assets 下载 **`opdsforcomic.koplugin.zip`**，解压出 `opdsforcomic.koplugin` 文件夹。
2. **完全退出 KOReader**，把整个文件夹覆盖到设备实际 KOReader 安装目录的 `plugins/` 下（Kobo 通常为 `.adds/koreader/plugins/`，Kindle 通常为 `koreader/plugins/`）。
3. 重新启动 KOReader。开启调试日志时应可见 `[perf-fixes 0.1.7]`。

**本版包含 9 个 Lua 文件，请整体覆盖安装**，不要在旧目录上只替换部分文件。

验证包括全模块静态审计与修复、9/9 Lua 文件的 LuaJIT 2.1 编译加载及 60 upvalue 上限检查、463 项本地自动化回归测试，以及 512 MB Kobo Aura One LE（KOReader v2026.07.2）实机部署验证。

**已知边界**：低内存路线仍只作用于黑白屏的 PNG / JPEG；超大 PNG 缩至面板 × 1.15 后，正常适屏阅读清晰度不变，主动高倍率放大时的细节上限低于 0.1.6 的 8 MiB 副本；拆页进度仍按源图记录。

---

## 0.1.7 — Panel-sized low-memory PNG, dual-lane prefetch, and full-module hardening

Building on 0.1.6's low-memory decoder, this release targets the screen panel size for oversized PNGs to cut page-turn wait times, upgrades background prefetching to two parallel lanes with tuned cache budgets, and hardens memory management, async state, and edge cases across all modules.

### What changed

- **Panel-sized low-memory PNG scaling (monochrome screens)**: the low-memory PNG target moves from a fixed 8 MiB to **screen panel × 1.15** (automatically doubled in split mode so halves stay sharp, falling back to 8 MiB if the screen size is unavailable). Leptonica scaling now uses area-map only below a `0.55` scale ratio and bilinear above it, cutting both decode-side scaling and display-time downscaling. JPEG deliberately keeps its own 8 MiB budget because TurboJPEG scales only in discrete steps and would otherwise drop below screen resolution.
- **Dual-lane parallel prefetch and tuned caches**: background prefetching runs across two worker lanes with in-flight deduplication and zero delay on the first turn in a chapter. Decoded cache limits increase from 8 / 16 MiB to **10 MiB per entry / 20 MiB total**, and the compressed raw-byte target rises to **12 MiB**. Includes directional prefetch admission, keeping the newest decoded entry during soft reclaim without cancelling active workers, and reusing rotation caches when content is unchanged.
- **No unexpected auto-rotation on chapter entry**: unconditionally undoes KOReader `ImageViewer`'s automatic rotation on spreads and two-page composites when entering a chapter, avoiding an unnecessary re-decode.
- **Memory safety and stability hardening**:
  - Added alpha-PNG (color types 4/6) and WebP pixel-budget guards so oversized images cannot bypass memory ceilings and trigger OOM; skipped redundant BGR conversion on monochrome MuPDF decodes.
  - Closed `Blitbuffer`, native pixmap, worker FD, standby-lock, and progress-widget cleanup gaps across error paths, rapid mode switches, and reader close.
  - Isolated stale async callbacks, switched elapsed/timeout tracking to a monotonic clock, and hardened subprocess pipe reads and circuit-breaker cleanup against rapid page turns and poor networks.
  - Fixed split / dual-page / rotation / chapter-navigation edge cases, XML entity and malformed-feed handling, and scoped the `.opdscomic` shortcut provider cleanly so it coexists cleanly with stock `opds.koplugin`.
- **Docs**: added MangaAlpha server address and link to the README.

### Installation and validation

1. Download **`opdsforcomic.koplugin.zip`** from this release's Assets and extract the `opdsforcomic.koplugin` folder.
2. **Quit KOReader completely**, then overwrite the plugin folder under your KOReader `plugins/` directory (`.adds/koreader/plugins/` on Kobo, `koreader/plugins/` on Kindle).
3. Restart KOReader. With debug logging enabled, logs should report `[perf-fixes 0.1.7]`.

**This release ships 9 Lua files — overwrite the whole folder** rather than replacing individual files.

Validated with a full static audit and fix pass, LuaJIT 2.1 compilation and 60-upvalue checks on all 9 Lua files, 463 local regression checks, and on-device verification on a 512 MB Kobo Aura One LE running KOReader v2026.07.2.

**Known boundaries**: the low-memory path still applies to PNG / JPEG on monochrome screens only; panel-sized PNGs preserve fit-to-screen sharpness with a lower high-zoom ceiling than 0.1.6's 8 MiB copy; split mode continues to record progress by source image.

# 0.1.6 · 2026-10-08

## 0.1.6 — 512 MB 设备低内存阅读，超大图不再失败

本版让黑白屏上的超大跨页扫描图走低内存解码：之前会解码失败、占掉大量内存的 9000×6480 级源图，现在可以正常连读和来回翻。同时把 16 万字节的 `opdsforcomic_pse.lua` 拆成职责单一的模块，并按「内存优先」重新定尺缓存。

### 更新内容

- **超大图低内存解码（仅黑白屏）**：超过约 800 万像素的 PNG/JPEG 走新路线——PNG 用设备自带的 libpng 直接解成灰度、再用 Leptonica 原生缩图；JPEG 用 TurboJPEG 在解码时缩小。保留约 800 万像素的灰度阅读副本。适屏阅读的清晰度保持正常，高倍率放大的细节会少于原图。彩色屏和普通尺寸图片仍走原路径。
- **缓存按内存优先重新定尺**：解码后的整页、半页缓存单张上限 **8 MiB**、合计 **16 MiB**（原 32 / 64 MiB）；压缩数据内存缓存目标 8 MiB，并至少保留两页。为 512 MB 设备让出常驻内存。
- **失败语义更正确**：内存不足时保留已下载的原始数据并冷却 10 秒后重试，不再把内存不足当坏图反复重下；只有确认是解码失败才丢弃并重新取图。低内存路线不会偷偷回退到高内存路径，超出预算时给出明确提示。
- **模块拆分**：把 `opdsforcomic_pse.lua` 按职责拆开——`opdsforcomic_perf`（性能计时）、`opdsforcomic_worker`（后台预取子进程）、`opdsforcomic_image`（独立 MuPDF 上下文解码，不再产生中间整幅 RGB 副本）、`opdsforcomic_lowmem`（低内存解码）。运行时 Lua 文件从 5 个增加到 **9 个**。
- **后台预取**：子进程带字节与时间上限、超时抢占、文件描述符与待机锁回收和熔断；临时启动失败按 2 / 4 / 8 / 16 / 30 秒退避重试。
- **章节缓存与进度刷新**：切章时按源页刷新缓存和进度，重绘不再误取消正在进行的预取。

### 实测与取舍

- 已在 512 MB 的 Kobo Aura One 上实测：此前会失败的 9000×6480 级源图章节可正常连读并来回翻，没有出现占位图或内存不足提示；同样的源图在上一版会出现解码失败。
- 代价是这类源图每次翻页都要等解码：约 2200 万像素的源图约 1.4 秒，约 5900 万像素的约 2.6 秒，加上取图合计约 1.5 ~ 4 秒。屏幕刷新本身仍是 0.1 秒级，等待来自解码。源图像素越大越明显。
- 这类超大图不进入解码缓存（每次重新解码），这是为省内存有意做的取舍。
- **不能承诺整个 KOReader 始终低于 200 MB。** 独立 ARM 原生测试进程里，9033×6480 PNG 的完整处理峰值从约 362 MiB 降到约 89 MiB，大 JPEG 约 23 MiB；但真机整机占用还包含 KOReader 自身、字体和当前画面，200 MB 只是告警阈值，不是硬限制。

### 安装与验证

1. 从本页 Assets 下载 **`opdsforcomic.koplugin.zip`**，解压出 `opdsforcomic.koplugin` 文件夹。
2. **完全退出 KOReader**，把整个文件夹覆盖到设备实际 KOReader 安装目录的 `plugins/` 下。Kobo 通常为 `.adds/koreader/plugins/`，Kindle 通常为 `koreader/plugins/`。
3. 重新启动 KOReader。日志中应出现 `[perf-fixes 0.1.6]`。

**本版有 9 个 Lua 文件，请整体覆盖安装**（0.1.5 只有 5 个）；不要在旧目录上只替换部分文件。

验证包括独立代码审查、9 个 Lua 文件的 LuaJIT 加载检查，以及 10,699 项本地检查（含 5,938 项拆页回翻、3,211 项原生低内存解码像素断言与真实 ARM 图片库实测）。图像处理速度和整机内存仍取决于设备与源图。

**已知边界**：低内存路线只作用于黑白屏的 PNG / JPEG，彩色屏和其他图片格式保持原有行为，不等于所有格式都有统一的内存上限；进度按服务器源图保存，重新开章不保证恢复到同一半页。

---

## 0.1.6 — Low-memory reading on 512 MB readers, oversized images no longer fail

This release routes oversized spread scans on monochrome screens through a low-memory decoder: 9000×6480-class source images that used to fail to decode and consume a large amount of memory now stream and page back and forth normally. The 160 KB `opdsforcomic_pse.lua` is split into single-purpose modules, and the caches are re-sized with memory first.

### Changes

- **Low-memory decoding for oversized images (monochrome screens only)**: PNG/JPEG above roughly 8 megapixels take a new path — PNG decodes straight to grayscale with the device's own libpng and is then scaled natively by Leptonica; JPEG is scaled while decoding by TurboJPEG. A ~8-megapixel grayscale reading copy is kept. Fit-to-screen sharpness is unchanged; zooming in shows less detail than the original. Colour screens and ordinary sizes keep the old path.
- **Caches re-sized with memory first**: decoded whole pages and halves retain up to **8 MiB each and 16 MiB in total** (was 32 / 64 MiB); compressed data targets an 8 MiB RAM budget and keeps at least two pages. This frees resident memory on 512 MB devices.
- **Better failure semantics**: on an allocation failure the already-downloaded raw data is kept and retried after a 10-second cooldown, instead of treating an out-of-memory failure as a corrupt image and downloading it again and again. Only a confirmed decode failure drops the data. The low-memory path never quietly falls back to the high-memory one, and exceeding the budget is reported explicitly.
- **Modules split apart**: `opdsforcomic_pse.lua` is divided by responsibility — `opdsforcomic_perf` (timing), `opdsforcomic_worker` (background prefetch subprocess), `opdsforcomic_image` (decoding in its own MuPDF context, with no intermediate full-size RGB copy) and `opdsforcomic_lowmem` (low-memory decoding). The plugin now ships **9 runtime Lua files**, up from 5.
- **Background prefetching**: the subprocess has byte and time ceilings, timeout preemption, file-descriptor and standby-lock reclaim and a circuit breaker; a temporary start failure backs off over 2 / 4 / 8 / 16 / 30 seconds.
- **Chapter cache and progress refresh**: switching chapters refreshes caches and progress by source page, and a redraw no longer cancels a prefetch in flight.

### Measurements and trade-offs

- Tested on a 512 MB Kobo Aura One: chapters whose source images are 9000×6480-class now stream and page back and forth normally, with no placeholder pages and no out-of-memory notices, where the previous release failed to decode the same images.
- The cost is that every turn on such a source image waits for its decode: roughly 1.4 s for a ~22-megapixel image and 2.6 s for a ~59-megapixel one, about 1.5 – 4 s per turn including the fetch. The screen refresh itself is still in the 0.1 s range; the wait is the decode, and grows with the pixel count.
- These oversized images are not kept in the decoded cache (each visit decodes again) — a deliberate trade-off for memory.
- **A whole-KOReader footprint below 200 MB cannot be promised.** In an isolated ARM native test process the peak for a 9033×6480 PNG drops from about 362 MiB to about 89 MiB, and a large JPEG sits near 23 MiB; a real session also carries KOReader itself, fonts and the current screen. 200 MB is a warning threshold, not a hard limit.

### Installation and validation

1. Download **`opdsforcomic.koplugin.zip`** from this release's Assets and extract the `opdsforcomic.koplugin` folder.
2. **Quit KOReader completely**, then overwrite the plugin folder under the actual KOReader installation's `plugins/` directory. Common locations are `.adds/koreader/plugins/` on Kobo and `koreader/plugins/` on Kindle.
3. Restart KOReader. The log should show `[perf-fixes 0.1.6]`.

**This release has 9 Lua files — overwrite the whole folder** (0.1.5 had 5). Do not replace a subset of files in the old directory.

Validation includes independent code review, a LuaJIT load check on all 9 Lua files, and 10,699 local checks (5,938 reverse-navigation checks, 3,211 native low-memory decode pixel assertions, and real ARM image-library measurements). Image processing time and whole-device memory still depend on the device and the source images.

**Known boundaries**: the low-memory path applies to PNG / JPEG on monochrome screens only; colour screens and other image formats keep the old behaviour, and this is not a uniform memory ceiling for every format. Progress is saved by source image, so reopening may return to a different half of that image.
