# 公开可商用纯开源免费字体库 (Open-Source Commercial Fonts)

本项目用于收集与归档**网上公开、可合法用于商业用途的纯开源免费字体**。库内所有字体均从官方开源仓库拉取，并对其 `LICENSE` / `OFL.txt` 授权原文进行核验，**100% 采用标准开源或自由软件许可协议（涵盖 `SIL OFL 1.1`、`Apache 2.0`、`MIT`、`ISC`、`The Unlicense` 公共领域、`M+ 自由软件许可` 与 `IPA Font License v1.0`）**，坚决不混入协议模糊或闭源的“免费商用”字库，适用于商业广告、饮料罐等实体商品包装、平面印刷、新媒体物料及软件/网页嵌入等商业场景。

---

## 核心特点

- **纯开源可商用**：共收录 **293 个纯开源字体家族（475 个核心字重与风格文件）**，主动排除企业闭源免费字库（如阿里巴巴普惠体、OPPO Sans、HarmonyOS Sans、MiSans、优设标题黑等）。
- **8 大正交形态分类 × 14 项风格标签全覆盖**：涵盖极简无衬线与**无障碍高易读体**（`Atkinson Hyperlegible Next/Mono`、`Lexend`、`Andika`、`Inclusive Sans`、`Readex Pro`、`Intel One Mono`）、经典正文与**高对比时尚标题宋**、高冲击展示黑体、**硬核机甲/赛博装甲体**、**COLRv0/v1 彩色矢量艺术字**（`Nabla`、`Bungee Spice`、`Bungee Tint`、`Honk`、`Foldit`、`Kalnia Glaze`、`Sixtyfour Convergence`、`Cairo Play`、`Reem Kufi Fun`）、做旧印章/喷漆涂鸦/故障/复古美术汉字、传统毛笔书法（含行楷/草书/战国古篆/小篆预览/硬笔楷书/雕版仿宋）、日常手写/花体与糖果卡通圆体、**编程连字/纹理修复/剧本打字机等宽**、多尺寸中文点阵像素与 LED 圆点矩阵/喷码点阵/液晶数码管、十万字生僻字兜底字库，以及矢量图标、终端/气象符号、可读条形码、彩色 Emoji、乐谱、国际数学公式与古文明象形符号字体。
- **授权原件留档与单一数据源校验**：`fonts/` 下每个字体目录均随附从官方源码仓库同步保存的 `LICENSE` 或 `OFL.txt` 原件；通过 [`fonts-catalog.json`](fonts-catalog.json) 与 [`build_showcase.py`](build_showcase.py) 实现目录结构、协议原件与画册的一体化校验构建。
- **离线预览试字**：根目录提供单文件轻量子集画册 [`font-showcase.html`](font-showcase.html)（覆盖全库 **293 个家族共 307 款精选展字重**，支持**8 大风格目录 × 5 大语种体系 × 14 项子风格细分**三维交叉筛选、无障碍防混淆对比与 COLRv1 彩色矢量预览、字号调节、瀑布列表/多栏网格切换、勾选同屏精比、关键词搜索及文件夹路径一键复制）。
- **合规实操指引**：根目录附带 [`COMPLIANCE_GUIDE.md`](COMPLIANCE_GUIDE.md)，涵盖商业广告与实体包装印刷的法务红线、多协议差异说明（含 `IPA v1.0`）、保留字体名（RFN）限制、COLRv1 彩色转印注意事项及印前检查清单。

---

## 目录结构

```text
Fonts/
├── README.md                    # 项目说明文档（共 293 家族索引）
├── COMPLIANCE_GUIDE.md          # 商业广告与实体包装开源商用字体合规手册
├── fonts-catalog.json           # 单一数据源元数据中心（8 大类 × 5 语种 × 14 标签）
├── build_showcase.py            # 合规校验、文档同步、探测与画册构建工具
├── templates/
│   └── showcase.template.html   # 纯净前端画册源码模板（与产物解耦）
├── font-showcase.html           # 纯开源商用字体对比画册（本地浏览器直接打开）
├── .gitignore                   # Git 忽略配置（忽略 cache/ 临时缓存目录）
└── fonts/                       # 已归档字体文件与官方协议原件
    ├── 01-sans-modern/           # 01 现代无衬线与 UI 正文（35 家族）
    ├── 02-serif-editorial/       # 02 经典衬线与时尚宋体（41 家族）
    ├── 03-display-decorative/    # 03 展示标题、科幻、复古与彩字（90 家族）
    ├── 04-calligraphy-antique/   # 04 毛笔书法、篆刻与古籍雕版（25 家族）
    ├── 05-handwriting-cartoon/   # 05 日常手写、花体与卡通圆体（44 家族）
    ├── 06-monospace-code/        # 06 编程等宽与复古打字机（17 家族）
    ├── 07-pixel-retro/           # 07 像素点阵与电子数码管（17 家族）
    └── 08-icons-symbols/         # 08 开源矢量图标与专业符号（24 家族）
```

---

## 收录字体一览（共 293 个字体家族）

<!-- AUTO-GENERATED:README-TABLES:START -->
### 01 现代无衬线与 UI 正文（`fonts/01-sans-modern/`，共 35 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Andika**（SIL 启蒙易读无衬线） | `Andika/` | `SIL OFL 1.1` | SIL 国际官方高辨识度单层 a/g 无衬线（四字重），适合儿童启蒙、多语种手册与清晰正文 |
| **Archivo Narrow**（西文极窄正文） | `ArchivoNarrow/` | `SIL OFL 1.1` | 高密度极窄无衬线（含正斜体），适合窄栏配料表与营养标签英文 |
| **Atkinson Hyperlegible Next**（西文无障碍易读） | `AtkinsonHyperlegibleNext/` | `SIL OFL 1.1` | 盲文研究所新版无障碍可变无衬线，专为防 `1/l/I`、`0/O` 混淆与说明书小字易读设计 |
| **寒蝉高黑体** (ChillGSans) | `ChillGSans/` | `SIL OFL 1.1` | 融合未来荧黑与 Cabin 手写感的瘦高现代黑体，适合窄栏标签与极简副标题 |
| **寒蝉云墨黑** (ChillYunmoGothic) | `ChillYunmoGothic/` | `SIL OFL 1.1` | 基于思源黑体微圆角温润优化的现代中文黑体（`105/105` 全覆盖），适合温和饮品、茶饮包装与正文 |
| **昭源黑体** (Chiron Hei HK) | `ChironHeiHK/` | `SIL OFL 1.1` | 传承印刷骨架的无极可变高品质中文黑体（含斜体），现代极简包装与导视正文 |
| **朱古力黑体** (Chocolate Classical Sans) | `ChocolateClassicalSans/` | `SIL OFL 1.1` | 传承传统印刷骨架的人文黑体，正文与导视排版温润清晰 |
| **DM Sans**（西文低对比几何） | `DMSans/` | `SIL OFL 1.1` | 小字号极清晰的低对比度几何无衬线双轴可变体（含斜体），极简副标佳选 |
| **Figtree**（西文温润几何 UI） | `Figtree/` | `SIL OFL 1.1` | 轻松友善且保持简洁几何骨架的现代可变无衬线（含斜体），适合轻食茶饮、APP 界面与年轻消费品 |
| **Geist**（西文 Vercel 极简体） | `Geist/` | `SIL OFL 1.1` | 受瑞士排版启发的当代极简无衬线可变体（含斜体），干净克制适合数字产品 |
| **源样黑体** (GenYoGothic2 TW) | `GenYoGothic/` | `SIL OFL 1.1` | 带传统印刷喇叭口微调的黑体，兼顾清晰度与温和复古味 |
| **Hanken Grotesk**（西文新怪诞） | `HankenGrotesk/` | `SIL OFL 1.1` | 干净俐落的经典新怪诞几何无衬线可变体（含斜体），适合精品咖啡、极简美妆与现代消费品英文 |
| **IBM Plex Sans**（西文工业无衬线） | `IBMPlexSans/` | `SIL OFL 1.1` | IBM 开源企业级人文工业双轴可变无衬线（含斜体），适合专业说明书与手册 |
| **Inclusive Sans**（西文无障碍易读） | `InclusiveSans/` | `SIL OFL 1.1` | 专为无障碍阅读与低视力友好设计的当代人文无衬线可变体（含斜体），适合药品、饮品说明与界面 |
| **Instrument Sans**（西文极简设计系统） | `InstrumentSans/` | `SIL OFL 1.1` | 精准克制的当代新怪诞可变无衬线（字宽/字重双轴 + 斜体），极适合极简品牌官网与潮流包装英文 |
| **Inter**（西文） | `Inter/` | `SIL OFL 1.1` | 极简 UI 与数字识别度标杆级无衬线体，适合小字号英文与参数 |
| **Lexend**（西文阅读流畅体） | `Lexend/` | `SIL OFL 1.1` | 专为降低阅读视觉拥挤与辅助阅读障碍设计的可变无衬线，适合长篇英文说明与教育物料 |
| **霞鹜 975 黑体** (LXGW 975 Hei) | `Lxgw975Hei/` | `SIL OFL 1.1` | 源自思源黑体精调字面的现代简体黑体（含 `400W`/`700W` 双字重，`105/105` 全覆盖），适合包装正文与说明 |
| **霞鹜新晰黑** (LXGW Neo XiHei) | `LxgwNeoXiHei/` | `IPA Font License v1.0` | 清爽柔和的人文无衬线黑体，适合极简纯茶与苏打水正文及副标 |
| **Manrope**（西文半几何无衬线） | `Manrope/` | `SIL OFL 1.1` | 兼具半几何现代感与柔和弧度的可变无衬线，数字易读性极强，适合数据面板 |
| **猫啃什锦黑** (MaokenAssortedSans) | `MaokenAssortedSans/` | `SIL OFL 1.1` | 兼具干练现代感与饱满张力的开源综合黑体（`105/105` 全覆盖），适合海报标题、包装卖点与 UI 排版 |
| **Montserrat**（西文） | `Montserrat/` | `SIL OFL 1.1` | 全球极简商业包装常用几何无衬线西文，搭配中文黑体极协调 |
| **Open Sans**（西文人文无衬线） | `OpenSans/` | `SIL OFL 1.1` | 全球通用人文无衬线（宽窄/字重双轴可变+斜体），欧美包装正文首选 |
| **Outfit**（西文极简品牌体） | `Outfit/` | `SIL OFL 1.1` | 结构干练均衡的现代品牌几何可变字体，数字与大写比例极佳，适合标识包装 |
| **遍黑体 P1+P2** (Plangothic) | `Plangothic/` | `SIL OFL 1.1` | 覆盖 CJK 基本区生僻字与扩展 A 至 I 区超十万字，专治人名/古茶名缺字 |
| **Plus Jakarta Sans**（西文几何 UI） | `PlusJakartaSans/` | `SIL OFL 1.1` | 兼具几何干练与人文亲和力的设计系统可变无衬线（含斜体），高端品牌标配 |
| **Poppins**（西文纯几何无衬线） | `Poppins/` | `SIL OFL 1.1` | 全球高频纯圆形几何无衬线（含 `Light` 至 `Black` 六字重），亲和现代 |
| **Pretendard**（韩系现代 UI 黑体） | `Pretendard/` | `SIL OFL 1.1` | 韩文与拉丁协调度极高的国民级开源黑体，韩系极简饮品与美妆标配 |
| **Readex Pro**（西文阅读流畅体） | `ReadexPro/` | `SIL OFL 1.1` | 继承 Lexend 视觉舒适度研究的双轴可变阅读无衬线，专为降低阅读拥挤感打造，适合英文长文说明 |
| **更纱黑体 UI SC** (Sarasa UI SC) | `SarasaGothicSC/` | `SIL OFL 1.1` | 中英数字混排工整，适合成分参数表与科技风包装排版 |
| **Schibsted Grotesk**（北欧编辑无衬线） | `SchibstedGrotesk/` | `SIL OFL 1.1` | 北欧传媒集团开源的锐利数字编辑无衬线可变体（含斜体），适合杂志封面、品牌故事与参数排版 |
| **Sora**（西文科技 UI 无衬线） | `Sora/` | `SIL OFL 1.1` | 字面开阔且带微几何方圆特征的现代可变无衬线，科技硬件与功能饮品首选 |
| **思源黑体 CN** (Source Han Sans CN) | `SourceHanSansCN/` | `SIL OFL 1.1` | 覆盖 `ExtraLight`、`Light`、`Regular` 至 `Heavy` 全字重，极简留白与配料表基石 |
| **Space Grotesk**（西文） | `SpaceGrotesk/` | `SIL OFL 1.1` | 带独特切角的几何科技无衬线西文，适合新消费与现代极简品牌 |
| **狮尾圆体 SC** (Swei Gothic SC) | `SweiGothicSC/` | `SIL OFL 1.1` | 基于思源黑体移除冗笔并微圆角化改造的现代简体黑体，界面与文案清爽利落 |

### 02 经典衬线与时尚宋体（`fonts/02-serif-editorial/`，共 41 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Abril Fatface**（西文） | `AbrilFatface/` | `SIL OFL 1.1` | 超粗球形衬线广告体，强视觉存在感，适合欧美复古风饮品海报 |
| **Arvo**（西文粗衬线） | `Arvo/` | `SIL OFL 1.1` | 经典几何粗衬线四字重家族（含斜体），醒目稳重适合饮品副标 |
| **Bodoni Moda**（西文高奢时尚衬线） | `BodoniModa/` | `SIL OFL 1.1` | 极高对比度现代时尚杂志衬线双轴可变体（含斜体），美妆、起泡酒与时装大片 |
| **仙人掌经典宋体** (Cactus Classical Serif) | `CactusClassicalSerif/` | `SIL OFL 1.1` | 融合古典雕版韵味与现代平衡感的高颜值宋体，适合国风礼盒 |
| **寒蝉端黑宋** (ChillDuanHeiSong) | `ChillDuanHeiSong/` | `SIL OFL 1.1` | 融合黑体粗壮骨架与宋体优雅饰角，比黑体雅致、比宋体硬朗 |
| **寒蝉锦书宋** (ChillJinshuSong) | `ChillJinshuSong/` | `SIL OFL 1.1` | 融合瘦金体骨架与宋体的清峻字形，雅致花茶与东方美学包装首选 |
| **昭源宋体** (Chiron Sung HK) | `ChironSungHK/` | `SIL OFL 1.1` | 传承经典印刷骨架的无极可变现代宋体（含斜体），兼顾长文阅读与高端质感 |
| **Cinzel**（西文） | `Cinzel/` | `SIL OFL 1.1` | 古罗马碑铭大写衬线，适合精酿啤酒与高端礼盒英文视觉 |
| **Cormorant Garamond**（西文细衬线） | `CormorantGaramond/` | `SIL OFL 1.1` | 修长锐利、具法式浪漫感的高精度可变衬线（含斜体），精品花茶与酒标首选 |
| **DM Serif Display**（西文） | `DMSerifDisplay/` | `SIL OFL 1.1` | 高对比度优雅杂志风展示衬线，冷萃咖啡与精酿酒标英文利器 |
| **EB Garamond**（西文正文衬线） | `EBGaramond/` | `SIL OFL 1.1` | 古典文艺复兴衬线（正斜体可变），庄园咖啡与法式包装优雅长文 |
| **猫啃网风雅宋** (MaoKenWang FengYaSong) | `FengYaSong/` | `SIL OFL 1.1` | 兼具古典文人风骨与现代清晰结构的开源大字库宋体（`42,568` 字形，`105/105` 全覆盖），国风礼盒与茶饮首选 |
| **源流明体** (GenRyuMin2 TW) | `GenRyuMin/` | `SIL OFL 1.1` | 比例修长、横笔收细，具有民国/昭和复古铅字书卷气息 |
| **源云明体** (GenWanMin2 TW) | `GenWanMin/` | `SIL OFL 1.1` | 笔画交接处带墨水微晕圆润感，模拟老式铅字印刷温暖怀旧风 |
| **源样明体** (GenYoMin2 TW) | `GenYoMin/` | `SIL OFL 1.1` | 传统铅字印刷体骨架明体，适合怀旧包装上的品牌溯源故事与风味卡 |
| **Hina Mincho**（日系雏明朝） | `HinaMincho/` | `SIL OFL 1.1` | 柔美复古圆角起笔日系明朝体（测试集 `5/7`、常用简体 `86/105`），适合和风甜点、花茶与文创标题 |
| **汇文明朝体 Plus** (HuiwenMincho) | `HuiwenMincho/` | `The Unlicense`（公共领域） | 还原五六十年代旧铅印质感，无限制公共领域开源，怀旧风爆款 |
| **Instrument Serif**（西文窄展示衬线） | `InstrumentSerif/` | `SIL OFL 1.1` | 修长紧凑的当代潮流杂志展示衬线（含斜体），兼具复古胶片与现代编辑气质 |
| **Italiana**（意式高奢细衬线） | `Italiana/` | `SIL OFL 1.1` | 源自意大利复古书法的纤细高挑时尚衬线，优雅轻盈，适合香氛、红酒、花茶与时尚画册大标题 |
| **Kaisei Decol**（日系装饰明朝） | `KaiseiDecol/` | `SIL OFL 1.1` | 笔画末端带小圆点饰角的日系明朝体，兼具古雅与轻快时尚感 |
| **解星特粗明朝** (Kaisei Tokumin) | `KaiseiTokumin/` | `SIL OFL 1.1` | 强横竖粗细反差特明朝体（含 3 字重，测试集 `5/7`、常用简体 `60/105`），专治高对比时尚广告标题 |
| **Libre Baskerville**（西文经典衬线） | `LibreBaskerville/` | `SIL OFL 1.1` | 英伦经典 Baskerville 现代优化可变衬线（含斜体），威士忌与红茶风味故事 |
| **Literata**（Google 图书护眼衬线） | `Literata/` | `SIL OFL 1.1` | Google Play 图书官方光学尺寸可变正文衬线（含斜体），专为长时间舒适阅读打造，适合风味手册与故事长文 |
| **Lora**（西文正文衬线） | `Lora/` | `SIL OFL 1.1` | 温润书卷感现代正文衬线（正斜体可变），适合风味故事与长文说明 |
| **霞鹜文楷明亮体 GB** (LXGW Bright GB) | `LxgwBright/` | `SIL OFL 1.1` | 将西文人文衬线 Ysabeau 与霞鹜文楷 GB 融合（含斜体），中英双语手册利器 |
| **霞鹜铭心宋** (LXGW Heart Serif) | `LxgwHeartSerif/` | `IPA Font License v1.0` | 衍生自日本心明朝体（`105/105` 全覆盖），衬线端头圆润、复古文艺感强 |
| **霞鹜新致宋 Plus** (LXGW Neo ZhiSong Plus) | `LxgwNeoZhiSong/` | `IPA Font License v1.0` | 清秀温和的人文现代宋体，适合茶饮故事、文化长文与雅致副标 |
| **Newsreader**（西文报刊衬线） | `Newsreader/` | `SIL OFL 1.1` | Production Type 打造的光学尺寸可变出版衬线（含斜体），长篇英文阅读极佳 |
| **Playfair Display**（西文） | `PlayfairDisplay/` | `SIL OFL 1.1` | 优雅高对比度现代衬线，精品冷萃与法式气泡水英文大字标配 |
| **Prata**（西文优雅滴水衬线） | `Prata/` | `SIL OFL 1.1` | 经典 Didone 血统的柔和滴水衬线展示体，高贵平衡，适合咖啡礼盒、起泡酒与高端杂志英文主标 |
| **Roboto Slab**（西文粗衬线） | `RobotoSlab/` | `Apache 2.0` | 结构扎实的现代机械粗衬线（可变字重），适合烘焙咖啡与美式包装 |
| **Rozha One**（西文超强反差时尚衬线） | `RozhaOne/` | `SIL OFL 1.1` | 极致横竖粗细反差的时尚海报展示衬线，存在感极其凌厉，适合美妆、香水、精酿与潮流杂志英文主标 |
| **Shippori Mincho**（日系筑紫风明朝） | `ShipporiMincho/` | `SIL OFL 1.1` | 优雅传统日系明朝体（五字重，测试集 `6/7`），适合抹茶、清酒与日式礼盒 |
| **思源宋体 CN** (Source Han Serif CN) | `SourceHanSerifCN/` | `SIL OFL 1.1` | 覆盖 `ExtraLight`、`Light`、`Regular` 至 `Heavy` 全字重，极简与高端包装通吃 |
| **Source Serif 4**（西文正文衬线） | `SourceSerif4/` | `SIL OFL 1.1` | Adobe 权威长文正文衬线（正斜体可变），与思源宋体组成完美双语搭配 |
| **Spectral**（西文出版高雅衬线） | `Spectral/` | `SIL OFL 1.1` | Production Type 打造的五字重高雅出版衬线（含正斜体），适合精品酒标、杂志编辑与品牌故事排版 |
| **STIX Two Text**（西文学术衬线） | `STIXTwoText/` | `SIL OFL 1.1` | 国际科学出版标准高精度正文衬线（正斜体可变），专业说明书与科研刊物 |
| **狮尾四季春 SC** (Swei Spring SC) | `SweiSpringSC/` | `SIL OFL 1.1` | 基于思源宋体简明化并微圆润收角改造的简体宋体，兼具文艺书卷气与现代清爽 |
| **Yeseva One**（古典浪漫展示衬线） | `YesevaOne/` | `SIL OFL 1.1` | 饱满柔美的女性化古典展示衬线，曲线极具装饰韵律，适合花茶、甜品烘焙、美妆与复古礼盒英文标题 |
| **Young Serif**（西文当代粗衬线） | `YoungSerif/` | `SIL OFL 1.1` | 温润厚重的当代复古旧式粗衬线，极适合精品咖啡与燕麦奶新消费包装 |
| **禅旧明朝** (Zen Old Mincho) | `ZenOldMincho/` | `SIL OFL 1.1` | 兼具传统平衡感与极黑张力的出版明朝（含 `Regular`/`Bold`/`Black`，测试集 `5/7`、简体 `60/105`） |

### 03 展示标题、科幻、复古与彩字（`fonts/03-display-decorative/`，共 90 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Alfa Slab One**（西文粗衬线） | `AlfaSlabOne/` | `SIL OFL 1.1` | 极度厚重的块状广告粗衬线，适合美式精酿、烘焙咖啡与复古主标 |
| **Anton**（西文） | `Anton/` | `SIL OFL 1.1` | 超粗无衬线窄体，适合纯英文/数字视觉点缀（如 `330ML`、`SODA`） |
| **Archivo Black**（西文重黑体） | `ArchivoBlack/` | `SIL OFL 1.1` | 源于南美街头海报的厚重几何新怪诞粗黑体，醒目稳重适合促销英文锚点 |
| **Audiowide**（西文电音科幻） | `Audiowide/` | `SIL OFL 1.1` | 融合软倒角管状笔画与扁宽科技感的流线展示体，音乐节、夜场特调与智能硬件英文首选 |
| **Bagel Fat One**（西文膨胀卡通） | `BagelFatOne/` | `SIL OFL 1.1` | 宛如贝果般饱满蓬松的超级圆胖展示体，烘焙甜品、牛奶饮品与趣味联名主标 |
| **Bangers**（西文） | `Bangers/` | `SIL OFL 1.1` | 经典美式漫画爆炸感斜体大字，适合潮饮联名与动感促销标语 |
| **Bebas Neue**（西文） | `BebasNeue/` | `SIL OFL 1.1` | 全大写硬核工业窄体，适合 `ZERO SUGAR` 等参数标签与英文主标 |
| **Big Shoulders Display**（西文极窄） | `BigShouldersDisplay/` | `SIL OFL 1.1` | 高耸紧凑的芝加哥工业风极窄展示可变体，罐身竖排与高密度海报大标题 |
| **Black Han Sans**（韩系超粗标题） | `BlackHanSans/` | `SIL OFL 1.1` | 视觉冲击力极强的韩系极粗标题体，韩式气泡酒与跨境爆款海报常用 |
| **Black Ops One**（西文） | `BlackOpsOne/` | `SIL OFL 1.1` | 重工业模板镂空切角字体，适合功能饮料、能量罐与硬核标签 |
| **Boogaloo**（西文美漫复古） | `Boogaloo/` | `SIL OFL 1.1` | 欢快美式卡通海报手写展示粗体，适合联名活动与促销主题标语 |
| **Bricolage Grotesque**（西文怪诞体） | `BricolageGrotesque/` | `SIL OFL 1.1` | 融合英法复古铅字趣味的三轴可变怪诞无衬线，精品咖啡与新消费品牌爆款 |
| **Bungee**（西文城市招牌） | `Bungee/` | `SIL OFL 1.1` | 街头立体灯箱看板风格全大写体（支持竖排），潮饮与户外大牌绝佳 |
| **Bungee Inline**（复古内嵌线招牌） | `BungeeInline/` | `SIL OFL 1.1` | 内置利落留白镂空线条的复古美式广告招牌字体，适合运动饮品、精酿酒标与潮流复古标签英文主标 |
| **Bungee Shade**（复古 3D 阴影招牌） | `BungeeShade/` | `SIL OFL 1.1` | 纯矢量单色 3D 斜向投影立体招牌字，无需额外特效即可直出复古美式街区海报与饮品罐身英文大字 |
| **Bungee Spice**（COLRv1 火焰渐变彩字） | `BungeeSpice/` | `SIL OFL 1.1` | 自带橙红火焰渐变与立体投影的 COLRv1 彩色招牌体，夏日汽水与促销海报吸睛利器 |
| **Bungee Tint**（COLRv0 复古双色彩字） | `BungeeTint/` | `SIL OFL 1.1` | 内置 `COLR`/`CPAL` 双色矢量层表的复古立体招牌彩字，支持网页/设计器直出复古红黑配色主标 |
| **Cairo Play**（COLRv0 现代双色彩字） | `CairoPlay/` | `SIL OFL 1.1` | 支持倾斜与字重双可变轴的现代几何 `COLRv0` 彩色字，清新活泼，适合数字化营销海报与年轻品牌标题 |
| **Caprasimo**（西文 70 年代胖衬线） | `Caprasimo/` | `SIL OFL 1.1` | 致敬七十年代 Cooper Black 风格的圆润衬线展示体，复古汽水与烘焙标题 |
| **Carter One**（西文弹力卡通） | `CarterOne/` | `SIL OFL 1.1` | 饱满微斜、富有弹力的手绘卡通粗体，休闲零食与饮品英文标题 |
| **Chakra Petch**（西文装甲切角） | `ChakraPetch/` | `SIL OFL 1.1` | 45° 倒角方形工业科幻家族（含 4 字重，兼支持泰文），适合机能风参数标签与电竞英文 |
| **寒蝉德黑体** (ChillDINGothic) | `ChillDIN/` | `SIL OFL 1.1` | 融合德国工业标准 DIN 与思源黑体，工业/运动/硬核参数标 |
| **寒蝉端黑体** (ChillDuanSans) | `ChillDuanSans/` | `SIL OFL 1.1` | 融合 Figtree 几何骨架与思源黑体的多宽幅展示家族（含窄/宽/可变版） |
| **寒蝉宽黑体（带隶意）** (Chill K Sans) | `ChillKSans/` | `SIL OFL 1.1` | 在未来荧黑基础上融入汉隶笔意与避让结构，兼顾古韵与现代张力 |
| **寒蝉团圆体** (ChillReunion) | `ChillReunion/` | `SIL OFL 1.1` | 得意黑 3° 微倾二创版（含 `Round` 与 `Sans`），圆润饱满潮流大标 |
| **寒蝉探黑** (ChillTanHei) | `ChillTanHei/` | `SIL OFL 1.1` | 含 `Organic` 与 `Inorganic` 有机/无机/宽窄多形态的探索性中文美术黑 |
| **Cinzel Decorative**（西文花饰） | `CinzelDecorative/` | `SIL OFL 1.1` | 古罗马铭文配卷草花饰展示体，适合节日礼盒、威士忌与精品咖啡 |
| **Climate Crisis**（西文超重海报） | `ClimateCrisis/` | `SIL OFL 1.1` | 以气候变化为灵感的超厚重可变展示体（`YEAR` 轴），潮饮限定与音乐节海报 |
| **Creepster**（西文万圣暗黑滴墨） | `Creepster/` | `SIL OFL 1.1` | 经典美式 B 级片与万圣节滴墨惊悚大字，节日限定零食、主题派对与暗黑联名首选 |
| **Dela Gothic One**（日系极重黑） | `DelaGothicOne/` | `SIL OFL 1.1` | 视觉压迫感极强的超粗平头日系黑体（常见汉字 `73/105`），抹茶/梅酒爆品海报 |
| **Foldit**（COLRv1 折纸渐变彩字） | `Foldit/` | `SIL OFL 1.1` | 立体折纸条纹渐变层次 COLRv1 可变体，适合文创展览、科技品牌与数字创意海报 |
| **Fraunces**（西文 70 年代复古） | `Fraunces/` | `SIL OFL 1.1` | 软萌圆头复古衬线可变体（含正斜体），风靡新消费与精酿设计 |
| **Fredericka the Great**（西文粉笔） | `FrederickatheGreat/` | `SIL OFL 1.1` | 粉笔素描手绘做旧纹理衬线体，适合咖啡黑板海报与手工牛皮纸包装 |
| **源石黑体** (GenKiGothic2 TW) | `GenKiGothic/` | `SIL OFL 1.1` | 融合硬朗几何切角与膨胀力量感，适合能量/功能饮料大字 |
| **未来荧黑（简体全宽幅）** (Glow Sans SC) | `GlowSansSC/` | `SIL OFL 1.1`（字库） / `MIT`（脚本） | 几何厚重感，含 `Normal`、`Condensed` 与 `Wide` 三种字宽 |
| **Honk**（COLRv1 潮流渐变卡通） | `Honk/` | `SIL OFL 1.1` | 高饱和粉黄渐变与立体阴影 COLRv1 可变展示体，果汁气泡、零食联名与音乐节海报首选 |
| **Kalnia Glaze**（COLRv1 琉璃渐变衬线） | `KalniaGlaze/` | `SIL OFL 1.1` | 维多利亚高对比时尚衬线配彩色琉璃渐变轮廓（双轴可变 COLRv1），美妆与高端甜品视觉绝配 |
| **荆南波波黑** (KN Bobohei Bold) | `KNBobohei/` | `SIL OFL 1.1` | 带波浪律动感与俏皮粗重特征的 POP 商业标题黑体（`105/105` 全覆盖），适合零食饮料、电商促销与趣味海报 |
| **荆南缘默体** (KN Yuanmo) | `KNYuanmo/` | `SIL OFL 1.1` | 重心偏低、极粗扁圆的美术广告标题汉字（`105/105` 全覆盖），萌感与冲击力兼具，适合国潮食品包装 |
| **Luckiest Guy**（西文） | `LuckiestGuy/` | `Apache 2.0` | 饱满手绘广告牌风格全大写粗体，适合果汁汽水与趣味海报 |
| **霞鹜漫黑** (LXGW Marker Gothic) | `LxgwMarkerGothic/` | `SIL OFL 1.1` | 马克笔手绘风格粗黑体，适合年轻化、动漫联名与趣味广告文案 |
| **馒头黑体** (Mantou Sans) | `MantouSans/` | `SIL OFL 1.1` | 基于 Dela Gothic One 补字的厚重复古扁平大黑（实测测试集 `6/7`、常用简体 `86/105`），适合促销主视觉 |
| **Metal Mania**（重金属摇滚展示） | `MetalMania/` | `SIL OFL 1.1` | 锋利尖刺装饰与哥特锋芒兼具的重金属摇滚乐队风展示体，适合音乐节、限定精酿与先锋暗黑主题包装 |
| **Modak**（西文果冻粗卡通） | `Modak/` | `SIL OFL 1.1` | 极度膨胀棉花糖/果冻感卡通大字，适合果汁软糖与趣味联名主标 |
| **Monoton**（西文） | `Monoton/` | `SIL OFL 1.1` | 平行霓虹灯管条纹装饰体，适合派对、夜场特调与音乐节物料 |
| **Nabla**（COLRv1 3D 等距彩字） | `Nabla/` | `SIL OFL 1.1` | 3D 等距游戏风矢量彩色可变体（COLRv1 深度/高光轴），适合电竞潮玩与数字海报主视觉 |
| **Orbitron**（西文科幻） | `Orbitron/` | `SIL OFL 1.1` | 几何未来科幻展示可变体，适合电竞能量饮料与太空主题联名 |
| **Oswald**（西文） | `Oswald/` | `SIL OFL 1.1` | 经典修长无衬线可变字重，适合罐身侧面营养标签与英文副标 |
| **Oxanium**（西文机甲 HUD 科幻） | `Oxanium/` | `SIL OFL 1.1` | 带斜切倒角与方正机械骨架的可变科幻无衬线，游戏 HUD、能源罐体与硬核工业参数首选 |
| **Pirata One**（西文哥特） | `PirataOne/` | `SIL OFL 1.1` | 现代改良锐利哥特体，易读性佳，适合 IPA 啤酒与潮流联名 |
| **Poiret One**（西文 Art Deco） | `PoiretOne/` | `SIL OFL 1.1` | 二十世纪装饰艺术几何细线体，适合杜松子酒、香槟与轻奢饮品 |
| **Rampart One**（日系 3D 立体阴影） | `RampartOne/` | `SIL OFL 1.1` | 自带立体阴影厚度的日系卡通展示体（日文基准，测试集 `5/7`），潮玩零食海报 |
| **Reem Kufi Fun**（COLRv0 现代几何彩字） | `ReemKufiFun/` | `SIL OFL 1.1` | 融入活力彩绘配色与现代几何比例的可变 `COLRv0` 彩色艺术字，适合节庆海报、跨文化品牌与潮流视觉 |
| **Reggae One**（日系锐角狂放体） | `ReggaeOne/` | `SIL OFL 1.1` | 锋利三角切角日系黑体，适合热血动漫联名、能量特调与夏日冰饮 |
| **Righteous**（西文） | `Righteous/` | `SIL OFL 1.1` | 复古未来派圆润几何，适合夜店、派对与气泡水英文标语 |
| **RocknRoll One**（日系摇滚圆黑） | `RocknRollOne/` | `SIL OFL 1.1` | 厚重圆润的日系流行展示黑体，适合果啤、音乐节与年轻潮流物料 |
| **Rubik Broken Fax**（故障传真噪点体） | `RubikBrokenFax/` | `SIL OFL 1.1` | 还原老式传真机信号干扰与错位条纹的赛博故障展示体，适合科技快闪、先锋电子与复古未来主义海报 |
| **Rubik Bubbles**（西文气泡体） | `RubikBubbles/` | `SIL OFL 1.1` | 带有液体气泡水滴吹胀轮廓的卡通字体，气泡水与冷饮视觉绝佳 |
| **Rubik Burned**（灼烧裂纹做旧体） | `RubikBurned/` | `SIL OFL 1.1` | 边缘焦黑侵蚀与裂纹纹理的火焰灼烧展示体，适合重烘焙咖啡、辛辣调味零食与硬核摇滚主题海报 |
| **Rubik Distressed**（西文做旧印章肌理） | `RubikDistressed/` | `SIL OFL 1.1` | 粗糙磨砂与油墨印章斑驳做旧肌理粗黑体，适合美式精酿、烘焙咖啡与牛皮纸袋英文 |
| **Rubik Glitch**（西文故障撕裂） | `RubikGlitch/` | `SIL OFL 1.1` | 赛博数字信号错位撕裂视觉字体，电竞能量饮品、电音演出与科幻联名首选 |
| **Rubik Mono One**（西文方块等宽） | `RubikMonoOne/` | `SIL OFL 1.1` | 全大写等宽结构的极厚重几何圆角字体，潮流贴纸、滑板品牌与限量数字标签 |
| **Rubik Moonrocks**（月球陨石肌理体） | `RubikMoonrocks/` | `SIL OFL 1.1` | 带多孔岩石与月球环形山斑驳纹理的粗重展示体，适合航天联名、矿泉苏打、潮玩盲盒与趣味海报 |
| **Rubik Spray Paint**（西文喷漆涂鸦） | `RubikSprayPaint/` | `SIL OFL 1.1` | 街头喷罐雾化飞溅效果涂鸦字体，滑板潮牌、街舞赛事与潮饮联名海报利器 |
| **Rubik Vinyl**（黑胶唱片刻纹体） | `RubikVinyl/` | `SIL OFL 1.1` | 充满黑胶唱片同心圆沟槽纹理的复古音乐展示体，适合音乐联名、复古电台、酒吧特调与咖啡馆英文标题 |
| **Rubik Wet Paint**（湿润滴漆涂鸦体） | `RubikWetPaint/` | `SIL OFL 1.1` | 模拟未干油漆自然垂落滴流效果的街头涂鸦展示体，适合万圣节限定、街头潮牌与酷炫精酿英文点缀 |
| **Russo One**（西文） | `RussoOne/` | `SIL OFL 1.1` | 硬派力量感粗黑，适合运动饮料、电解质水英文大标题 |
| **Rye**（西文西部木刻） | `Rye/` | `SIL OFL 1.1` | 浓郁美式西部木刻雕刻衬线，适合精酿酒馆与复古零食英文 |
| **Saira Stencil One**（西文现代镂空） | `SairaStencilOne/` | `SIL OFL 1.1` | 修长挺拔的现代工业喷绘模板镂空体，适合仓储箱体、机能潮牌与能量饮品英文标签 |
| **Sedgwick Ave Display**（西文街头签名涂鸦） | `SedgwickAveDisplay/` | `SIL OFL 1.1` | 纽约布朗克斯嘻哈文化粗斜记号笔涂鸦体，潮流饮品、潮鞋联名与街区活动主标 |
| **Shippori Antique**（筑紫复古粗黑） | `ShipporiAntique/` | `SIL OFL 1.1` | 带雕版起收笔韵味的复古粗黑明朝（测试集 `6/7`、常用简体 `68/105`），适合复古潮饮与碑刻风标题 |
| **Shrikhand**（西文 70 年代波浪） | `Shrikhand/` | `SIL OFL 1.1` | 浓郁七十年代波普摇滚风饱满斜体，适合复古汽水与音乐节联名 |
| **Sixtyfour Convergence**（COLRv1 立体像素彩字） | `SixtyfourConvergence/` | `SIL OFL 1.1` | 支持四轴可变与 `COLRv1` 渐变彩层的先锋立体像素矢量字，赛博潮玩、电子音乐与游戏宣传直出神器 |
| **得意黑** (Smiley Sans) | `SmileySans/` | `SIL OFL 1.1` | 现代窄斜体，适合潮流主标题、促销大字与运动/气泡类包装 |
| **Stardos Stencil**（复古衬线喷漆模版） | `StardosStencil/` | `SIL OFL 1.1` | 结合军工镂空模版与古典粗衬线的双字重展示体（`Regular`/`Bold`），适合户外露营、工装与精酿标签 |
| **Stick**（日系直切机甲体） | `Stick/` | `SIL OFL 1.1` | 锐利直线与直角硬切构成的高冲击汉字展示体（测试集 `5/7`、常用简体 `60/105`），适合机甲与电竞中文标题 |
| **狮尾斧头黑体 SC** (Swei Ax Sans CJKsc) | `SweiAxSans/` | `SIL OFL 1.1` | 简体全覆盖（`7/7`、`105/105`）的锐利斧切角复古美术黑，适合硬核潮牌与强张力海报 |
| **狮尾半月体 SC** (Swei HalfMoon CJKsc) | `SweiHalfMoon/` | `SIL OFL 1.1` | 笔画端头带半月形微喇叭衬角的简体全覆盖复古美术黑（`Regular`/`Bold`/`Black`、`105/105`），极具港台复古招牌韵味 |
| **Syncopate**（西文极宽科幻） | `Syncopate/` | `Apache 2.0` | 水平极度宽张的未来无衬线全大写体，能量饮料罐身环绕英文首选 |
| **Syne**（西文） | `Syne/` | `SIL OFL 1.1` | 先锋艺术宽张几何展示体，适合精酿啤酒与潮流苏打水 |
| **Teko**（西文运动） | `Teko/` | `SIL OFL 1.1` | 高耸方正的工业赛事号码窄体（可变字重），适合运动/容量参数标 |
| **Tektur**（西文双轴赛博装甲） | `Tektur/` | `SIL OFL 1.1` | 宽窄与字重双轴可变模块化赛博展示体，赛博朋克联名与重工产品英文主标利器 |
| **Train One**（日系双线空心卡通） | `TrainOne/` | `SIL OFL 1.1` | 复古铁道铭牌启发双线空心立体字体（带汉字支持），漫画海报首选 |
| **Ultra**（西文超重粗衬线） | `Ultra/` | `Apache 2.0` | 极高对比度的超厚重克拉伦登粗衬线体，美式复古零食与咖啡海报绝佳 |
| **Unbounded**（西文先锋几何） | `Unbounded/` | `SIL OFL 1.1` | 极宽字面配独特几何圆角切口的可变展示体，数字潮牌与精酿罐身张力十足 |
| **无界黑** (Unbounded Sans) | `UnboundedSans/` | `SIL OFL 1.1` | 超宽扁张力的开源现代中文展示黑体（`105/105` 全覆盖），力量感爆棚，适合潮流海报、潮饮与主 KV 大字 |
| **UnifrakturMaguntia**（西文哥特） | `UnifrakturMaguntia/` | `SIL OFL 1.1` | 古典德式黑体字（Fraktur），黑啤、修道院精酿与暗黑酒标经典 |
| **Wallpoet**（硬核几何机甲模版） | `Wallpoet/` | `SIL OFL 1.1` | 带棱角切割与模版断裂感的重型几何科幻展示体，适合电竞外设、机甲模型、功能能量饮与赛博海报 |
| **WDXL 润滑体 SC** (WDXL Lubrifont SC) | `WDXLLubrifontSC/` | `SIL OFL 1.1` | 简体全覆盖（`7/7`、`105/105`）复古机械圆角美术标题体，港风看板与潮饮主标利器 |
| **站酷庆科黄油体** (ZCOOL QingKe HuangYou) | `ZCOOLQingKeHuangYou/` | `SIL OFL 1.1` | 线条硬朗带微圆角的窄结构几何展示体（Google Fonts 官方 OFL 收录） |

### 04 毛笔书法、篆刻与古籍雕版（`fonts/04-calligraphy-antique/`，共 25 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **莫大毛笔字体** (Bakudai Font) | `BakudaiFont/` | `SIL OFL 1.1` | 苍劲有力毛笔书法体（偏繁体基准，测试集 `6/7`），国潮茶饮与酒标大标题 |
| **寒蝉龙苍楷** (ChillCalligraphy) | `ChillCalligraphy/` | `SIL OFL 1.1` | 潇洒霸气的现代毛笔行楷书法体，国潮茶饮与酒饮主标必选 |
| **寒蝉正楷** (ChillKai) | `Chillkai/` | `SIL OFL 1.1` | 传统毛笔楷书风骨，适合传统礼盒、米酒、凉茶与国风品牌题字 |
| **寒蝉活字仿宋** (ChillMovableType) | `ChillMovableType/` | `SIL OFL 1.1` | 古典活字印刷气息（含瘦高窄粗版），冷萃咖啡罐与复古瓶标佳选 |
| **寒蝉拙楷** (ChillZhuoKai) | `ChillZhuoKai/` | `SIL OFL 1.1` | 质朴拙趣的毛笔楷书，适合手冲风味、果醋、山野纯茶标签 |
| **一点明朝体** (I.Ming 8.10) | `IMing/` | `IPA Font License v1.0` | 收录超 6 万字形（含大量生僻扩展字）的传承明朝体，古籍雕版韵味浓厚 |
| **敬峰中山王篆** (JFZSKSealScript) | `JFZSKSealScript/` | `SIL OFL 1.1` | 纯开源数字战国古篆（常用汉字 `91/105`），适合传统名茶、酒饮印章 |
| **钟齐流江毛草** (Liu Jian Mao Cao) | `LiuJianMaoCao/` | `SIL OFL 1.1` | 飞白狂放的毛笔草书，适合强国潮冲击力主视觉与江湖风格标题 |
| **钟齐龙藏体** (Long Cang) | `LongCang/` | `SIL OFL 1.1` | 飘逸潇洒的现代毛笔行草（Google Fonts 官方 OFL 收录、简体 `105/105`），适合国风茶饮与文创海报题字 |
| **霞鹜篆书** (LXGW Seal · alpha) | `LxgwSeal/` | `SIL OFL 1.1` | 兼容 Unicode 小篆区块的开源古篆实验项目（**预览版 302 字形 / 207 汉字，常用简体 `26/105`**），印章与单字装饰用 |
| **霞鹜文楷** (LXGW WenKai) | `LxgwWenKai/` | `SIL OFL 1.1` | 含 `Light`、`Regular`、`Medium`，新中式茶饮、文创与温润文案首选 |
| **霞鹜臻楷** (LXGW ZhenKai) | `LxgwZhenKai/` | `SIL OFL 1.1` | 比文楷更粗厚有力，适合中式茶饮罐身核心品名大标题 |
| **猫啃硬笔楷书简体** (MaokenYingBiKaiShuJ) | `MaokenYingBiKaiShu/` | `SIL OFL 1.1` | 端正清爽的开源硬笔正楷简体字库（`7,672` 字形，`105/105` 全覆盖），适合国风说明、书法教学与文艺信笺 |
| **马善政毛笔楷书** (Ma Shan Zheng) | `MaShanZheng/` | `SIL OFL 1.1` | 浑厚大气现代毛笔楷书，适合国风主题大标与餐饮酒饮招牌 |
| **彭蠡文楷** (Pengli WenKai) | `Pengli/` | `SIL OFL 1.1` | 依据《古籍印刷通用字规范字形表》收字调形，适合古籍典藏与传承茶礼 |
| **黄令东齐伋体** (Qiji Combo) | `Qiji/` | `SIL OFL 1.1` | 还原明代木刻雕版古籍真迹并附带补字（测试集 `7/7` 全中），传统名茶与高端礼盒 |
| **演示春风楷** (Slide Chunfeng) | `SlideChunfeng/` | `SIL OFL 1.1` | 清逸流畅的软笔行楷（`6,980` 字形、简体 `105/105`），适合节气海报、酒饮标签与文创品牌副题 |
| **演示夏行楷** (Slide Xiaxing) | `SlideXiaxing/` | `SIL OFL 1.1` | 豪放雄健的现代毛笔行楷（`6,972` 字形、简体 `105/105`），适合国潮主视觉、活动大字与武侠/餐饮题字 |
| **剔骨仿宋** (tkFangSong) | `TkFangSong/` | `SIL OFL 1.1` | 基于开源骨架重绘的完整雕版仿宋（测试集 `7/7`、常用简体 `105/105`），与朱雀仿宋预览版互补 |
| **佑字·墨** (Yuji Boku) | `YujiBoku/` | `SIL OFL 1.1` | 浓墨粗笔苍劲毛笔书法体（测试集 `5/7`、常用简体 `60/105`），适合厚重牌匾与酒饮大字 |
| **佑字·舞** (Yuji Mai) | `YujiMai/` | `SIL OFL 1.1` | 奔放飞动的毛笔行楷手书体（测试集 `5/7`、常用简体 `60/105`），适合餐饮海报与文化题字 |
| **佑字·肃** (Yuji Syuku) | `YujiSyuku/` | `SIL OFL 1.1` | 日本书法家质朴手写毛笔书法（常见汉字 `71/105`），抹茶与清酒佳选 |
| **禅古籍明朝** (Zen Antique) | `ZenAntique/` | `SIL OFL 1.1` | 厚重复古汉字配纤细假名与拉丁字母混排体（测试集 `5/7`、常用简体 `60/105`），适合书籍封面与文创礼盒 |
| **钟齐志莽行书** (Zhi Mang Xing) | `ZhiMangXing/` | `SIL OFL 1.1` | 笔锋刚健灵动的手写行书，适合茶饮、文创海报与主题题字 |
| **朱雀仿宋** (Zhuque Fangsong) | `ZhuqueFangsong/` | `SIL OFL 1.1` | 雕版仿宋美感（技术预览版 `v0.212`，正式印刷前请核对生僻字） |

### 05 日常手写、花体与卡通圆体（`fonts/05-handwriting-cartoon/`，共 44 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Alex Brush**（流畅现代手写花体） | `AlexBrush/` | `SIL OFL 1.1` | 兼顾华丽刷笔韵律与高易读性的开源英文手写体，上伸下延克制整齐，适合包装品牌签名与礼盒标语 |
| **Allura**（浪漫柔美连笔花体） | `Allura/` | `SIL OFL 1.1` | 温柔简约的当代法式连笔手写花体，装饰克制、读感轻盈，适合美妆护肤、气泡香槟与甜点包装英文 |
| **黑糖话梅体** (BlackSugarPlumCandy) | `BlackSugarPlumCandy/` | `SIL OFL 1.1` | 超粗胖卡通萌系手写体（简体 `105/105`），果汁软糖与儿童饮品首选 |
| **Bubblegum Sans**（西文泡泡糖） | `BubblegumSans/` | `SIL OFL 1.1` | 欢快泡泡糖手绘卡通无衬线，适合儿童乳饮与漫画对话英文 |
| **Caveat**（西文日常手写） | `Caveat/` | `SIL OFL 1.1` | 自然随性的手写笔记可变字体，适合风味批注与手写推荐语 |
| **Cherry Bomb One**（日系气泡卡通） | `CherryBombOne/` | `SIL OFL 1.1` | 超圆胖蓬松的日系气泡卡通（含假名与拉丁，不含汉字），日式副标点缀 |
| **Chewy**（西文 Q 弹手写） | `Chewy/` | `Apache 2.0` | 俏皮跳跃的糖果手写展示体，儿童果饮与卡通联名包装绝配 |
| **寒蝉半圆体** (ChillRoundM) | `ChillRound/` | `SIL OFL 1.1` | 补全简体字库，边角圆润软萌，适合鲜果乳饮与风味苏打 |
| **寒蝉圆黑体** (ChillRoundGothic) | `ChillRoundGothic/` | `SIL OFL 1.1` | 大陆简体全兼容的圆角黑体家族，字重丰富，果汁软饮佳选 |
| **Comic Neue**（西文漫画对白） | `ComicNeue/` | `SIL OFL 1.1` | 经典 Comic Sans 的现代开源重制版（正/粗/斜四字重），漫画分镜标配 |
| **Dancing Script**（西文灵动花体） | `DancingScript/` | `SIL OFL 1.1` | 富有亲和力的可变字重现代手写花体，适合甜品与风味标签 |
| **Fredoka**（西文糖果圆体） | `Fredoka/` | `SIL OFL 1.1` | 圆滚滚糖果卡通双轴可变体（宽窄/粗细），果汁维C等快消爆款英文 |
| **源泉圆体** (GenSenRounded2 TW) | `GenSenRounded/` | `SIL OFL 1.1` | 字重饱满 Q 弹，适合吸睛大字（偏繁/日字形标准，冷僻简体需核对） |
| **Great Vibes**（西文优雅花体） | `GreatVibes/` | `SIL OFL 1.1` | 华丽流畅的古典铜板连笔花体，适合香槟、花茶与礼盒英文题词 |
| **Hachi Maru Pop**（日系少女手写） | `HachiMaruPop/` | `SIL OFL 1.1` | 甜美丸圆日系手写体（常见汉字 `71/105`），日式甜点与气泡饮绝佳 |
| **芫荽体** (Iansui) | `Iansui/` | `SIL OFL 1.1` | 基于 Klee One 优化的手写人文楷体（偏繁体基准，测试集 `5/7`），文艺读物佳选 |
| **Italianno**（意式纤细手写花体） | `Italianno/` | `SIL OFL 1.1` | 极具意式风情与手工墨水韵味的纤细连笔花体，适合精品咖啡、手工巧克力、意面与沙龙品牌英文 |
| **清松手写体** (JasonHandwriting) | `JasonHandwriting/` | `SIL OFL 1.1` | 真实原子笔手写感（实测 1 号简体覆盖全，2 号缺简体“气”字） |
| **Jua**（韩系卡通圆体） | `Jua/` | `SIL OFL 1.1` | 圆润憨态的韩系手写毛刷体，适合韩风果茶、酸奶与软糖零食包装 |
| **Kaushan Script**（动感粗毛刷手写） | `KaushanScript/` | `SIL OFL 1.1` | 充满力量与速度感的动态粗刷手写体，不羁洒脱，适合户外运动、精酿啤酒、精烤汉堡与潮饮标语 |
| **荆南麦圆体** (KN Maiyuan) | `KNMaiyuan/` | `SIL OFL 1.1` | 横竖粗细均一、萌系治愈的开源中文手写圆体（`17,491` 字形，`105/105` 全覆盖），适合零食、奶茶与亲子物料 |
| **苦累蛙圆体** (Kurewa Gothic) | `KurewaGothic/` | `SIL OFL 1.1` | 带俏皮弯钩笔意的萌系圆体（常用简体全覆盖），手帐与零食包装常用 |
| **Lobster**（西文） | `Lobster/` | `SIL OFL 1.1` | 经典粗圆复古连笔草书展示体，甜品、复古汽水英文主标 |
| **霞鹜 975 圆体** (LXGW 975 Yuan) | `Lxgw975Yuan/` | `SIL OFL 1.1` | 融合思源黑体与狮尾圆体优点的开源现代中文圆体（含 `400W`/`700W` 双字重，`105/105` 全覆盖），温柔利落 |
| **马路口圆体 SC** (Maruko Gothic SC) | `MarukoGothic/` | `SIL OFL 1.1` | 基于 Zen Maru Gothic 补全简体三万余字，Q 弹清秀，果茶乳饮佳选 |
| **Mochiy Pop One**（年糕团子 POP） | `MochiyPopOne/` | `SIL OFL 1.1` | 软糯团子感日系手写 POP 卡通体（`14,000+` 字形），超市促销与萌系奶茶首选 |
| **M PLUS Rounded 1c**（日系丸文字） | `MPLUSRounded1c/` | `SIL OFL 1.1` | 从 `Thin` 到 `Black` 全字重覆盖的经典日系圆体，极简到可爱皆宜 |
| **内海字体** (NaikaiFont) | `NaikaiFont/` | `SIL OFL 1.1` | 基于濑户字体大幅补全近五万字形的温馨手写体（简体 `7/7` 全覆盖），轻松消费文案 |
| **何某手写体** (NaniFont) | `NaniFont/` | `SIL OFL 1.1` | 稚拙童趣感手写卡通体（`24,000+` 字，简体全覆盖），儿童饮品与甜品绝佳 |
| **粉圆体** (jf open huninn) | `OpenHuninn/` | `SIL OFL 1.1` | 基于 Kosugi Maru 优化的甜美日常圆体（偏繁体基准，冷僻简体需核对） |
| **Pacifico**（西文） | `Pacifico/` | `SIL OFL 1.1` | 冲浪文化手写毛刷连笔体，阳光果饮与夏日海滩风联名 |
| **Permanent Marker**（西文） | `PermanentMarker/` | `Apache 2.0` | 街头粗马克笔手写体，涂鸦风、滑板潮饮与个性联名广告 |
| **Pinyon Script**（皇室鹅毛花体） | `PinyonScript/` | `SIL OFL 1.1` | 经典倾斜浪漫的古典鹅毛笔花体，连笔极其华丽飘逸，适合红酒庄园、高端香水礼盒与婚礼请柬英文 |
| **大波浪圆体** (PopGothic) | `PopGothic/` | `SIL OFL 1.1` | 基于 Hachi Maru Pop 补字改造的气泡圆体（偏繁体基准，测试集 `5/7`），萌系甜品 |
| **Potta One**（胖刷 POP 卡通） | `PottaOne/` | `SIL OFL 1.1` | 饱满粗刷弹力 POP 卡通体（含汉字支持），适合趣味餐饮与饮品宣传 |
| **资源圆体 CN** (Resource Han Rounded CN) | `ResourceHanRoundedCN/` | `SIL OFL 1.1` | 基于思源黑体 CN 圆角化的高完整度开源圆体（`Regular` 至 `Heavy`），零缺字 |
| **Sacramento**（西文极简花体） | `Sacramento/` | `SIL OFL 1.1` | 均匀修长的单线复古手写签名体，植物系与轻奢包装气质突出 |
| **Satisfy**（美式复古霓虹连笔） | `Satisfy/` | `Apache 2.0` | 经典美式 50 年代复古画报连笔手写体（`Apache 2.0` 极度宽松），适合苏打汽水、咖啡馆与复古冰淇淋包装 |
| **Titan One**（西文） | `TitanOne/` | `SIL OFL 1.1` | 胖圆卡通大字，非常适合果汁气泡水与维C饮品的英文品名 |
| **小赖字体** (Xiaolai) | `Xiaolai/` | `SIL OFL 1.1` | 基于濑户字体补齐简体的温馨可爱手写体，果茶、酸奶与轻饮热门 |
| **悠哉字体** (Yozai) | `Yozai/` | `SIL OFL 1.1` | 含 `Light`、`Regular`、`Medium`（简体 `105/105`），温柔软萌手写体 |
| **Yusei Magic**（日系油性笔手写） | `YuseiMagic/` | `SIL OFL 1.1` | 模拟粗头油性记号笔自然书写的日系手写体（日文基准，测试集 `5/7`），货架签佳选 |
| **站酷快乐体** (ZCOOL KuaiLe) | `ZCOOLKuaiLe/` | `SIL OFL 1.1` | 轻松活泼的手绘卡通圆体（Google Fonts 官方 OFL 收录） |
| **站酷小薇 LOGO 体** (ZCOOL XiaoWei) | `ZCOOLXiaoWei/` | `SIL OFL 1.1` | 兼具手写温度与微衬线收尾的精致艺术体（Google Fonts 官方 OFL 收录） |

### 06 编程等宽与复古打字机（`fonts/06-monospace-code/`，共 17 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Atkinson Hyperlegible Mono**（无障碍易读等宽） | `AtkinsonHyperlegibleMono/` | `SIL OFL 1.1` | 盲文研究所无障碍等宽可变体（含斜体），专治批号、验证码与技术参数零误读 |
| **Cascadia Code**（微软现代等宽） | `CascadiaCode/` | `SIL OFL 1.1` | 微软开源 Windows Terminal 标配等宽字体（含连字与斜体），饱满清晰 |
| **Courier Prime**（西文电影剧本打字机） | `CourierPrime/` | `SIL OFL 1.1` | 好莱坞电影剧本标准优化版现代等宽打字机（含正粗斜四字重），适合清晰文档与标签印刷 |
| **Cutive Mono**（经典机械打字机） | `CutiveMono/` | `SIL OFL 1.1` | 还原 20 世纪老式机械打字机墨印韵味的经典衬线等宽体，适合牛皮纸包装、复古咖啡溯源卡与影视剧本 |
| **Fira Code**（西文编程连字等宽） | `FiraCode/` | `SIL OFL 1.1` | 开源编程连字等宽标杆（支持丰富运算连字），代码展示与极客技术标签首选 |
| **Geist Mono**（西文极简等宽） | `GeistMono/` | `SIL OFL 1.1` | Vercel 出品的瑞士极简风等宽可变字体（含斜体），数字与符号对齐严谨 |
| **IBM Plex Mono**（西文工业等宽） | `IBMPlexMono/` | `SIL OFL 1.1` | 带有优雅人文机械感与斜体的五字重等宽家族，精密批号与规格标签利器 |
| **Inconsolata**（人文编程等宽） | `Inconsolata/` | `SIL OFL 1.1` | 开源界长盛不衰的人文几何编程等宽字体（字宽/字重双轴可变），曲线温润易读，适合技术文档与极简参数 |
| **Intel One Mono**（英特尔开发者等宽） | `IntelOneMono/` | `SIL OFL 1.1` | Intel 官方与 Frere-Jones 联合打造的高清晰开发者等宽（5 核心字重），专为低视力与防混淆阅读优化 |
| **JetBrains Mono**（西文等宽） | `JetBrainsMono/` | `SIL OFL 1.1` | 含 `Regular`、`Bold` 与 `Italic`、`BoldItalic`，适合条码与配料数字 |
| **Major Mono Display**（先锋解构等宽） | `MajorMonoDisplay/` | `SIL OFL 1.1` | 极具建筑解构与未来实验美感的几何等宽展示体，大写字母艺术化变体惊艳，适合潮牌海报与唱片封面 |
| **Maple Mono CN**（中英等宽） | `MapleMonoCN/` | `SIL OFL 1.1` | 中英文 2:1 严格对齐的圆角等宽体，适合成分参数表与科技风排版 |
| **Martian Mono**（硬核粗犷赛博等宽） | `MartianMono/` | `SIL OFL 1.1` | Evil Martians 打造的硬朗宽大双轴可变等宽字体（字宽/字重），极具工业铭牌、机能潮牌与参数表质感 |
| **Monaspace Neon**（GitHub 纹理修复等宽） | `MonaspaceNeon/` | `SIL OFL 1.1` | GitHub Next 出品的新一代程序员等宽家族（`Regular`/`Bold`/`Italic`/`BoldItalic` OTF），首创纹理修复提升可读性 |
| **Share Tech Mono**（西文科技等宽） | `ShareTechMono/` | `SIL OFL 1.1` | 硬朗切角的实验室终端风格等宽体，适合机能风技术规格参数 |
| **Special Elite**（西文复古做旧打字机） | `SpecialElite/` | `Apache 2.0` | 真实老式机械打字机重墨磨损斑驳质感，适合咖啡烘焙批号、档案风包装与侦探小说物料 |
| **Victor Mono**（西文连字手写斜体等宽） | `VictorMono/` | `SIL OFL 1.1` | 纤细优雅、配备真手写连笔斜体的开发者可变等宽体（正斜双 VF），适合极客品牌手册与代码截屏海报 |

### 07 像素点阵与电子数码管（`fonts/07-pixel-retro/`，共 17 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **方舟像素字体** (Ark Pixel 12px 简体) | `ArkPixel/` | `SIL OFL 1.1` | 高人气开源 `12px` 泛中日韩像素黑体（含比例与等宽简体版），游戏潮饮联名首选 |
| **寒蝉点阵体** (ChillBitmap) | `ChillBitmap/` | `SIL OFL 1.1` | 含 `7px` 与 `16px` 双规格（简体 `105/105`），复古屏幕与游戏联名佳选 |
| **寒蝉月影等宽像素** (ChillMoonMono) | `ChillMoonmono/` | `SIL OFL 1.1` | 原创带手写温度的人文西文等宽像素字体（908 字形），适合复古终端、像素独立游戏 UI 与潮流编号标签 |
| **俐方体 11 号** (Cubic 11) | `Cubic11/` | M+ 自由软件许可 | `11x11` 点阵像素字体，适合游戏联名罐、电竞能量饮料与复古专题 |
| **DotGothic16**（日系 16px 点阵黑） | `DotGothic16/` | `SIL OFL 1.1` | 经典 `16x16` 复古游戏机点阵黑体（日文基准，测试集 `5/7`），千禧年电子宠物感 |
| **Doto**（Nothing 风圆点矩阵可变体） | `Doto/` | `SIL OFL 1.1` | 以圆形 LED 点阵排布打造的极简先锋双轴可变体（圆度/字重），浓厚 Nothing 科技硬件与机场翻牌美学 |
| **DSEG**（7段/14段数码管） | `DSEG/` | `SIL OFL 1.1` | 真实电子表液晶数码管字体（含 7 段与 14 段数字字母），赛博与日期标 |
| **缝合像素字体** (Fusion Pixel) | `FusionPixel/` | `SIL OFL 1.1` | `12px` 简体专版（含比例版与等宽版），高清晰度中文复古像素排版神器 |
| **Handjet**（喷码点阵可变体） | `Handjet/` | `SIL OFL 1.1` | 模拟工业喷墨打码机与 LED 点阵的多轴可变像素体（支持点形与栅格轴），冷链、潮饮与工业潮牌神级字体 |
| **Jacquard 12**（像素黑体哥特） | `Jacquard12/` | `SIL OFL 1.1` | 将中世纪哥特 Blackletter 与 12px 像素织机网格大胆碰撞的创意展示体，RPG 游戏与暗黑潮牌绝配 |
| **Micro 5**（微型液晶像素） | `Micro5/` | `SIL OFL 1.1` | 专为极小字号与狭窄空间打造的紧凑 5px 电子表像素体，适合日期批号、复古硬件铭牌与数字角标 |
| **Pixelify Sans**（现代可变像素无衬线） | `PixelifySans/` | `SIL OFL 1.1` | 最受欢迎的现代可变像素无衬线之一，字重平滑可调，适合复古游戏联动、潮玩包装与数码像素风海报 |
| **Press Start 2P**（西文） | `PressStart2P/` | `SIL OFL 1.1` | 经典 8-bit 复古街机点阵像素西文，适合搭配中文点阵像素使用 |
| **Silkscreen**（西文 8-bit 像素） | `Silkscreen/` | `SIL OFL 1.1` | 专为极小像素网格设计的高清复古 8-bit 像素字体，游戏联名与复古参数标 |
| **Sixtyfour**（C64 复古扫描线等宽像素） | `Sixtyfour/` | `SIL OFL 1.1` | 致敬 Commodore 64 经典 8-bit 计算机的扫描线可变像素等宽体，含光晕/扫描线轴，复古蒸汽波绝配 |
| **Tiny5**（超紧凑 5px 极限像素） | `Tiny5/` | `SIL OFL 1.1` | 极致 5×5 像素网格构成的多轴可变点阵字体（含斜体），支持颗粒圆润/抖动等趣味轴，微缩数码感爆棚 |
| **VT323**（西文 CRT 终端像素） | `VT323/` | `SIL OFL 1.1` | 复刻 DEC VT320 屏幕扫描线像素感，赛博朋克与复古电子产品风英文点缀 |

### 08 开源矢量图标与专业符号（`fonts/08-icons-symbols/`，共 24 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Bootstrap Icons**（官方开源图标库） | `BootstrapIcons/` | `MIT` | Bootstrap 官方维护的 2,077 枚高质量统一风格矢量图标字体（含桌面 `.ttf` 与 `.woff2`），`MIT` 协议商业自由度极高 |
| **Boxicons**（商业极简矢量图标） | `Boxicons/` | `MIT` | 含 1,638 枚简洁清爽商业级矢量图标（`.ttf`），线条干净统一，适合网页、SaaS 产品与品牌手册 |
| **Devicon**（编程语言与技术栈图标） | `Devicon/` | `MIT` | 专为开发者打造的 1,360 枚编程语言、框架、云服务与开发工具图标字体（`.ttf`），技术大会与文档神器 |
| **Fluent System Icons**（微软线性图标） | `FluentSystemIcons/` | `MIT` | 微软官方万余枚现代 UI 线性/面性桌面图标字库，圆角现代且商用极自由 |
| **Font Awesome 7 Free**（矢量图标） | `FontAwesomeFree/` | `SIL OFL 1.1` | 含 `Solid`、`Regular` 与 `Brands` 三套桌面字体，水瓶/环保/认证图标齐全 |
| **Ionicons**（跨平台极简图标） | `Ionicons/` | `MIT` | Ionic 团队打造的高辨识度 699 枚跨平台移动端矢量图标字体（`.ttf`），几何匀称干净 |
| **Libre Barcode 128 Text**（Code128 条码） | `LibreBarcode128Text/` | `SIL OFL 1.1` | 支持全 ASCII 的高密度 Code128 条形码字体，机能风标签与工业包装视觉细节 |
| **Libre Barcode 39 Text**（Code39 条码） | `LibreBarcode39Text/` | `SIL OFL 1.1` | 输入 `*内容*` 自动生成带底部读数的 Code39 条形码，适合潮牌视觉装饰与内部编号 |
| **Libre Barcode EAN13 Text**（EAN-13 条码） | `LibreBarcodeEAN13Text/` | `SIL OFL 1.1` | 排版国际商品 EAN-13 条码形态（正式零售印前须以 GS1 专业校验工具复核校验位） |
| **Lucide Icons**（极简社区图标） | `LucideIcons/` | `ISC`（含部分 Feather `MIT` 衍生图标） | 继承自 Feather Icons 的现代极简线性图标字库，线条均匀耐看 |
| **Material Symbols Outlined**（谷歌图标） | `MaterialSymbols/` | `Apache 2.0` | 支持英文连字直出极简线性图标（如 `eco`、`recycling`、`local_drink`） |
| **Noto Color Emoji**（彩色矢量 Emoji） | `NotoColorEmoji/` | `SIL OFL 1.1` | 现代 COLRv1 彩色矢量 Emoji，无损缩放，适合新媒体海报与社交营销物料 |
| **Noto Emoji**（单色矢量符号） | `NotoEmoji/` | `SIL OFL 1.1` | 可变字重纯单色矢量 Emoji，可直接转曲填色印制于商品包装与海报 |
| **Noto Music**（国际五线谱符号） | `NotoMusic/` | `SIL OFL 1.1` | 收录完整西方五线谱、谱号与音符记号，音乐节联名与黑胶文化物料绝配 |
| **Noto Sans Egyptian Hieroglyphs**（古埃及象形文） | `NotoSansEgyptianHieroglyphs/` | `SIL OFL 1.1` | 涵盖 1,406 枚高精度古埃及圣书体象形符号的开源字库，博物馆文创、历史科普与神秘风包装装饰利器 |
| **Noto Sans Math**（国际数学公式符号） | `NotoSansMath/` | `SIL OFL 1.1` | Google Noto 家族权威数学符号字体（5,130 字形，覆盖微积分、集合、矩阵、逻辑与希腊字母），学术排版基石 |
| **Noto Sans Runic**（北欧如尼古代铭文） | `NotoSansRunic/` | `SIL OFL 1.1` | 完整覆盖 Unicode 如尼文（Runes）区块的开源古代北欧铭文字体（431 字形），奇幻游戏、精酿酒标与潮牌图腾神器 |
| **Noto Sans Symbols**（带圈序号/控制符） | `NotoSansSymbols/` | `SIL OFL 1.1` | 可变字重带圈数字序号（`①②③❶❷❸`）、技术控制符号（`⎋⌃⌀⌂`）与杂项符号，与 `Symbols 2` 前后互补 |
| **Noto Sans Symbols 2**（通用几何符号） | `NotoSansSymbols2/` | `SIL OFL 1.1` | 收录近三千枚气象、星象、箭头、盲文与机械指示符号，单色纯矢量无损缩放 |
| **Phosphor Icons**（多字重设计图标） | `PhosphorIcons/` | `MIT` | 高一致性设计系统图标库（含 `Regular`、`Bold`、`Fill`），包装信息图与 UI 首选 |
| **STIX Two Math**（国际数学公式体） | `STIXTwoMath/` | `SIL OFL 1.1` | 收录 4,600+ 数学符号与公式排版字符，科研报告与成分数据公式专用 |
| **Symbols Nerd Font**（开发终端图标） | `SymbolsNerdFont/` | `MIT`（内含 `OFL`/`MIT` 图标集） | 聚合 10,000+ 编程、Git、Powerline 与终端图标的纯符号补丁字体（含常规与等宽两套） |
| **Tabler Icons**（极简 2px 线性图标） | `TablerIcons/` | `MIT` | 收录超五千枚像素对齐 2px 线性矢量图标，电商、物流与产品功能标识极全 |
| **Weather Icons**（气象与环境图标） | `WeatherIcons/` | `SIL OFL 1.1` | 收录 200+ 晴雨雷雪、风级风向、月相与气压矢量图标，适合冷链、户外装备与气象看板 |
<!-- AUTO-GENERATED:README-TABLES:END -->

---

## 快速使用

1. **预览选字**：使用任意现代浏览器直接打开根目录下的 [`font-showcase.html`](font-showcase.html) 进行秒开离线试字与多字体同屏对比（已内联全部 **307** 款精选展字重的轻量子集与 404B 全 Unicode 缺字显形兜底字体，支持 8 大分类 × 5 大语种 × 14 项风格细分 × 开源协议四维筛选、深浅纸底切换、合规单导出与状态持久化）。
2. **自定义文案按需试字**：运行 `python build_showcase.py --serve`（或在 `file://` 双击打开时点击提示条授权读取本地项目根目录），输入任意真实包装品名即可通过 `IntersectionObserver` 按需懒加载本地 `fonts/` 原字库并实时探测缺字。
3. **维护与扩库工具**：
   - `python build_showcase.py`：从纯净模板 [`templates/showcase.template.html`](templates/showcase.template.html) 构建单文件画册并扫描国标一级 3,755 常用简体覆盖率（支持单条目子集缓存与自动回收孤儿缓存；如需强制全量重压可附加 `--rebuild-cache`）；
   - `python build_showcase.py --sync-docs` / `--check-docs`：基于注释锚点一键同步或零差异审计 `README.md` 与 `COMPLIANCE_GUIDE.md`；
   - `python build_showcase.py --inspect <字体文件或目录>`：自动探测新字体版本、可变轴、COLR 彩字表与常用字覆盖率，生成标准 `fonts-catalog.json` 候选模板。
4. **安装使用**：进入 `fonts/` 下对应分类与字体文件夹，双击 `.ttf` 或 `.otf` 文件安装到系统即可在平面设计软件中使用。
5. **合规核查**：具体商业应用细节（如商标注册、保留字体名限制、`IPA v1.0` 条款差异、COLRv1 印前处理、软件/网页嵌入及转曲规范），请完整阅读 [`COMPLIANCE_GUIDE.md`](COMPLIANCE_GUIDE.md)。

---

## 商用核心边界提示

- **允许**：用于商业广告、饮料罐等实体商品外包装大规模印刷、转曲后进行字形艺术微调、嵌入网页（Webfont）或应用程序。
- **禁止**：依据 `SIL OFL 1.1` 等协议要求，**严禁单独售卖字体软件文件本身**；若对外分发修改后的字体文件，须更换保留字体名（RFN）并遵守原许可协议（`SIL OFL 1.1` 须同协议开源、`IPA v1.0` 须遵守衍生声明与还原机制），且须随附原始许可文件。
- **注意**：将标准字库文字直接用于主商标（Logo）注册时，通常建议在转曲后进行显著的原创图形化重构。
