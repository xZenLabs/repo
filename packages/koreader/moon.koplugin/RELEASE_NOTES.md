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

# v0.8.2 · 2026-12-02

## 月读 v0.8.2

KOReader 插件包：`book.koplugin-v0.8.2.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.1`：

#### 新功能

- :sparkles: (moon): 支持书籍经 WebDAV 直连下载 (81327905)
- :sparkles: (subscribe): 将文章列表改为分页浏览 (ad1480f4)
- :sparkles: (marketplace): 完善插件市场和设备中继 (0c7e2fd1)
- :sparkles: (lockscreen): 支持卡片透明度与自由定位 (38c85d18)
- :sparkles: (demo): 补上开关、分组和设置弹窗 (a814e197)
- :sparkles: (ui): 支持顶部分类溢出分页 (f8541fa0)
- :sparkles: (wallpaper): 订阅页可以铺界面壁纸 (bdb72baf)
- :sparkles: (reviews): 关联书目显示译者 (4c43bef4)
- :sparkles: (reviews): 快捷面板可以刷新本章段评 (8d74a81b)
- :sparkles: (library): 作者、系列、分类改成合集文件夹 (ac1953d7)
- :sparkles: (translate): 翻译可以双语或全文，清除后回到原文 (a0cbfe23)
- :sparkles: (reviews): 长按段评存成自己的笔记 (98d2fbd3)
- :sparkles: (moon_sync): 插件配置按项同步，屏幕项默认留本机 (ae3d9121)
- :sparkles: (reflow): 重排多认章标题，并丢掉制作广告 (cb588130)
- :sparkles: (moon_sync): 登录凭证可同步，默认关并提醒踢下线 (4054e84f)
- :sparkles: (fonts): 远程管理新增字体页，可上传、查看和删除字体 (cb41da9b)
- :sparkles: (ime): K3 实体键接入候选栏，弹窗与键盘共用五向焦点 (f178d210)
- :sparkles: (focus): 方向键到头环绕，换页焦点落到最近项 (11cc695e)
- :sparkles: (ime): 无月读词库时用 KO 码表画同一候选条 (7e8696d2)
- :sparkles: (ui): 纯按键设备用方向键在可点控件间移动焦点 (4dc0a4d7)
- :sparkles: (moon_sync): 订阅清单跟着月读同步走 (f0fde860)
- :sparkles: (ime): 长按地球键选择键盘布局 (10e3be0a)
- :sparkles: (ime): 换布局前丢掉未上屏的输入码 (4dfa1c37)
- :sparkles: (reviews): 段评列表可以小窗显示 (a65f39be)
- :sparkles: (marketplace): 用过的旧书源提示从市场安装 (bc6b773f)

#### 修复

- :bug: (install): 轻量代码包更新时保留旧目录的 assets，商城更新不再丢素材 (2aa64add)
- :bug: (panel): 色温读不到时按 0 处理，避免 nil 报错 (2e5472b8)
- :bug: (ui): 网点遮罩重绘改用 ui 波形，避免 full 阻塞主线程丢点击 (2ac0bb6e)
- :bug: (marketplace): 空的已安装清单不再把市场页报成断网 (53a113ec)
- :bug: (panel): 旧式菜单打开快捷面板不再崩 (b2ce5c7a)
- :bug: (input): 屋檐包住后焦点仍能抬起 (3df6e1a3)
- :bug: (library): 分组默认仍是名称列表 (23a14e02)
- :bug: (local): 扫盘不再把书名和作者拆反 (670f576a)
- :bug: (wallpaper): 彩屏白天壁纸保留颜色 (ffd3d844)
- :bug: (nightmode): 图片反色前先清标志，避免 BB8 崩 (13220cb6)
- :bug: (wallpaper): 阅读页切昼夜时重铺底部壁纸 (34147945)
- :bug: (moon): 统计同步空地址不再崩溃，设备分开记账 (ab5ff083)
- :bug: (mem): 内存够时不再因 RSS 反复重启 (31f37a80)
- :bug: (wallpaper): 修复壁纸透明度解析失败问题 (65be31df)
- :bug: (l10n): Kindle 书库不再与核心译文重复 (23586fd4)
- :bug: (remote): 同名冲突选择盖住复制进度窗 (73c35703)
- :bug: (local): 没上传的本地书也同步进度和笔记 (1d28519b)
- :bug: (local): 关上传后本地书不再被书目藏起 (61dd9e39)
- :bug: fix(bars): 修复顶底栏与正文重叠、双栏底栏错层 (59d7bde8)
- :bug: (lockscreen): 修复统计页封面未写入 PNG (2c049040)
- :bug: (lockscreen): 修复统计页封面未写入 PNG (56734da0)
- :bug: (lockscreen): 修复统计页封面未写入 PNG (0e1c936f)
- :bug: (http): 补回 http.mirror，错误页只认堆栈帧 (84303660)
- :bug: (fonts): 内存不够时拒绝下载大字体 (14548df5)
- :bug: 字体扫描只对系统目录去重粗斜变体，用户放进去的圆体不再消失 (7fd4683d)
- :bug: (marketplace): 插件 meta 为函数时取版本不再崩 (#169) (e7342e2d)
- :bug: (translate): 清除译文后才按所选方式重译 (#168) (55ad49da)

#### 界面

- :lipstick: (panel): 快捷面板不再另铺底色 (460cc781)
- :lipstick: (lockscreen): 当前阅读可以不铺白卡 (703c38c5)
- :lipstick: (setting): 书库按书源、同步、书城分节 (fe7ab1f0)
- :lipstick: (source): 账号页给第三方书源各自的图标 (818d3c39)

#### 性能

- :zap: (ui): 角标与滑块圆点改用圆角矩形填充，避免逐点绘制 (51339925)
- :zap: (ui): 网点遮罩按行模板 memcpy 生成，避免逐点 setPixel 卡住 (c4684b03)
- :zap: (ui): 主题 Box 圆角还原改原生块拷贝并新增 fillRounded (0e3ba4c4)
- :zap: (qr): 夜间二维码对齐反色标志再贴 (86843bda)
- :zap: (mask): 网点蒙版缓存后整块混合 (9031cb41)
- :zap: (nightmode): 夜间翻页整页贴屏走 C (dacd2a1e)
- :zap: (wallpaper): 夜间壁纸走 C 贴图，不透明底再压暗 (6b91182b)
- :zap: (reader): 切章前预排邻章，翻页时走缓存 (b01b093d)
- :zap: (desktop): 退书先关文档再开桌面，拆成两拍 (b8904fc8)
- :zap: (catalog): 洞察分三拍查库，按 activityStamp 缓存 (2610158d)
- :zap: (cre): 按物理内存压低缓存上限 (064600c7)
- :zap: (lockscreen): 统计背景 cache_key 改用 activityStamp (5ce4f055)
- :zap: (stats): progressBooks 改一次 JOIN，去掉按书相关子查询 (5836bc9a)
- :zap: (home): 统计组件共用日表 memo，去掉重复扫库 (cd56d16d)
- :zap: (stats): 首页今年读完改用计数查询 (655b977a)
- :zap: (fonts): 在线字体列表过期用 stale-while-revalidate 秒开 (5eec83e2)

#### 其他

- :wrench: (http): 将默认网络超时调整为 60 秒 (3de88b82)

#### 变更

- :green_heart: (test): 补齐缺失译文，超时断言对齐默认网络超时 (1e53ea0b)
- :hammer: (emu): 添加本地模拟器执行辅助脚本 (62bf5494)
- :white_check_mark: (ui): 覆盖分类分页交互 (b955076d)
- :white_check_mark: (lockscreen): 补充卡片样式与布局测试 (ec6af9b6)
- :children_crossing: (open): 在线开书和月读缓存可以转到后台 (0cd2ce81)
- :fire: (ime): 去掉阅读里单独的简繁转换 (dacf9bf5)
- :green_heart: (test): 词典补上缺译，画布跟上网点贴图 (2b763d57)
- :speech_balloon: (l10n): 内存写明「运行内存」，存储写明「存储空间」 (025c22b2)
- :rotating_light: (ime): 测试里词库方法改用冒号调用，消除诊断警告 (45fdb915)
- :globe_with_meridians: (ime): 补无月读词库候选相关译文 (540368bb)
- :green_heart: (ci): 补 "%1 B" 译文并修 back_key 双拍断言 (0a4a5d03)
- :children_crossing: (cleanup): 只列出有数据的源并估算占用 (48e65f9c)
- :children_crossing: (marketplace): 书源安装改后台，版本跟最新 release (06d9387b)
- :children_crossing: (reader): 阅读页按 Home 键回月读桌面 (c3279bcf)
- :children_crossing: (desktop): 桌面支持纯按键操作 (beb5c435)
- :hammer: (tools): 重启脚本兼容没有 setsid / nohup 的 Kindle 3 (bead7ba7)
- :coffin: (home): 去掉时钟测试里没人读的计数 (a6bf28f7)
- :children_crossing: (home): 默认首页只留时间天气和当前阅读 (abc63533)
- :children_crossing: (home): 添加组件按分类列出 (2eb1f9a9)
- :children_crossing: (setting): 智能显示条目数，停用助手后收起 (42c8155f)
- :fire: (http): 去掉插件包下载的体积上限 (64663e95)
- :speech_balloon: (ime): 设置页说明长按地球键可选布局 (2d74a52f)
- :fire: (source): 六个内置书源改为独立插件 (39d013b8)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.1...v0.8.2
