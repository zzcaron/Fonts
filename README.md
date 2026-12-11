# 公开可商用纯开源免费字体库 (Open-Source Commercial Fonts)

本项目用于收集与归档**网上公开、可合法用于商业用途的纯开源免费字体**。库内所有字体均从官方开源仓库拉取，并对其 `LICENSE` / `OFL.txt` 授权原文进行核验，**100% 采用标准开源或自由软件许可协议（涵盖 `SIL OFL 1.1`、`Apache 2.0`、`The Unlicense` 公共领域、`M+ 自由软件许可` 与 `IPA Font License v1.0`）**，坚决不混入协议模糊或闭源的“免费商用”字库，适用于商业广告、饮料罐等实体商品包装、平面印刷、新媒体物料及软件/网页嵌入等商业场景。

---

## 核心特点

- **纯开源可商用**：共收录 **132 个纯开源字体家族（226 个核心字重与风格文件）**，主动排除企业闭源免费字库（如阿里巴巴普惠体、OPPO Sans、HarmonyOS Sans、MiSans、优设标题黑等）。
- **全风格与多语种全覆盖**：涵盖高冲击展示黑体、极细与常规极简黑体/宋体、书法与手写圆体、**中外糖果气泡卡通与漫画字体**、经典正文与粗衬线、优雅花体、哥特体、Art Deco/西部木刻/70 年代复古体、数码管、多尺寸中文点阵像素、数字战国古篆、**十万字生僻字兜底与古籍规范字库**、**韩系/日系跨境字体**，以及**矢量图标、彩色 COLRv1 Emoji 与国际数学公式字体**。
- **授权原件留档**：`fonts/` 下每个字体目录均随附从官方源码仓库同步保存的 `LICENSE` 或 `OFL.txt` 原件，便于团队设计交付与法务审计。
- **离线预览试字**：根目录提供试字画册 [`font-showcase.html`](font-showcase.html)（直连本地 `fonts/` 下的完整字库，覆盖全库 **132 个家族共 146 款精选展字重**，支持按风格分类 + 语种体系双重筛选、实时中英日韩混排与公式/Emoji 试字、字号调节、瀑布列表/多栏网格切换、勾选同屏精比、关键词搜索及文件夹路径一键复制）。
- **合规实操指引**：根目录附带 [`COMPLIANCE_GUIDE.md`](COMPLIANCE_GUIDE.md)，涵盖商业广告与实体包装印刷的法务红线、多协议差异说明（含 `IPA v1.0`）、保留字体名（RFN）限制及印前检查清单。

---

## 目录结构

```text
Fonts/
├── README.md                    # 项目说明文档（共 132 家族索引）
├── COMPLIANCE_GUIDE.md          # 商业广告与实体包装开源商用字体合规手册
├── font-showcase.html           # 纯开源商用字体对比画册（本地浏览器直接打开）
├── .gitignore                   # Git 忽略配置（忽略 cache/ 临时缓存目录）
└── fonts/                       # 已归档字体文件与官方协议原件
    ├── 01-display-title/        # 01. 强冲击力展示 / 标题、西文复古哥特、科幻数码、卡通与韩日展示（46 家族）
    ├── 02-modern-sans/          # 02. 现代极简无衬线（含十万字兜底/韩系UI）与等宽数字体（15 家族）
    ├── 03-handwriting-rounded/  # 03. 国潮 / 手写 / 卡通萌系 / 花体 / 古籍楷书 / 韩系圆体与像素点阵（39 家族）
    ├── 04-serif-classic/        # 04. 经典衬线 / 粗衬线 / 复古人文、古籍明朝与传统书法篆刻（27 家族）
    └── 05-icons-symbols/        # 05. 开源矢量图标、彩色 Emoji 与国际数学公式字体（5 家族）
```

---

## 收录字体一览（共 132 个字体家族）

### 01. 强冲击力展示 / 标题、西文复古哥特、科幻数码、卡通与韩日展示（`fonts/01-display-title/`，共 46 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **得意黑** (Smiley Sans) | `SmileySans/` | `SIL OFL 1.1` | 现代窄斜体，适合潮流主标题、促销大字与运动/气泡类包装 |
| **未来荧黑（简体全宽幅）** (Glow Sans SC) | `GlowSansSC/` | `SIL OFL 1.1`（字库） / `MIT`（脚本） | 几何厚重感，含 `Normal`、`Condensed` 与 `Wide` 三种字宽 |
| **源石黑体** (GenKiGothic2 TW) | `GenKiGothic/` | `SIL OFL 1.1` | 融合硬朗几何切角与膨胀力量感，适合能量/功能饮料大字 |
| **霞鹜漫黑** (LXGW Marker Gothic) | `LxgwMarkerGothic/` | `SIL OFL 1.1` | 马克笔手绘风格粗黑体，适合年轻化、动漫联名与趣味广告文案 |
| **寒蝉龙苍楷** (ChillCalligraphy) | `ChillCalligraphy/` | `SIL OFL 1.1` | 潇洒霸气的现代毛笔行楷书法体，国潮茶饮与酒饮主标必选 |
| **寒蝉德黑体** (ChillDINGothic) | `ChillDIN/` | `SIL OFL 1.1` | 融合德国工业标准 DIN 与思源黑体，工业/运动/硬核参数标 |
| **寒蝉宽黑体（带隶意）** (Chill K Sans) | `ChillKSans/` | `SIL OFL 1.1` | 在未来荧黑基础上融入汉隶笔意与避让结构，兼顾古韵与现代张力 |
| **寒蝉探黑** (ChillTanHei) | `ChillTanHei/` | `SIL OFL 1.1` | 含 `Organic` 与 `Inorganic` 有机/无机/宽窄多形态的探索性中文美术黑 |
| **Dela Gothic One**（日系极重黑） | `DelaGothicOne/` | `SIL OFL 1.1` | 视觉压迫感极强的超粗平头日系黑体（常见汉字 `73/105`），抹茶/梅酒爆品海报 |
| **马善政毛笔楷书** (Ma Shan Zheng) | `MaShanZheng/` | `SIL OFL 1.1` | 浑厚大气现代毛笔楷书，适合国风主题大标与餐饮酒饮招牌 |
| **钟齐志莽行书** (Zhi Mang Xing) | `ZhiMangXing/` | `SIL OFL 1.1` | 笔锋刚健灵动的手写行书，适合茶饮、文创海报与主题题字 |
| **钟齐流江毛草** (Liu Jian Mao Cao) | `LiuJianMaoCao/` | `SIL OFL 1.1` | 飞白狂放的毛笔草书，适合强国潮冲击力主视觉与江湖风格标题 |
| **站酷庆科黄油体** (ZCOOL QingKe HuangYou) | `ZCOOLQingKeHuangYou/` | `SIL OFL 1.1` | 线条硬朗带微圆角的窄结构几何展示体（Google Fonts 官方 OFL 收录） |
| **Anton**（西文） | `Anton/` | `SIL OFL 1.1` | 超粗无衬线窄体，适合纯英文/数字视觉点缀（如 `330ML`、`SODA`） |
| **Bebas Neue**（西文） | `BebasNeue/` | `SIL OFL 1.1` | 全大写硬核工业窄体，适合 `ZERO SUGAR` 等参数标签与英文主标 |
| **Oswald**（西文） | `Oswald/` | `SIL OFL 1.1` | 经典修长无衬线可变字重，适合罐身侧面营养标签与英文副标 |
| **Syne**（西文） | `Syne/` | `SIL OFL 1.1` | 先锋艺术宽张几何展示体，适合精酿啤酒与潮流苏打水 |
| **Righteous**（西文） | `Righteous/` | `SIL OFL 1.1` | 复古未来派圆润几何，适合夜店、派对与气泡水英文标语 |
| **Russo One**（西文） | `RussoOne/` | `SIL OFL 1.1` | 硬派力量感粗黑，适合运动饮料、电解质水英文大标题 |
| **Bangers**（西文） | `Bangers/` | `SIL OFL 1.1` | 经典美式漫画爆炸感斜体大字，适合潮饮联名与动感促销标语 |
| **Luckiest Guy**（西文） | `LuckiestGuy/` | `Apache 2.0` | 饱满手绘广告牌风格全大写粗体，适合果汁汽水与趣味海报 |
| **Monoton**（西文） | `Monoton/` | `SIL OFL 1.1` | 平行霓虹灯管条纹装饰体，适合派对、夜场特调与音乐节物料 |
| **Black Ops One**（西文） | `BlackOpsOne/` | `SIL OFL 1.1` | 重工业模板镂空切角字体，适合功能饮料、能量罐与硬核标签 |
| **Alfa Slab One**（西文粗衬线） | `AlfaSlabOne/` | `SIL OFL 1.1` | 极度厚重的块状广告粗衬线，适合美式精酿、烘焙咖啡与复古主标 |
| **UnifrakturMaguntia**（西文哥特） | `UnifrakturMaguntia/` | `SIL OFL 1.1` | 古典德式黑体字（Fraktur），黑啤、修道院精酿与暗黑酒标经典 |
| **Pirata One**（西文哥特） | `PirataOne/` | `SIL OFL 1.1` | 现代改良锐利哥特体，易读性佳，适合 IPA 啤酒与潮流联名 |
| **Fraunces**（西文 70 年代复古） | `Fraunces/` | `SIL OFL 1.1` | 软萌圆头复古衬线可变体（含正斜体），风靡新消费与精酿设计 |
| **Shrikhand**（西文 70 年代波浪） | `Shrikhand/` | `SIL OFL 1.1` | 浓郁七十年代波普摇滚风饱满斜体，适合复古汽水与音乐节联名 |
| **Fredericka the Great**（西文粉笔） | `FrederickatheGreat/` | `SIL OFL 1.1` | 粉笔素描手绘做旧纹理衬线体，适合咖啡黑板海报与手工牛皮纸包装 |
| **Orbitron**（西文科幻） | `Orbitron/` | `SIL OFL 1.1` | 几何未来科幻展示可变体，适合电竞能量饮料与太空主题联名 |
| **Teko**（西文运动） | `Teko/` | `SIL OFL 1.1` | 高耸方正的工业赛事号码窄体（可变字重），适合运动/容量参数标 |
| **DSEG**（7段/14段数码管） | `DSEG/` | `SIL OFL 1.1` | 真实电子表液晶数码管字体（含 7 段与 14 段数字字母），赛博与日期标 |
| **Poiret One**（西文 Art Deco） | `PoiretOne/` | `SIL OFL 1.1` | 二十世纪装饰艺术几何细线体，适合杜松子酒、香槟与轻奢饮品 |
| **Cinzel Decorative**（西文花饰） | `CinzelDecorative/` | `SIL OFL 1.1` | 古罗马铭文配卷草花饰展示体，适合节日礼盒、威士忌与精品咖啡 |
| **Rye**（西文西部木刻） | `Rye/` | `SIL OFL 1.1` | 浓郁美式西部木刻雕刻衬线，适合精酿酒馆与复古零食英文 |
| **Bungee**（西文城市招牌） | `Bungee/` | `SIL OFL 1.1` | 街头立体灯箱看板风格全大写体（支持竖排），潮饮与户外大牌绝佳 |
| **Syncopate**（西文极宽科幻） | `Syncopate/` | `Apache 2.0` | 水平极度宽张的未来无衬线全大写体，能量饮料罐身环绕英文首选 |
| **Reggae One**（日系锐角狂放体） | `ReggaeOne/` | `SIL OFL 1.1` | 锋利三角切角日系黑体，适合热血动漫联名、能量特调与夏日冰饮 |
| **RocknRoll One**（日系摇滚圆黑） | `RocknRollOne/` | `SIL OFL 1.1` | 厚重圆润的日系流行展示黑体，适合果啤、音乐节与年轻潮流物料 |
| **Black Han Sans**（韩系超粗标题） | `BlackHanSans/` | `SIL OFL 1.1` | 视觉冲击力极强的韩系极粗标题体，韩式气泡酒与跨境爆款海报常用 |
| **寒蝉团圆体** (ChillReunion) | `ChillReunion/` | `SIL OFL 1.1` | 得意黑 3° 微倾二创版（含 `Round` 与 `Sans`），圆润饱满潮流大标 |
| **Train One**（日系双线空心卡通） | `TrainOne/` | `SIL OFL 1.1` | 复古铁道铭牌启发双线空心立体字体（带汉字支持），漫画海报首选 |
| **Modak**（西文果冻粗卡通） | `Modak/` | `SIL OFL 1.1` | 极度膨胀棉花糖/果冻感卡通大字，适合果汁软糖与趣味联名主标 |
| **Rubik Bubbles**（西文气泡体） | `RubikBubbles/` | `SIL OFL 1.1` | 带有液体气泡水滴吹胀轮廓的卡通字体，气泡水与冷饮视觉绝佳 |
| **Carter One**（西文弹力卡通） | `CarterOne/` | `SIL OFL 1.1` | 饱满微斜、富有弹力的手绘卡通粗体，休闲零食与饮品英文标题 |
| **Boogaloo**（西文美漫复古） | `Boogaloo/` | `SIL OFL 1.1` | 欢快美式卡通海报手写展示粗体，适合联名活动与促销主题标语 |

### 02. 现代极简无衬线（含十万字兜底/韩系UI）与等宽数字体（`fonts/02-modern-sans/`，共 15 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **思源黑体 CN** (Source Han Sans CN) | `SourceHanSansCN/` | `SIL OFL 1.1` | 覆盖 `ExtraLight`、`Light`、`Regular` 至 `Heavy` 全字重，极简留白与配料表基石 |
| **更纱黑体 UI SC** (Sarasa UI SC) | `SarasaGothicSC/` | `SIL OFL 1.1` | 中英数字混排工整，适合成分参数表与科技风包装排版 |
| **霞鹜新晰黑** (LXGW Neo XiHei) | `LxgwNeoXiHei/` | `IPA Font License v1.0` | 清爽柔和的人文无衬线黑体，适合极简纯茶与苏打水正文及副标 |
| **源样黑体** (GenYoGothic2 TW) | `GenYoGothic/` | `SIL OFL 1.1` | 带传统印刷喇叭口微调的黑体，兼顾清晰度与温和复古味 |
| **朱古力黑体** (Chocolate Classical Sans) | `ChocolateClassicalSans/` | `SIL OFL 1.1` | 传承传统印刷骨架的人文黑体，正文与导视排版温润清晰 |
| **Maple Mono CN**（中英等宽） | `MapleMonoCN/` | `SIL OFL 1.1` | 中英文 2:1 严格对齐的圆角等宽体，适合成分参数表与科技风排版 |
| **Montserrat**（西文） | `Montserrat/` | `SIL OFL 1.1` | 全球极简商业包装常用几何无衬线西文，搭配中文黑体极协调 |
| **Inter**（西文） | `Inter/` | `SIL OFL 1.1` | 极简 UI 与数字识别度标杆级无衬线体，适合小字号英文与参数 |
| **Space Grotesk**（西文） | `SpaceGrotesk/` | `SIL OFL 1.1` | 带独特切角的几何科技无衬线西文，适合新消费与现代极简品牌 |
| **JetBrains Mono**（西文等宽） | `JetBrainsMono/` | `SIL OFL 1.1` | 含 `Regular`、`Bold` 与 `Italic`、`BoldItalic`，适合条码与配料数字 |
| **Share Tech Mono**（西文科技等宽） | `ShareTechMono/` | `SIL OFL 1.1` | 硬朗切角的实验室终端风格等宽体，适合机能风技术规格参数 |
| **遍黑体 P1+P2** (Plangothic) | `Plangothic/` | `SIL OFL 1.1` | 覆盖 CJK 基本区生僻字与扩展 A 至 I 区超十万字，专治人名/古茶名缺字 |
| **Open Sans**（西文人文无衬线） | `OpenSans/` | `SIL OFL 1.1` | 全球通用人文无衬线（宽窄/字重双轴可变+斜体），欧美包装正文首选 |
| **Archivo Narrow**（西文极窄正文） | `ArchivoNarrow/` | `SIL OFL 1.1` | 高密度极窄无衬线（含正斜体），适合窄栏配料表与营养标签英文 |
| **Pretendard**（韩系现代 UI 黑体） | `Pretendard/` | `SIL OFL 1.1` | 韩文与拉丁协调度极高的国民级开源黑体，韩系极简饮品与美妆标配 |

### 03. 国潮 / 手写 / 卡通萌系 / 花体 / 古籍楷书 / 韩系圆体与像素点阵（`fonts/03-handwriting-rounded/`，共 39 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **霞鹜文楷** (LXGW WenKai) | `LxgwWenKai/` | `SIL OFL 1.1` | 含 `Light`、`Regular`、`Medium`，新中式茶饮、文创与温润文案首选 |
| **霞鹜臻楷** (LXGW ZhenKai) | `LxgwZhenKai/` | `SIL OFL 1.1` | 比文楷更粗厚有力，适合中式茶饮罐身核心品名大标题 |
| **寒蝉半圆体** (ChillRoundM) | `ChillRound/` | `SIL OFL 1.1` | 补全简体字库，边角圆润软萌，适合鲜果乳饮与风味苏打 |
| **寒蝉圆黑体** (ChillRoundGothic) | `ChillRoundGothic/` | `SIL OFL 1.1` | 大陆简体全兼容的圆角黑体家族，字重丰富，果汁软饮佳选 |
| **源泉圆体** (GenSenRounded2 TW) | `GenSenRounded/` | `SIL OFL 1.1` | 字重饱满 Q 弹，适合吸睛大字（偏繁/日字形标准，冷僻简体需核对） |
| **寒蝉拙楷** (ChillZhuoKai) | `ChillZhuoKai/` | `SIL OFL 1.1` | 质朴拙趣的毛笔楷书，适合手冲风味、果醋、山野纯茶标签 |
| **小赖字体** (Xiaolai) | `Xiaolai/` | `SIL OFL 1.1` | 基于濑户字体补齐简体的温馨可爱手写体，果茶、酸奶与轻饮热门 |
| **悠哉字体** (Yozai) | `Yozai/` | `SIL OFL 1.1` | 含 `Light`、`Regular`、`Medium`（简体 `105/105`），温柔软萌手写体 |
| **黑糖话梅体** (BlackSugarPlumCandy) | `BlackSugarPlumCandy/` | `SIL OFL 1.1` | 超粗胖卡通萌系手写体（简体 `105/105`），果汁软糖与儿童饮品首选 |
| **清松手写体** (JasonHandwriting) | `JasonHandwriting/` | `SIL OFL 1.1` | 真实原子笔手写感（实测 1 号简体覆盖全，2 号缺简体“气”字） |
| **粉圆体** (jf open huninn) | `OpenHuninn/` | `SIL OFL 1.1` | 基于 Kosugi Maru 优化的甜美日常圆体（偏繁体基准，冷僻简体需核对） |
| **站酷快乐体** (ZCOOL KuaiLe) | `ZCOOLKuaiLe/` | `SIL OFL 1.1` | 轻松活泼的手绘卡通圆体（Google Fonts 官方 OFL 收录） |
| **站酷小薇 LOGO 体** (ZCOOL XiaoWei) | `ZCOOLXiaoWei/` | `SIL OFL 1.1` | 兼具手写温度与微衬线收尾的精致艺术体（Google Fonts 官方 OFL 收录） |
| **俐方体 11 号** (Cubic 11) | `Cubic11/` | M+ 自由软件许可 | `11x11` 点阵像素字体，适合游戏联名罐、电竞能量饮料与复古专题 |
| **寒蝉点阵体** (ChillBitmap) | `ChillBitmap/` | `SIL OFL 1.1` | 含 `7px` 与 `16px` 双规格（简体 `105/105`），复古屏幕与游戏联名佳选 |
| **缝合像素字体** (Fusion Pixel) | `FusionPixel/` | `SIL OFL 1.1` | `12px` 简体专版（含比例版与等宽版），高清晰度中文复古像素排版神器 |
| **Hachi Maru Pop**（日系少女手写） | `HachiMaruPop/` | `SIL OFL 1.1` | 甜美丸圆日系手写体（常见汉字 `71/105`），日式甜点与气泡饮绝佳 |
| **M PLUS Rounded 1c**（日系丸文字） | `MPLUSRounded1c/` | `SIL OFL 1.1` | 从 `Thin` 到 `Black` 全字重覆盖的经典日系圆体，极简到可爱皆宜 |
| **Titan One**（西文） | `TitanOne/` | `SIL OFL 1.1` | 胖圆卡通大字，非常适合果汁气泡水与维C饮品的英文品名 |
| **Permanent Marker**（西文） | `PermanentMarker/` | `Apache 2.0` | 街头粗马克笔手写体，涂鸦风、滑板潮饮与个性联名广告 |
| **Lobster**（西文） | `Lobster/` | `SIL OFL 1.1` | 经典粗圆复古连笔草书展示体，甜品、复古汽水英文主标 |
| **Pacifico**（西文） | `Pacifico/` | `SIL OFL 1.1` | 冲浪文化手写毛刷连笔体，阳光果饮与夏日海滩风联名 |
| **Press Start 2P**（西文） | `PressStart2P/` | `SIL OFL 1.1` | 经典 8-bit 复古街机点阵像素西文，适合搭配中文点阵像素使用 |
| **Great Vibes**（西文优雅花体） | `GreatVibes/` | `SIL OFL 1.1` | 华丽流畅的古典铜板连笔花体，适合香槟、花茶与礼盒英文题词 |
| **Dancing Script**（西文灵动花体） | `DancingScript/` | `SIL OFL 1.1` | 富有亲和力的可变字重现代手写花体，适合甜品与风味标签 |
| **Sacramento**（西文极简花体） | `Sacramento/` | `SIL OFL 1.1` | 均匀修长的单线复古手写签名体，植物系与轻奢包装气质突出 |
| **Caveat**（西文日常手写） | `Caveat/` | `SIL OFL 1.1` | 自然随性的手写笔记可变字体，适合风味批注与手写推荐语 |
| **彭蠡文楷** (Pengli WenKai) | `Pengli/` | `SIL OFL 1.1` | 依据《古籍印刷通用字规范字形表》收字调形，适合古籍典藏与传承茶礼 |
| **Jua**（韩系卡通圆体） | `Jua/` | `SIL OFL 1.1` | 圆润憨态的韩系手写毛刷体，适合韩风果茶、酸奶与软糖零食包装 |
| **马路口圆体 SC** (Maruko Gothic SC) | `MarukoGothic/` | `SIL OFL 1.1` | 基于 Zen Maru Gothic 补全简体三万余字，Q 弹清秀，果茶乳饮佳选 |
| **苦累蛙圆体** (Kurewa Gothic) | `KurewaGothic/` | `SIL OFL 1.1` | 带俏皮弯钩笔意的萌系圆体（常用简体全覆盖），手帐与零食包装常用 |
| **何某手写体** (NaniFont) | `NaniFont/` | `SIL OFL 1.1` | 稚拙童趣感手写卡通体（`24,000+` 字，简体全覆盖），儿童饮品与甜品绝佳 |
| **Cherry Bomb One**（日系气泡卡通） | `CherryBombOne/` | `SIL OFL 1.1` | 超圆胖蓬松的日系气泡卡通（含假名与拉丁，不含汉字），日式副标点缀 |
| **Mochiy Pop One**（年糕团子 POP） | `MochiyPopOne/` | `SIL OFL 1.1` | 软糯团子感日系手写 POP 卡通体（`14,000+` 字形），超市促销与萌系奶茶首选 |
| **Potta One**（胖刷 POP 卡通） | `PottaOne/` | `SIL OFL 1.1` | 饱满粗刷弹力 POP 卡通体（含汉字支持），适合趣味餐饮与饮品宣传 |
| **Fredoka**（西文糖果圆体） | `Fredoka/` | `SIL OFL 1.1` | 圆滚滚糖果卡通双轴可变体（宽窄/粗细），果汁维C等快消爆款英文 |
| **Chewy**（西文 Q 弹手写） | `Chewy/` | `Apache 2.0` | 俏皮跳跃的糖果手写展示体，儿童果饮与卡通联名包装绝配 |
| **Bubblegum Sans**（西文泡泡糖） | `BubblegumSans/` | `SIL OFL 1.1` | 欢快泡泡糖手绘卡通无衬线，适合儿童乳饮与漫画对话英文 |
| **Comic Neue**（西文漫画对白） | `ComicNeue/` | `SIL OFL 1.1` | 经典 Comic Sans 的现代开源重制版（正/粗/斜四字重），漫画分镜标配 |

### 04. 经典衬线 / 粗衬线 / 复古人文、古籍明朝与传统书法篆刻（`fonts/04-serif-classic/`，共 27 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **思源宋体 CN** (Source Han Serif CN) | `SourceHanSerifCN/` | `SIL OFL 1.1` | 覆盖 `ExtraLight`、`Light`、`Regular` 至 `Heavy` 全字重，极简与高端包装通吃 |
| **寒蝉正楷** (ChillKai) | `Chillkai/` | `SIL OFL 1.1` | 传统毛笔楷书风骨，适合传统礼盒、米酒、凉茶与国风品牌题字 |
| **寒蝉锦书宋** (ChillJinshuSong) | `ChillJinshuSong/` | `SIL OFL 1.1` | 融合瘦金体骨架与宋体的清峻字形，雅致花茶与东方美学包装首选 |
| **寒蝉活字仿宋** (ChillMovableType) | `ChillMovableType/` | `SIL OFL 1.1` | 古典活字印刷气息（含瘦高窄粗版），冷萃咖啡罐与复古瓶标佳选 |
| **寒蝉端黑宋** (ChillDuanHeiSong) | `ChillDuanHeiSong/` | `SIL OFL 1.1` | 融合黑体粗壮骨架与宋体优雅饰角，比黑体雅致、比宋体硬朗 |
| **敬峰中山王篆** (JFZSKSealScript) | `JFZSKSealScript/` | `SIL OFL 1.1` | 纯开源数字战国古篆（常用汉字 `91/105`），适合传统名茶、酒饮印章 |
| **霞鹜新致宋 Plus** (LXGW Neo ZhiSong Plus) | `LxgwNeoZhiSong/` | `IPA Font License v1.0` | 清秀温和的人文现代宋体，适合茶饮故事、文化长文与雅致副标 |
| **霞鹜铭心宋** (LXGW Heart Serif) | `LxgwHeartSerif/` | `IPA Font License v1.0` | 衍生自日本心明朝体（`105/105` 全覆盖），衬线端头圆润、复古文艺感强 |
| **仙人掌经典宋体** (Cactus Classical Serif) | `CactusClassicalSerif/` | `SIL OFL 1.1` | 融合古典雕版韵味与现代平衡感的高颜值宋体，适合国风礼盒 |
| **朱雀仿宋** (Zhuque Fangsong) | `ZhuqueFangsong/` | `SIL OFL 1.1` | 雕版仿宋美感（技术预览版 `v0.212`，正式印刷前请核对生僻字） |
| **源流明体** (GenRyuMin2 TW) | `GenRyuMin/` | `SIL OFL 1.1` | 比例修长、横笔收细，具有民国/昭和复古铅字书卷气息 |
| **源云明体** (GenWanMin2 TW) | `GenWanMin/` | `SIL OFL 1.1` | 笔画交接处带墨水微晕圆润感，模拟老式铅字印刷温暖怀旧风 |
| **源样明体** (GenYoMin2 TW) | `GenYoMin/` | `SIL OFL 1.1` | 传统铅字印刷体骨架明体，适合怀旧包装上的品牌溯源故事与风味卡 |
| **汇文明朝体 Plus** (HuiwenMincho) | `HuiwenMincho/` | `The Unlicense`（公共领域） | 还原五六十年代旧铅印质感，无限制公共领域开源，怀旧风爆款 |
| **佑字·肃** (Yuji Syuku) | `YujiSyuku/` | `SIL OFL 1.1` | 日本书法家质朴手写毛笔书法（常见汉字 `71/105`），抹茶与清酒佳选 |
| **Kaisei Decol**（日系装饰明朝） | `KaiseiDecol/` | `SIL OFL 1.1` | 笔画末端带小圆点饰角的日系明朝体，兼具古雅与轻快时尚感 |
| **Playfair Display**（西文） | `PlayfairDisplay/` | `SIL OFL 1.1` | 优雅高对比度现代衬线，精品冷萃与法式气泡水英文大字标配 |
| **DM Serif Display**（西文） | `DMSerifDisplay/` | `SIL OFL 1.1` | 高对比度优雅杂志风展示衬线，冷萃咖啡与精酿酒标英文利器 |
| **Cinzel**（西文） | `Cinzel/` | `SIL OFL 1.1` | 古罗马碑铭大写衬线，适合精酿啤酒与高端礼盒英文视觉 |
| **Abril Fatface**（西文） | `AbrilFatface/` | `SIL OFL 1.1` | 超粗球形衬线广告体，强视觉存在感，适合欧美复古风饮品海报 |
| **Roboto Slab**（西文粗衬线） | `RobotoSlab/` | `Apache 2.0` | 结构扎实的现代机械粗衬线（可变字重），适合烘焙咖啡与美式包装 |
| **Arvo**（西文粗衬线） | `Arvo/` | `SIL OFL 1.1` | 经典几何粗衬线四字重家族（含斜体），醒目稳重适合饮品副标 |
| **Source Serif 4**（西文正文衬线） | `SourceSerif4/` | `SIL OFL 1.1` | Adobe 权威长文正文衬线（正斜体可变），与思源宋体组成完美双语搭配 |
| **Lora**（西文正文衬线） | `Lora/` | `SIL OFL 1.1` | 温润书卷感现代正文衬线（正斜体可变），适合风味故事与长文说明 |
| **EB Garamond**（西文正文衬线） | `EBGaramond/` | `SIL OFL 1.1` | 古典文艺复兴衬线（正斜体可变），庄园咖啡与法式包装优雅长文 |
| **一点明朝体** (I.Ming 8.10) | `IMing/` | `IPA Font License v1.0` | 收录超 6 万字形（含大量生僻扩展字）的传承明朝体，古籍雕版韵味浓厚 |
| **STIX Two Text**（西文学术衬线） | `STIXTwoText/` | `SIL OFL 1.1` | 国际科学出版标准高精度正文衬线（正斜体可变），专业说明书与科研刊物 |

### 05. 开源矢量图标、彩色 Emoji 与国际数学公式字体（`fonts/05-icons-symbols/`，共 5 家族）

| 字体名称 | 目录 | 开源协议 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **Noto Emoji**（单色矢量符号） | `NotoEmoji/` | `SIL OFL 1.1` | 可变字重纯单色矢量 Emoji，可直接转曲填色印制于商品包装与海报 |
| **Font Awesome 7 Free**（矢量图标） | `FontAwesomeFree/` | `SIL OFL 1.1` | 含 `Solid`、`Regular` 与 `Brands` 三套桌面字体，水瓶/环保/认证图标齐全 |
| **Material Symbols Outlined**（谷歌图标） | `MaterialSymbols/` | `Apache 2.0` | 支持英文连字直出极简线性图标（如 `eco`、`recycling`、`local_drink`） |
| **Noto Color Emoji**（彩色矢量 Emoji） | `NotoColorEmoji/` | `SIL OFL 1.1` | 现代 COLRv1 彩色矢量 Emoji，无损缩放，适合新媒体海报与社交营销物料 |
| **STIX Two Math**（国际数学公式体） | `STIXTwoMath/` | `SIL OFL 1.1` | 收录 4,600+ 数学符号与公式排版字符，科研报告与成分数据公式专用 |

---

## 快速使用

1. **预览选字**：使用任意现代浏览器直接打开根目录下的 [`font-showcase.html`](font-showcase.html) 进行高密度试字与多字体同屏对比（直连 `fonts/` 完整字库，共 146 款精选展字重，支持风格分类与多语种双维度交叉筛选，无需启动服务器）。
2. **安装使用**：进入 `fonts/` 下对应分类与字体文件夹，双击 `.ttf` 或 `.otf` 文件安装到系统即可在平面设计软件中使用。
3. **合规核查**：具体商业应用细节（如商标注册、保留字体名限制、`IPA v1.0` 条款差异、软件/网页嵌入及印前转曲规范），请完整阅读 [`COMPLIANCE_GUIDE.md`](COMPLIANCE_GUIDE.md)。

---

## 商用核心边界提示

- **允许**：用于商业广告、饮料罐等实体商品外包装大规模印刷、转曲后进行字形艺术微调、嵌入网页（Webfont）或应用程序。
- **禁止**：依据 `SIL OFL 1.1` 等协议要求，**严禁单独售卖字体软件文件本身**；若对外分发修改后的字体文件，须更换保留字体名（RFN）并遵守原许可协议（`SIL OFL 1.1` 须同协议开源、`IPA v1.0` 须遵守衍生声明与还原机制），且须随附原始许可文件。
- **注意**：将标准字库文字直接用于主商标（Logo）注册时，通常建议在转曲后进行显著的原创图形化重构。
