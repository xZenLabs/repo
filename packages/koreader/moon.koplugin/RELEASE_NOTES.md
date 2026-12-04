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

# v0.8.5 · 2026-12-03

## 月读 v0.8.5

KOReader 插件包：`book.koplugin-v0.8.5.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.4`：

#### 新功能

- :sparkles: (marketplace): 插件列表显示「精选」徽章 (77ad9b3a)
- :sparkles: (night): 主题色色板配夜间色，不再支持自定义主题色 (e1010fd2)
- :sparkles: (night): 夜间模式不再整屏反色，桌面自绘夜间色，离开桌面交回 KOReader 反色 (bbc8e4d4)

#### 修复

- :bug: (charset): UTF-16 文本不再因缺 iconv 模块报无法识别编码 (10d7ee25)
- :bug: (panel): 旧式 Menu 渲染入口把数字标题统一转成字符串，修复顶栏调起原生菜单崩溃 (#186) (31a8ad0a)
- :bug: (progress): 章号加章内字符的进度不再每次开书都提示跳到 0.0% (3c817aed)
- :bug: (night): 阅读页壁纸夜间不再先反色，并压得更暗以衬出浅色正文 (3bf1b8f2)
- :bug: (local): Legado 进度文件名删掉控制字符，作者缺失时回退 OPF dc:creator (8472b0bd)
- :bug: (night): 夜间壁纸也按界面壁纸里的透明度调，曲线放缓不至于全黑 (9bafa01a)
- Revert ":bug: (night): 夜间壁纸透明度重新生效" (d5508d1c)
- :bug: (night): 夜间「已读」斜条文字改用页底色，不再白字配浅灰条 (f0fb8d66)
- :bug: (night): 夜间壁纸透明度重新生效 (01912c69)

#### 界面

- :lipstick: (panel): 夜间原生菜单页签整块反色，月读自家页签保持黑底白字 (ad98a8ac)

#### 性能

- :zap: perf(opds): 解析 feed 时首个元素取到即停，实体解码先查命名表 (b55485ba)
- :zap: (perf): 推脏行按源错峰，切章提示关闭时不强制重绘 (d21b7236)

#### 变更

- :white_check_mark: test: 修复过时的测试桩，CI 离线测试恢复全绿 (2d5c5ea9)
- fix(opds): 按需续载书城目录和搜索结果 (#188) (6d5c68cc)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.4...v0.8.5

# v0.8.4 · 2026-12-02

## 月读 v0.8.4

KOReader 插件包：`book.koplugin-v0.8.4.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.3`：

#### 修复

- :bug: (panel): 第三方菜单项 text 是数字时转成字符串，下拉菜单不再崩 (f740852e)
- :bug: (azw3): 修复首个非正文记录为 0xFFFFFFFF 的漫画 mobi 打不开 (e533b8ce)
- :bug: (mem): crengine 缓存上限同时受可用内存限制，低内存设备改边距不再被杀 (#185) (afb08342)
- :bug: (webdav): Legado 进度文件名不再二次编码，书名取 epub 原文 (#157) (820c6a0a)
- :bug: (reader): 按章书源切章不再无限等待预排版子进程，最多等 2 秒 (#184) (a43cabf2)
- :bug: (workers): 可用内存不再扣 Mapped，与顶栏同口径；内存不足不再弹英文 toast (15d0260f)
- :bug: (workers): 子进程自行 _exit 并兜住异常，避免漏网子进程变成第二个月读实例 (3dfbc06b)
- :bug: (desktop): 退书关文档、建 FM、开桌面合回同一拍，不再闪出原生文件管理器 (109197db)
- :bug: (wallpaper): 弹窗壁纸按弹窗自身尺寸取图，边框图不再错位 (5f0828b0)

#### 变更

- :fire: (reader): 删除切章预排版缓存，没有正向收益 (#184) (76d51e2f)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.3...v0.8.4

# v0.8.3 · 2026-12-02

## 月读 v0.8.3

KOReader 插件包：`book.koplugin-v0.8.3.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.2`：

#### 修复

- :bug: (remote): 远程管理页翻译加载慢时 1.5 秒后自动恢复显示，避免白屏 (36617c0e)
- :bug: (lockscreen): 合成子进程保留封面位图，修复封面下半截全黑 (5d03f03f)
- :bug: (http): GitHub 镜像返回 403 时立即拉黑，不再等同场有源成功 (da3ac420)

#### 性能

- :zap: (ui): 弹窗关闭时释放遮罩缓冲，退书后主动回收内存，补翻页耗时日志 (48bf967a)
- :zap: (lockscreen): 锁屏组件按需加载，并修复 _ 遮蔽 gettext 导致的崩溃 (397e54df)
- :zap: (workers): fork 余量降到 15MB，老内核估算可用内存，内存不足时用人话提示 (639bb0db)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.2...v0.8.3
