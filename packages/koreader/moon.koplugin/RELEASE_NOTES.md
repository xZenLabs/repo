# v0.8.12 · 2026-12-23

本次为 `v0.8.11` 的紧急兼容性修复版本，恢复了因主仓代码清理误删的外部书源插件公共接口，并补充了对应的回归测试。

### 问题修复
- **微信读书等书源兼容**：恢复 `StatsDB.bookTotals`、`BookDB.hideMissing` 与 `Mem.chapterUnpackWhat`，修复微信读书同步阅读统计、书架分批导入及章节解包时报错的问题。
- **书源详情页落库兼容**：恢复 `Store.rememberDetail`，修复 31 个外部书源插件在拉取书籍详情落库时报错的问题。
- **番茄漫画等书源解密兼容**：恢复 `Gcm.ctr` 与 `crypto.des` 模块，修复番茄漫画页图解密及依赖 DES 的旧版书源兼容问题。
- **旧版外部书源模块兼容**：恢复 `source.ua_setting` 与 `source.with_chapter_uid` 模块，兼容仍引用主仓旧模块的已安装书源插件。

**完整变更对比**：https://github.com/AnkioTomas/moon/compare/v0.8.11...v0.8.12

# v0.8.11 · 2026-12-23

## 月读 v0.8.11

KOReader 插件包：`book.koplugin-v0.8.11.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.10`：

#### 新功能

- **年度阅读回顾（Rewind）**：新增全屏故事流年度总结、年度热力图、记忆瞬间、AI 年度关键词与海报截图分享，支持设置项开关，并针对黑白水墨屏做了纯白无底色高对比适配。
- **书架与缓存管理**：支持书籍置顶排在最前；账号设置页新增「清理本源全部缓存」（#210）；软删除筛选列表支持恢复已删的书源书籍（#206）。
- **阅读与同步**：打开 TXT 时提示转为 EPUB；月读同步支持按需关闭书籍配置同步，空快照不再覆盖本地排版；段评支持点赞。
- **插件与存储**：插件市场已安装列表显示本地版本号（#208），第三方扩展支持声明月读最低版本要求；新增 `cvm` 崩溃转储文件自动清理。

#### 体验与性能优化

- 大文件上传下载改走后台子进程，避免阻塞界面。
- X-Ray 划词取字改为时间片分批并在翻页重绘后预取，减少翻页卡顿；换书后立即终止旧书任务。
- 页内标记长句优先占位，避免实体拆碎段评；关闭本地上传不再误删本地书，删书前增加确认提示。
- 桌面编辑模式放行斜滑截屏手势；清理缓存后立即刷新内存封面缓存，封面写入改原子替换避免损坏旧图。

#### 问题修复

- 修复 KOReader 2026.07 同步注解排序崩溃（#199）。
- 修复 Komga 等非默认端口 OPDS 因 `Host` 头缺端口无法进入书库（#200）。
- 修复远程管理进入已删除目录列表失败后无法返回上一级（#234）。
- 修复 1px 封面或极窄排版触发 `makeLine` 宽度崩溃、划词搜索后选区手柄残留及选区已清时 X-Ray 查询崩溃。
- 修复壁纸大图解码内存溢出、扫描版 PDF 取上下文卡顿、字体下载文件名兼容、插件自更新后市场仍提示更新、恢复备份跨挂载点失败等问题。

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.10...v0.8.11

# v0.8.10 · 2026-12-05

## 月读 v0.8.10

KOReader 插件包：`book.koplugin-v0.8.10.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.9`：

#### 新功能

- :sparkles: (bionic): 章节源支持仿生阅读，按书开关、每章现生成仿生章 (11a0e673)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.9...v0.8.10

# v0.8.9 · 2026-12-05

## 月读 v0.8.9

KOReader 插件包：`book.koplugin-v0.8.9.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.8`：

#### 新功能

- :sparkles: (ime): 输入法设置新增安卓输入法与虚拟键盘开关 (aa1b546e)
- :sparkles: (source): 网页书源可切换 User-Agent，新增逐本请求限速执行器 (87af736a)
- :sparkles: feat(reader): 全书进度按章节字数加权，设置可选按字数或按章数 (7b2155a7)
- :sparkles: feat(home): 首页新增阅读月历与当日阅读组件 (49c23e96)
- :sparkles: feat(setting): 设置新增首页页，可管理并排组合、隐藏首页 (70872aa8)
- :sparkles: feat(home): 首页原生支持组件并排组合 (e9f3de5b)
- :sparkles: (vertical): 新增竖排阅读，开启时自动切换伪直排字体 (db272730)
- :sparkles: (font): 本地字体选择器改用云端分类，新增伪直排栏与购物车入口 (a9ac3e69)
- :sparkles: (bionic): 快捷面板新增仿生阅读，生成词首加粗的独立版本 (5c52a112)
- :sparkles: (typeset): 排版页支持保存、套用、删除我的预设 (950d76f5)
- :sparkles: (weather): 天气设置改表单，支持选择数据源 (86658f1f)
- :sparkles: (panel): 添加动作窗口按分组分页，插件入口直接展开在「其他」，可删光动作 (5f4fd060)

#### 修复

- :bug: (wallpaper): 阅读页壁纸夜间按屏幕与图片反色设置补偿 (4fc398af)
- :bug: (night): Android 整屏送显时已反色，图标、点阵与颜色块不再预反 (103d7f03)
- :bug: (reader): 开书时先交还整屏反色，夜间首帧不再闪白 (3246583a)
- :bug: (reviews): 没记来源的旧段评关联归 legacy 来源，不再依赖登记顺序 (2a34dc68)

#### 界面

- :lipstick: (home): 书架与统计组件设置改成表单 (671ce48d)

#### 性能

- :zap: (vertical): 竖排旋转页缓冲就地反色走 C，避免整页逐像素回退 (32d840da)

#### 重构

- :recycle: (reviews): 段评类型注解改用中性名，去掉 Wechat 前缀 (1892790a)

#### 变更

- :children_crossing: (tasks): 字体下载不再被同步、缓存等异类任务排队 (ce4ed860)
- :children_crossing: (typeset): 保存/删除预设并入预设下拉，去掉我的预设分组 (ecbaa4fb)
- :speech_balloon: (reflow): 「优化排版」改名「转为 EPUB」，说明讲清有损转换 (05b24c41)
- :children_crossing: (panel): 设置页插件入口直接展开，去掉「添加插件入口」行 (b02169db)
- :speech_balloon: (panel): 快捷动作补分组与一行说明，翻译同步 (f9ca74b5)
- :speech_balloon: (reviews): 功能说明不再写死微信读书 (0f1db447)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.8...v0.8.9

# v0.8.8 · 2026-12-04

## 月读 v0.8.8

KOReader 插件包：`book.koplugin-v0.8.8.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.7`：

#### 新功能

- :sparkles: (ui): 彩色显示下支持下划线线色与译文主题色 (79054a41)

#### 重构

- :recycle: (lint): 未用变量不再写裸 _，避免遮蔽 gettext (4aeaa79d)

#### 变更

- :children_crossing: (typeset): 内置预设默认首行缩进两格 (16be624c)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.7...v0.8.8
