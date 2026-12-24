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

# v1.6.11 · 2026-11-29

### 中文

- 打开在线漫画时，自动判断版式可以同时加载第一页或续读页。图片就绪后，缓存容量检查分批在后台执行。
- 更新禁漫天堂源至 1.1.6 后，较早章节的漫画页会按原顺序显示。
- 源保存了账号时，首页会显示「账号」。打开账号页可自动恢复登录，同时打开多个页面会共用一次恢复。
- 修复提交图片验证码后，等待搜索结果时 KOReader 可能闪退的问题。
- 主程序回退时会保留兼容源版本。再次升级主程序后，可以更新源，也可以在源详情中重试以前加载失败的版本。

### English

- When opening an online comic, the reader can load your first or resumed page while it determines the layout. Cache size checks now run in the background in small batches.
- Updating the JM source to 1.1.6 restores the original row order on pages from older chapters.
- The home screen shows Account when a saved login is available. Opening it restores the session, and concurrent pages share one sign-in.
- Fixed a crash while waiting for search results after submitting an image verification code.
- Rolling back the plugin keeps a compatible source available. After upgrading the plugin again, you can update the source or retry a previously failed version from its settings.

# v1.6.10 · 2026-11-29

### 中文

- 哔哩轻小说源 1.0.7 支持游客在阅读器上输入图片验证码。点击「换一张」会在原处更新图片，保留键盘和已输入的文字；换图失败可直接重试，全部源搜索会保留其他源的结果。
- 在详情页收藏或取消收藏时保留当前章节屏。刷新详情和离开页面时更及时地释放图像和封面请求，前台请求超时也能及时显示失败提示。

### English

- Bilinovel source 1.0.7 supports guest image verification in the reader. Refreshing the image keeps the keyboard and entered text in place. Failed refreshes can be retried, and searches across sources retain results from other sources.
- Adding or removing a favorite keeps your place in the chapter list. Refreshing or leaving the detail page releases images and cover requests sooner, and foreground requests can show a timeout promptly.
