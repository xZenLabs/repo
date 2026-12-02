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

# v0.8.1 · 2026-11-26

## 月读 v0.8.1

KOReader 插件包：`book.koplugin-v0.8.1.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.0`：

#### 修复

- :bug: 修复模块加载器来源判断与数据源切换提示 (84daff3f)
- :bug: 修复模块加载器来源判断与数据源切换提示 (ec3a0e4b)

#### 界面

- :lipstick: (update): 更新日志经 md2html 转 HTML 渲染 (aef5e6c8)

#### 变更

- :fire: (setting): 删除书库页第三方书源插件扫码入口 (378fd8f3)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.0...v0.8.1

# v0.8.0 · 2026-11-26

## 月读 v0.8.0

KOReader 插件包：`book.koplugin-v0.8.0.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.7.2`：

#### 新功能

- :sparkles: (moon_sync): 同步书籍附属数据（X-Ray 与 AI 章节摘要） (1670fc4e)
- :sparkles: (translate): 翻译时选择粒度，并接上书中译文 (a900b5b8)
- :sparkles: (reviews): 关联书评可以按作者搜索 (214b3c6f)
- :sparkles: (reviews): 段评气泡透明度做成全局设置 (eb43fe99)
- :sparkles: (marketplace): 已安装插件可以停用和删除 (b550bd63)
- :sparkles: (moon_sync): 添加 WebDAV 月读同步 (22f1d979)
- :sparkles: (settings): 添加 WebDAV 同步设置入口 (1e2ad9a5)
- :sparkles: (db): 添加 sidecarBooks 查询月读同步书 (1d08eeec)
- :sparkles: (marketplace): 插件市场改为本地目录浏览安装 (13c8582c)
- :sparkles: (webdav): 支持关闭 1% 进度差阈值 (8d9cde6e)
- :sparkles: (convert): 新增通用 Markdown 转安全 HTML 转换器 (5aade455)
- :sparkles: (webdav): 上传阅读进度前检查远端版本 (4bfc9bdb)
- :sparkles: (zlib): 接入动态镜像目录、反爬识别与持久化钉住镜像 (50ec11db)
- :sparkles: (storage): 接入诊断文件清理页并修复列表确认框溢出 (2b38ff60)
- :sparkles: (storage): 新增 Kindle 存储转储文件扫描与删除 (a57188b0)
- :sparkles: (ui): 抽出横向下划线页签组件 (421ad9d5)
- :sparkles: (ui): 添加设置页面自定义导航栏与右侧动作图标 (54ee52a6)
- :sparkles: (reviews): 新增段评回复按钮位置设置 (1947f9a0)

#### 修复

- :bug: (reader): 章节目录适配器补 bookinfo，修在线书快捷面板目录崩溃 (#167) (6d72f888)
- :bug: (local): 换设备后失效书库目录引导重选，不再当同步失败 (b88a6ef4)
- :bug: (features): 每个 feature 只加载一次，加载失败的不再分发 (fc1ed661)
- :bug: (http): 续传重定向先判断再收头，跨主机不带 Authorization (213d6ac1)
- :bug: (bluetooth): 关不掉原生蓝牙时再试一次并提示重启 (b2ad5510)
- :bug: (local): 阅读章号按卷首对齐，长文件名改哈希 (964f693d)
- :bug: (wallpaper): 阅读壁纸时降级 REAGL，减轻翻页闪屏残影 (003baf08)
- :bug: (azw3): .mobi 也走 KF8 重建，修漫画 PDB 打不开 (cd4d059f)
- :bug: (reader): 条漫换章不再丢掉缩放和视图默认 (c5d7e592)
- :bug: (wallpaper): 阅读壁纸不再触发图片页全刷 (2bff90bc)
- :bug: (progress): 删除用 1% 判断同一阅读位置 (94ca3b68)
- :bug: (desktop): 目录名非 book.koplugin 时关书回桌面不再崩 (d4e7c0d2)
- :bug: (zlib): 去掉 iread.ink 错误的 HTTP Basic 门禁 (62150057)
- :bug: (ui): HtmlBox 透明叠画，TextViewer 支持 HTML 正文 (79524ecc)
- :bug: (fonts): 系统字体名含 %1 时预览不再崩页 (ee3f9c31)
- :bug: (legado): 修复书架时间戳与排序缺失导致书架展示乱序的问题 (a0bc2229)
- :bug: (wallpaper): 修复非全屏弹窗壁纸遮盖下层页面的问题 (ca0f2ec8)
- :bug: (lockscreen): 合成锁屏图前等待主体内封面落定，统计页封面不再只画占位 (49a3d2ec)

#### 界面

- :lipstick: (translate): 双语颜色和字号收成一张表单 (e1cc1fb0)

#### 性能

- :zap: (subscribe): DNS 结果缓存，目录复用旧锚点，解析输入截断 (87d2a6ea)
- :zap: (lockscreen): 合成后释放控件，壁纸释放位图，投屏节流 (f71fa14e)
- :zap: (desktop): 首页只构建一次，图书馆翻页复用旧页 (7ece9af1)
- :zap: (source): 本地扫盘与 Kavita 回填合成一次提交，远端回包先校验 (ebaf905c)
- :zap: (ui): 纯白 HTML 直贴，长列表只建当前页 (48c9cf4f)

#### 重构

- :recycle: (reader): 阅读侧功能减负，双语章改走挂点 (c1b490d2)
- :recycle: (utils): 收拢文件与文本工具，事务可嵌套，入口补 guard (65fb7f7d)
- :recycle: (moon_sync): WebDAV 连接改挂月读同步并自动搬迁 (bc567481)
- :recycle: (setting): 账号页按书源自己的分组展开 (d5e9fa7c)
- :recycle: (source): 重构本地源设置与进度接口 (cd02ba1d)
- :recycle: (progress): 开书前把精确位置交给进度 (e8dc0337)
- :recycle: (local): 本地进度只按静读天下的位置同步 (cc7a09f8)
- :recycle: (http): 合并 GitHub 镜像与 Release 探测并接入动态镜像目录 (a5b9539c)
- :recycle: (fonts): 重构字体管理与在线字体分类下载 (c77136a3)
- :recycle: (ui): 重构标题栏以支持右侧多个操作按钮 (f01f50cd)

#### 其他

- :wrench: (remote): 调整 WebDAV 设置与保存逻辑 (181da4b8)

#### 变更

- :fire: (remote): 删除远程管理投屏（屏幕镜像与点击注入） (8c00fe0e)
- :rewind: (reader): 恢复刷新诊断与 Lua 模块占用分析，诊断关闭时不挂钩子 (f5bc1a10)
- :globe_with_meridians: (l10n): 本地书源文案归回书源词典，删孤儿译文 (3e31d48c)
- :fire: (reader): 删除刷新诊断，开书身份只解析一次 (93f1b0f3)
- :children_crossing: (setting): 智能提到设置根目录 (8c9cf761)
- :children_crossing: (tasks): 后台任务一次清掉已结束记录 (c99ba111)
- :children_crossing: (store): 非混合时书城来源跟随当前书源 (4ba6a510)
- :white_check_mark: (remote): 设置接口测试补上月读同步分区 (a23b7ad7)
- :fire: (l10n): 删掉未使用的 AI 多接口文案 (c75ff225)
- :children_crossing: (setting): 书库组加上 Z-Library 和 OPDS 入口 (5bd51c15)
- :children_crossing: (lookup): 查词面板点击给出明确反馈 (#163) (d5233f74)
- :children_crossing: (marketplace): 插件下载可以转到后台 (18e260a3)
- :children_crossing: (desktop): 登录成功留在书源账号页 (514c8be1)
- :truck: (http): WebDAV 客户端从本地源挪到 http (7d57597f)
- fix(webdav): restore small progress changes and keep retry confirmation (d8fd197e)
- :children_crossing: (settings): 搜索不再展开动态长目录 (77fc7059)
- :lock: (install): 解压插件包时拒绝路径穿越 (e2dfea14)
- 🐛 (reviews): 段评标记/面板增加 generation 请求代号，防止旧异步回调覆盖新数据 (1f8c6bbd)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.7.2...v0.8.0
