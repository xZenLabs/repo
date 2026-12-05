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

# v0.8.7 · 2026-12-04

## 月读 v0.8.7

KOReader 插件包：`book.koplugin-v0.8.7.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.6`：

#### 新功能

- :sparkles: (typeset): 新增排版功能：可混搭的 CSS 排版风格，不改书籍文件 (f9cf3da8)
- :sparkles: (ui): 设置列表支持分组标题与分页，用分组代替二级目录 (6d8d2a9b)
- :sparkles: (reader): 衍生版 meta.json 支持 editions 多副本声明，兼容第三方副本（如文笺） (c229fec1)
- :sparkles: (desktop): 长按底栏页签可左移 / 右移调整顺序 (aac61c6b)

#### 修复

- :bug: (ui): 页内页签改用不可被扩展改写的 Tabbar.plain (d3c15541)
- :bug: (nightmode): K4 白天文字不再反相 (dff504ac)

#### 重构

- :recycle: (sidebar): 侧栏页改由 reader.side_pages 挂点登记，侧栏不再认识功能 (866b5b45)

#### 变更

- :globe_with_meridians: (desktop): 补底栏「左移 / 右移」的英文与繁体译文 (6cf2d42b)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.6...v0.8.7

# v0.8.6 · 2026-12-03

## 月读 v0.8.6

KOReader 插件包：`book.koplugin-v0.8.6.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.5`：

#### 新功能

- :sparkles: feat(marks): X-Ray 与段评下划线支持波浪/双线样式及粗细、长度调整 (96404fcb)
- :sparkles: feat(underline): 集成全局正文横线功能 (932f78d2)

#### 修复

- :bug: (fonts): 同族名的用户字体改名区分，Kindle 黑体 / 圆体 / 楷体粗不再被同名字体顶掉 (2598572f)
- :bug: fix(wallpaper): 开着书改阅读背景立即生效 (0e1866c8)

#### 性能

- :zap: (fonts): 字体选择器扫描复用 FontList 缓存，用户字体优先显示中文文件名 (0febf8d8)
- :zap: perf(marketplace): 目录刷新走 gzip、增量写库，商店版本未变时只拉首页 (02042a60)
- :zap: perf(box): 圆角边框、滑轨和进度条改逐行 paintRect，快捷面板与菜单重绘不再逐像素走 Lua (97e405c3)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.5...v0.8.6
