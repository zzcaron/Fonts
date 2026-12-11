# 公开可商用纯开源免费字体库 (Open-Source Commercial Fonts)

本项目用于收集与归档**网上公开、可合法用于商业用途的纯开源免费字体**。库内所有字体均从官方开源仓库拉取，并对其 `LICENSE` / `OFL.txt` 授权原文进行核验，**100% 采用标准开源或自由软件许可协议（涵盖 `SIL OFL 1.1`、`Apache 2.0`、`The Unlicense` 公共领域、`M+ 自由软件许可` 与 `IPA Font License v1.0`）**，坚决不混入协议模糊或闭源的“免费商用”字库，适用于商业广告、饮料罐等实体商品包装、平面印刷、新媒体物料及软件/网页嵌入等商业场景。

---

## 核心特点

- **纯开源可商用**：共收录 **61 个纯开源字体家族（102 个核心字重文件）**，主动排除企业闭源免费字库（如阿里巴巴普惠体、OPPO Sans、HarmonyOS Sans、MiSans、优设标题黑等）。
- **授权原件留档**：`fonts/` 下每个字体目录均随附从官方源码仓库同步保存的 `LICENSE` 或 `OFL.txt` 原件，便于团队设计交付与法务审计。
- **离线预览试字**：根目录提供单文件离线试字画册 [`font-showcase.html`](font-showcase.html)（内联 64 款精选展字重，支持实时中英混排试字、字号调节、瀑布列表/多栏网格切换、勾选同屏精比与关键词搜索），无需联网或安装字体即可在浏览器中直接对比预览。
- **合规实操指引**：根目录附带 [`COMPLIANCE_GUIDE.md`](COMPLIANCE_GUIDE.md)，涵盖商业广告与实体包装印刷的法务红线、多协议差异说明（含 `IPA v1.0`）、保留字体名（RFN）限制及印前检查清单。

---

## 目录结构

```text
Fonts/
├── README.md                    # 项目说明文档（共 61 家族索引）
├── COMPLIANCE_GUIDE.md          # 商业广告与实体包装开源商用字体合规手册
├── font-showcase.html           # 纯开源商用字体离线试字画册（浏览器直接打开）
├── .gitignore                   # Git 忽略配置（忽略 cache/ 临时缓存目录）
└── fonts/                       # 已归档字体文件与官方协议原件
    ├── 01-display-title/        # 01. 强冲击力展示 / 标题与西文黄金大字（19 家族）
    ├── 02-modern-sans/          # 02. 现代极简无衬线与等宽数字体（10 家族）
    ├── 03-handwriting-rounded/  # 03. 国潮 / 手写 / 圆润艺术体（17 家族）
    └── 04-serif-classic/        # 04. 经典衬线 / 复古人文与雕版书法体（15 家族）
```

---

## 收录字体一览（共 61 个字体家族）

### 01. 强冲击力展示 / 标题与西文黄金大字（`fonts/01-display-title/`，共 19 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **得意黑** (Smiley Sans) | `SmileySans/` | `SIL OFL 1.1` | 现代窄斜体，适合潮流主标题、促销大字与运动/气泡类包装 |
| **未来荧黑（简体全宽幅）** (Glow Sans SC) | `GlowSansSC/` | `SIL OFL 1.1`（字库） / `MIT`（脚本） | 几何厚重感，含 `Normal`、`Condensed` 与 `Wide` 三种字宽 |
| **源石黑体** (GenKiGothic2 TW) | `GenKiGothic/` | `SIL OFL 1.1` | 融合硬朗几何切角与膨胀力量感，适合能量/功能饮料大字 |
| **霞鹜漫黑** (LXGW Marker Gothic) | `LxgwMarkerGothic/` | `SIL OFL 1.1` | 马克笔手绘风格粗黑体，适合年轻化、动漫联名与趣味广告文案 |
| **寒蝉龙苍楷** (ChillCalligraphy) | `ChillCalligraphy/` | `SIL OFL 1.1` | 潇洒霸气的现代毛笔行楷书法体，国潮茶饮与酒饮主标必选 |
| **Anton**（西文） | `Anton/` | `SIL OFL 1.1` | 超粗无衬线窄体，适合纯英文/数字视觉点缀（如 `330ML`、`SODA`） |
| **Bebas Neue**（西文） | `BebasNeue/` | `SIL OFL 1.1` | 全大写硬核工业窄体，适合 `ZERO SUGAR` 等参数标签与英文主标 |
| **Oswald**（西文） | `Oswald/` | `SIL OFL 1.1` | 经典修长无衬线可变字重，适合罐身侧面营养标签与英文副标 |
| **Syne**（西文） | `Syne/` | `SIL OFL 1.1` | 先锋艺术宽张几何展示体，适合精酿啤酒与潮流苏打水 |
| **Righteous**（西文） | `Righteous/` | `SIL OFL 1.1` | 复古未来派圆润几何，适合夜店、派对与气泡水英文标语 |
| **Russo One**（西文） | `RussoOne/` | `SIL OFL 1.1` | 硬派力量感粗黑，适合运动饮料、电解质水英文大标题 |
| **马善政毛笔楷书** (Ma Shan Zheng) | `MaShanZheng/` | `SIL OFL 1.1` | 浑厚大气现代毛笔楷书，适合国风主题大标与餐饮酒饮招牌 |
| **钟齐志莽行书** (Zhi Mang Xing) | `ZhiMangXing/` | `SIL OFL 1.1` | 笔锋刚健灵动的手写行书，适合茶饮、文创海报与主题题字 |
| **钟齐流江毛草** (Liu Jian Mao Cao) | `LiuJianMaoCao/` | `SIL OFL 1.1` | 飞白狂放的毛笔草书，适合强国潮冲击力主视觉与江湖风格标题 |
| **站酷庆科黄油体** (ZCOOL QingKe HuangYou) | `ZCOOLQingKeHuangYou/` | `SIL OFL 1.1` | 线条硬朗带微圆角的窄结构几何展示体（Google Fonts 官方 OFL 收录） |
| **Bangers**（西文） | `Bangers/` | `SIL OFL 1.1` | 经典美式漫画爆炸感斜体大字，适合潮饮联名与动感促销标语 |
| **Luckiest Guy**（西文） | `LuckiestGuy/` | `Apache 2.0` | 饱满手绘广告牌风格全大写粗体，适合果汁汽水与趣味海报 |
| **Monoton**（西文） | `Monoton/` | `SIL OFL 1.1` | 平行霓虹灯管条纹装饰体，适合派对、夜场特调与音乐节物料 |
| **Black Ops One**（西文） | `BlackOpsOne/` | `SIL OFL 1.1` | 重工业模板镂空切角字体，适合功能饮料、能量罐与硬核标签 |

### 02. 现代极简无衬线与等宽数字体（`fonts/02-modern-sans/`，共 10 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **思源黑体 CN** (Source Han Sans CN) | `SourceHanSansCN/` | `SIL OFL 1.1` | 大陆国标简体规范，零缺字风险，适合配料表正文与极简大标题 |
| **更纱黑体 UI SC** (Sarasa UI SC) | `SarasaGothicSC/` | `SIL OFL 1.1` | 中英数字混排工整，适合成分参数表与科技风包装排版 |
| **霞鹜新晰黑** (LXGW Neo XiHei) | `LxgwNeoXiHei/` | `IPA Font License v1.0` | 清爽柔和的人文无衬线黑体，适合极简纯茶与苏打水正文及副标 |
| **源样黑体** (GenYoGothic2 TW) | `GenYoGothic/` | `SIL OFL 1.1` | 带传统印刷喇叭口微调的黑体，兼顾清晰度与温和复古味 |
| **Montserrat**（西文） | `Montserrat/` | `SIL OFL 1.1` | 全球极简商业包装常用几何无衬线西文，搭配中文黑体极协调 |
| **朱古力黑体** (Chocolate Classical Sans) | `ChocolateClassicalSans/` | `SIL OFL 1.1` | 传承传统印刷骨架的人文黑体，正文与导视排版温润清晰 |
| **Maple Mono CN**（中英等宽） | `MapleMonoCN/` | `SIL OFL 1.1` | 中英文 2:1 严格对齐的圆角等宽体，适合成分参数表与科技风排版 |
| **Inter**（西文） | `Inter/` | `SIL OFL 1.1` | 极简 UI 与数字识别度标杆级无衬线体，适合小字号英文与参数 |
| **Space Grotesk**（西文） | `SpaceGrotesk/` | `SIL OFL 1.1` | 带独特切角的几何科技无衬线西文，适合新消费与现代极简品牌 |
| **JetBrains Mono**（西文等宽） | `JetBrainsMono/` | `SIL OFL 1.1` | 字高拉高、字符区分度极高的工业等宽体，适合条码与配料数字 |

### 03. 国潮 / 手写 / 圆润艺术体（`fonts/03-handwriting-rounded/`，共 17 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **霞鹜文楷** (LXGW WenKai) | `LxgwWenKai/` | `SIL OFL 1.1` | 兼顾楷书笔意与现代识别度，新中式茶饮、文创与温润文案首选 |
| **霞鹜臻楷** (LXGW ZhenKai) | `LxgwZhenKai/` | `SIL OFL 1.1` | 比文楷更粗厚有力，适合中式茶饮罐身核心品名大标题 |
| **寒蝉半圆体** (ChillRoundM) | `ChillRound/` | `SIL OFL 1.1` | 补全简体字库，边角圆润软萌，适合鲜果乳饮与风味苏打 |
| **寒蝉圆黑体** (ChillRoundGothic) | `ChillRoundGothic/` | `SIL OFL 1.1` | 大陆简体全兼容的圆角黑体家族，字重丰富，果汁软饮佳选 |
| **源泉圆体** (GenSenRounded2 TW) | `GenSenRounded/` | `SIL OFL 1.1` | 字重饱满 Q 弹，适合吸睛大字（偏繁/日字形标准，冷僻简体需核对） |
| **寒蝉拙楷** (ChillZhuoKai) | `ChillZhuoKai/` | `SIL OFL 1.1` | 质朴拙趣的毛笔楷书，适合手冲风味、果醋、山野纯茶标签 |
| **小赖字体** (Xiaolai) | `Xiaolai/` | `SIL OFL 1.1` | 基于濑户字体补齐简体的温馨可爱手写体，果茶、酸奶与轻饮热门 |
| **清松手写体** (JasonHandwriting) | `JasonHandwriting/` | `SIL OFL 1.1` | 真实原子笔手写感（实测 1号简体覆盖全，2号缺简体“气”字） |
| **俐方体 11 号** (Cubic 11) | `Cubic11/` | 自由软件商用许可（M+ 自由许可） | 11x11 点阵像素字体，适合游戏联名罐、电竞能量饮料与复古专题 |
| **Titan One**（西文） | `TitanOne/` | `SIL OFL 1.1` | 胖圆卡通大字，适合果汁气泡水与维C饮品的英文品名或甜度标示 |
| **Permanent Marker**（西文） | `PermanentMarker/` | `Apache License 2.0` | 街头粗马克笔手写体，适合涂鸦风、滑板潮饮与个性联名广告 |
| **粉圆体** (jf open huninn) | `OpenHuninn/` | `SIL OFL 1.1` | 基于 Kosugi Maru 优化的甜美日常圆体（偏繁体基准，冷僻简体需核对） |
| **站酷快乐体** (ZCOOL KuaiLe) | `ZCOOLKuaiLe/` | `SIL OFL 1.1` | 轻松活泼的手绘卡通圆体（Google Fonts 官方 OFL 收录） |
| **站酷小薇 LOGO 体** (ZCOOL XiaoWei) | `ZCOOLXiaoWei/` | `SIL OFL 1.1` | 兼具手写温度与微衬线收尾的精致艺术体（Google Fonts 官方 OFL 收录） |
| **Lobster**（西文） | `Lobster/` | `SIL OFL 1.1` | 经典粗圆复古连笔草书展示体，适合甜品、复古汽水英文主标 |
| **Pacifico**（西文） | `Pacifico/` | `SIL OFL 1.1` | 冲浪文化手写毛刷连笔体，适合阳光果饮与夏日海滩风联名 |
| **Press Start 2P**（西文） | `PressStart2P/` | `SIL OFL 1.1` | 经典 8-bit 复古街机点阵像素西文，适合搭配俐方体 11 号使用 |

### 04. 经典衬线 / 复古人文与雕版书法体（`fonts/04-serif-classic/`，共 15 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **思源宋体 CN** (Source Han Serif CN) | `SourceHanSerifCN/` | `SIL OFL 1.1` | 大陆规范字形，典雅稳重，适合高端黑咖、精酿包装与文化感正文 |
| **寒蝉正楷** (ChillKai) | `Chillkai/` | `SIL OFL 1.1` | 传统毛笔楷书风骨，适合传统礼盒、米酒、凉茶与国风品牌题字 |
| **寒蝉锦书宋** (ChillJinshuSong) | `ChillJinshuSong/` | `SIL OFL 1.1` | 融合瘦金体骨架与宋体的清峻字形，雅致花茶与东方美学包装首选 |
| **寒蝉活字仿宋** (ChillMovableType) | `ChillMovableType/` | `SIL OFL 1.1` | 古典活字印刷气息（含瘦高窄粗版），冷萃咖啡罐与复古瓶标佳选 |
| **源流明体** (GenRyuMin2 TW) | `GenRyuMin/` | `SIL OFL 1.1` | 比例修长、横笔收细，具有民国/昭和复古铅字书卷气息 |
| **源云明体** (GenWanMin2 TW) | `GenWanMin/` | `SIL OFL 1.1` | 笔画交接处带墨水微晕圆润感，模拟老式铅字印刷温暖怀旧风 |
| **源样明体** (GenYoMin2 TW) | `GenYoMin/` | `SIL OFL 1.1` | 传统铅字印刷体骨架明体，适合怀旧包装上的品牌溯源故事与风味卡 |
| **汇文明朝体 Plus** (HuiwenMincho) | `HuiwenMincho/` | `The Unlicense`（公共领域） | 还原五六十年代旧铅印质感，无限制公共领域开源，怀旧风爆款 |
| **朱雀仿宋** (Zhuque Fangsong) | `ZhuqueFangsong/` | `SIL OFL 1.1` | 雕版仿宋美感（技术预览版 `v0.212`，正式印刷前请核对生僻字） |
| **Playfair Display**（西文） | `PlayfairDisplay/` | `SIL OFL 1.1` | 优雅高对比度现代衬线，精品冷萃与法式气泡水英文大字标配 |
| **Cinzel**（西文） | `Cinzel/` | `SIL OFL 1.1` | 古罗马碑铭大写衬线，适合精酿啤酒与高端礼盒英文视觉 |
| **Abril Fatface**（西文） | `AbrilFatface/` | `SIL OFL 1.1` | 超粗球形衬线广告体，强视觉存在感，适合欧美复古风饮品海报 |
| **霞鹜新致宋 Plus** (LXGW Neo ZhiSong Plus) | `LxgwNeoZhiSong/` | `IPA Font License v1.0` | 清秀温和的人文现代宋体，适合茶饮故事、文化长文与雅致副标 |
| **仙人掌经典宋体** (Cactus Classical Serif) | `CactusClassicalSerif/` | `SIL OFL 1.1` | 融合古典雕版韵味与现代平衡感的高颜值宋体，适合国风礼盒 |
| **DM Serif Display**（西文） | `DMSerifDisplay/` | `SIL OFL 1.1` | 高对比度优雅杂志风展示衬线，适合冷萃咖啡与精酿酒标英文 |

---

## 快速使用

1. **预览选字**：使用任意现代浏览器直接打开根目录下的 [`font-showcase.html`](font-showcase.html) 进行高密度离线试字与多字体同屏对比（内联 64 款精选展字重，无需启动服务器）。
2. **安装使用**：进入 `fonts/` 下对应分类与字体文件夹，双击 `.ttf` 或 `.otf` 文件安装到系统即可在平面设计软件中使用。
3. **合规核查**：具体商业应用细节（如商标注册、保留字体名限制、`IPA v1.0` 条款差异、软件/网页嵌入及印前转曲规范），请完整阅读 [`COMPLIANCE_GUIDE.md`](COMPLIANCE_GUIDE.md)。

---

## 商用核心边界提示

- **允许**：用于商业广告、饮料罐等实体商品外包装大规模印刷、转曲后进行字形艺术微调、嵌入网页（Webfont）或应用程序。
- **禁止**：依据 `SIL OFL 1.1` 等协议要求，**严禁单独售卖字体软件文件本身**；若对外分发修改后的字体文件，须更换保留字体名（RFN）并遵守原许可协议（`SIL OFL 1.1` 须同协议开源、`IPA v1.0` 须遵守衍生声明与还原机制），且须随附原始许可文件。
- **注意**：将标准字库文字直接用于主商标（Logo）注册时，通常建议在转曲后进行显著的原创图形化重构。
