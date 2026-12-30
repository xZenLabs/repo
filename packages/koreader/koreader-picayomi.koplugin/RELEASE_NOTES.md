# v1.6.16 · 2026-12-30

### 中文

- 修复与其他插件同时使用时，因加载顺序不同导致的启动或功能异常。
- 减少启动时对源包的重复读取，以及更新后加载其他插件时的文件检查。
- 旧版可直接更新，无需卸载。若工具菜单中已找不到 Picayomi，请退出 KOReader，备份后用新版覆盖原插件目录，再启动 KOReader。

### English

- Fixed startup and feature failures caused by plugin load order when using PicaYomi alongside other plugins.
- Reduced repeated source package reads on startup and unnecessary file checks when loading other plugins after an update.
- Update in place without uninstalling. If Picayomi is missing from Tools, exit KOReader, back up the plugin, extract the new version over the existing plugin folder, and restart KOReader.

# v1.6.15 · 2026-12-30

### 中文

- 修复与部分插件一起使用时 PicaYomi 无法启动、工具菜单中看不到入口的问题。
- 如果工具菜单中已找不到 Picayomi，请退出 KOReader，备份旧插件后手动安装新版，再重新启动 KOReader。

### English

- Fixed a startup issue that could hide Picayomi from the Tools menu when used alongside certain other plugins.
- If Picayomi is missing from the Tools menu, exit KOReader, back up the old plugin, install the new version manually, and restart KOReader.

# v1.6.14 · 2026-12-24

### 中文

- 加快漫画列表的封面加载，翻页后优先显示当前屏的封面。
- 打开在线漫画时，可以在获取图片列表期间取消。配合哔咔源 1.1.10，图片较多的章节能更快开始阅读。
- 跨源搜索时可先查看已有结果，再继续搜索剩余来源。
- 哔哩轻小说要求浏览器验证时，可点“原站二维码”用手机打开原站，也可换源搜索。手机上的验证不会同步到阅读器。
- 改善小屏设备上的章节选择，修复部分下载失败后无法直接重试的问题。

### English

- Comic covers load faster, with priority given to the visible list after you turn the page.
- You can cancel while a comic's image list loads. With the Pica source 1.1.10, long chapters can open faster.
- View early results from a multi-source search and continue searching the remaining sources.
- When Bilinovel requests browser verification, tap the QR code button to open the site on your phone or search other sources. Phone verification does not carry over to the reader.
- Improved chapter selection on small screens and fixed cases where failed downloads could not be retried directly.

# v1.6.13 · 2026-12-19

### 中文

- 漫画列表新增“开始阅读”，未读漫画可直接从第一话第一页打开，读过的漫画点“继续阅读”恢复进度。
- 修复短时间内连续阅读多本漫画时，最近阅读的作品偶尔排在后面的问题。
- 阅读时遇到短暂连接中断会自动重连，减少重复弹窗，并优先加载当前页。
- 改善唤醒后网络尚未就绪时的加载体验，封面请求过于频繁时会暂缓加载。
- 减少内存紧张时重复处理大图造成的翻页等待。

### English

- Tap “Start reading” on a comic in a list to open its first page, or “Continue reading” to resume where you left off.
- Fixed recent comics appearing out of order when reading several titles in quick succession.
- Reading now retries brief connection interruptions with fewer pop-ups and prioritizes the current page.
- Improved loading while the network reconnects after wake and paused cover requests when a server limits their rate.
- Reduced delays on page turns by avoiding repeated processing of large images when memory is tight.

# v1.6.12 · 2026-12-13

### 中文

- 翻到下一页时，如果后台已经在准备该页画面，会直接衔接结果，减少重复等待。
- 黑白阅读时，部分大型渐进式 JPEG 漫画页占用更少内存，可在后台提前准备并减少翻页卡顿。
- 关闭画面增强时，大型漫画页也会在后台提前准备下一页。
- 网络短暂异常恢复后，会自动补齐后续预加载页。

### English

- Turning to the next page now reuses an in-progress background render instead of discarding it and starting over.
- Large progressive JPEG comic pages use less memory during grayscale reading, allowing background preparation and fewer stalls on page turns.
- Large comic pages also prepare the next page in the background when spatial display enhancement is turned off.
- After recovering from a brief network error, background preloading now refills the full configured page window.
