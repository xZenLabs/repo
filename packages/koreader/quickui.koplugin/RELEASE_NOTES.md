# v1.3.0 · 2026-12-09

## 更新说明

- 动作池：增加月读插件、inkaway 插件相关内置动作
- 动作池：增加页面浏览（网格 / 简单网格）视图，阅读底部上滑显示缩略图（借鉴[page_scrubber.koplugin](https://github.com/lautaroelkin/page_scrubber.koplugin)插件）
- 阅读滑块：重组板块为页签样式（左右滑动可循环切换页签），添加图片微调（可自适应块图及行内图）、添加表格微调（可单独设置表格不缩进），添加 PDF 类文档专属排版设置
- 顶部面板：亮度及色温滑块与阅读滑块统一样式
- 更新：确保版本列表排序新优先于旧，正式优先于预发布
- 兜底保护：增加防止 Nerd Font 图标因找不到字体文件而崩溃，及其他防护
- Quick Actions：add built-in actions for the Moon (月读) and Ink Away plugins
- Quick Actions：add Page Preview (Grid / Simple Grid); swiping up from the bottom of a book now shows page thumbnails（inspired by [page_scrubber.koplugin](https://github.com/lautaroelkin/page_scrubber.koplugin)）
- Reader Sliders：reorganized into tabs (left / right swipe cycles through them); added Image tweaks (auto-fit block and inline images), Table tweaks (optionally remove table indentation), and dedicated layout settings for PDF-class documents
- Top Panel：brightness and warmth sliders now share the same look as the reader sliders
- Update：the version list is now sorted newest first, with stable releases before pre-releases
- Stability：prevent a crash when a Nerd Font icon cannot find its font file, plus other safeguards

# v1.2.7 · 2026-11-15

## 更新说明
- 阅读背景：修复打开书籍时的闪烁问题
- 阅读背景：夜间模式下现在至少混合 60% 黑色
- 阅读背景：将单本书的透明度设为 0 时，现在会重置为全局透明度

## What's Changed
- Reading Background: fix flicker when opening a book
- Reading Background: night mode now blends at least 60% black
- Reading Background: setting per-book transparency to 0 now resets to the global transparency

# v1.2.6 · 2026-11-14

## 更新说明 
- 动作池：更新内置动作池（ink-away、Page Scrubber、月读、番茄、koreader自带搜索菜单）
- 快捷手势：精简 QuickUI 注册的系统动作
- 默认设置：调整顶部面板、底部栏、竖栏的默认按钮及顺序
- 阅读器菜单：不再把「文件管理器」标签挪到最后，保持 KOReader 原生顺序
- 图标选择器：修复 KS 设备上 Nerd Font 图标溢出的问题
- 书籍切换器：历史书籍数量调整为 10
- 翻译：中文翻译条目去重、增加俄语翻译

## What's Changed
- Quick Actions: update built-in action pool (ink-away, Page Scrubber, Book, FanQie、Menusearch)
- Dispatcher: trim QuickUI's registered system actions
- Defaults: adjust default buttons and their order for the top panel, bottom bar and vertical bar
- Reader menu: stop moving the filemanager tab to the last
-  tab to the end, keep KOReader's native order
- Icon Picker: fix Nerd Font glyph overflow on Kindle Scribe
- Book Switcher: change max history books to 10
- i18n: deduplicate zh_CN.po entries, add Russian translation

# v1.2.5 · 2026-10-29

## 更新说明
>  顶部面板：添加书籍切换器以快速切换书籍
> 借鉴[zenos.koplugin](https://github.com/xZenLabs/zen-os)的书籍切换器功能
- 默认启用，可更改为不启用
- 默认一行5本书，可更改，最多8本
- 书籍来源为历史记录最近阅读前20本，不可更改
- 点击当前正在阅读的书籍会弹出书籍详情对话框
- 点击其他书籍则打开该书籍（方便阅读界面直接打开其他书籍而无需先回退到文件管理器或书架界面）


### 配套修改weread.koplugin v1.6.0（主要是针对本地书籍的功能优化）
> 添加“拉取当前章节想法”菜单，可注册快捷手势。（为本地书籍拉取想法）
- 点击自动拉取当前章节想法（几秒内渲染，如果章节本身内容特别多想法特别多可能会久些），之后翻到任意章节均会自动拉取该章节想法（随着你的阅读位置自动拉取）。
- 首次比如未匹配书籍时点击该按钮会先弹出书籍匹配界面，用户选定书籍之后会自动执行拉取当前章节想法。
- 整个过程仅顶部小通知，不影响整体阅读体验，无需提前批量下载某些章节甚至所有章节想法
> 修复“选择章节匹配”时因章节想法过多导致最后落盘时内存不足而崩溃的问题
> 优化阅读时间上报功能及菜单（上报本地书籍阅读时间）
- 原阅读时间上报的目标书籍为全局设置，导致每换一本书阅读都得重新手动绑定（否则就会串书），现更改为一书一设置，默认均不上报，用户点击开启才上报某本书，书籍的绑定也优先直接获取拉取想法时匹配的书籍，没有则弹出书架（含导入书籍）由用户选择绑定，书架也没有仍可以搜索书城以绑定，关闭书籍会自动停止上报
- 修复从休眠中唤醒时阅读时长上报因内存不足而回退UI线程阻塞UI的问题（上报失败则不上报）
> 整本下载伴随失败章节时会无法打包成EPUB，修改后即使有失败章节也可以打包成EPUB，失败章节正文内容提示"获取内容失败“

# v1.2.4 · 2026-10-17

## 更新说明

- 阅读滑块：添加阅读背景设置，可自定义透明度

### 配套修改weread.koplugin v1.6.0（主要是针对本地书籍的功能优化）
> 添加“拉取当前章节想法”菜单，可注册快捷手势。（为本地书籍拉取想法）
- 点击自动拉取当前章节想法（几秒内渲染，如果章节本身内容特别多想法特别多可能会久些），之后翻到任意章节均会自动拉取该章节想法（随着你的阅读位置自动拉取）。
- 首次比如未匹配书籍时点击该按钮会先弹出书籍匹配界面，用户选定书籍之后会自动执行拉取当前章节想法。
- 整个过程仅顶部小通知，不影响整体阅读体验，无需提前批量下载某些章节甚至所有章节想法
> 修复“选择章节匹配”时因章节想法过多导致最后落盘时内存不足而崩溃的问题
> 优化阅读时间上报功能及菜单（上报本地书籍阅读时间）
- 原阅读时间上报的目标书籍为全局设置，导致每换一本书阅读都得重新手动绑定（否则就会串书），现更改为一书一设置，默认均不上报，用户点击开启才上报某本书，书籍的绑定也优先直接获取拉取想法时匹配的书籍，没有则弹出书架（含导入书籍）由用户选择绑定，书架也没有仍可以搜索书城以绑定，关闭书籍会自动停止上报
> 整本下载伴随失败章节时会无法打包成EPUB，修改后即使有失败章节也可以打包成EPUB，失败章节正文内容提示"获取内容失败“
