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

# v1.6.9 · 2026-11-28

### 中文

- 开启 KOReader 边缘返回后，在文件浏览器从屏幕边缘向内滑动即可返回上级目录。
- 修复源状态发生变化后，反复手动更新仍然失败的问题。
- 当前源搜索要求浏览器验证时，可沿用关键词改搜全部源。
- 更新失败、源被跳过和需要处理的问题会持续显示，点击后关闭。
- 切换内容源时完整刷新主页，减少底部按钮栏缺失的情况。
- 提高漫画锐化强度，让细线和文字边缘更清楚。

### English

- Swipe inward from the screen edge to open the parent folder when KOReader edge gestures are enabled.
- Fixed repeated manual update failures after another operation changed the source settings.
- When a source requires browser verification for search, you can retry the same query across all sources.
- Failed updates, skipped sources, and messages that need your attention stay visible until dismissed.
- Switching sources refreshes the entire home screen to keep the bottom controls visible.
- Increased manga sharpening strength for clearer fine lines and text edges.

# v1.6.8 · 2026-11-25

### 中文

- 修复源状态发生冲突后，关闭更新失败提示仍反复弹出、无法退出首页的问题。

### English

- Fixed an update error that repeatedly reopened after dismissal and prevented leaving the home screen when source settings conflicted.
