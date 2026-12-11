# 商业广告与饮料罐包装开源商用字体合规手册（132 家族全量版）

> 本目录所有归档字体均经过官方源码仓库与 `LICENSE` 原文逐一核验，**100% 符合纯开源商用协议标准（`SIL OFL 1.1` / `Apache 2.0` / `The Unlicense` / `M+ 自由许可` / `IPA Font License v1.0`）**，坚决不混入任何“闭源免费商用”字体或协议模糊字库。

---

## 一、 实体商品包装（饮料罐）与商业广告法务红线速查

针对**饮料罐大规模生产印刷、户外/线上商业广告、电商详情页及品牌联名物料**，使用本库 **132 个字体家族（226 个字体文件）** 遵循以下合规边界：

| 商业行为 | 是否合法允许 | 核心条款与实操建议 |
| :--- | :--- | :--- |
| **饮料罐/瓶身大批量印刷** | ✅ 完全允许 | 收录的所有协议（含 `SIL OFL 1.1`、`Apache 2.0`、`IPA v1.0`、`The Unlicense`、`M+`）均不限制商业用途、不限制印数、零版税。 |
| **商业广告海报、视频、电商 Banner** | ✅ 完全允许 | 可直接作为核心文案、促销标语字体，用于线上线下商业投放。 |
| **瓶身是否必须标注字体版权说明** | ❌ 无需标注 | 印刷在饮料罐上的图文属于“静态设计成品”，而非“分发字体软件本身”，无需在罐体印刷字体出处或协议全文。 |
| **设计师将文字转曲后微调笔画** | ✅ 允许修改 | 允许将字形转曲后进行连笔、拉长、特效描边等艺术加工。若对外分发修改后的**字体安装包（.ttf/.otf）**，则：`OFL 1.1` 不得沿用保留字体名（RFN）且须同协议开源；`IPA v1.0` 须更改字体名并遵守衍生声明要求。 |
| **直接作为商标（Logo）注册** | ⚠️ 需二次设计 | 标准字库字形通常因缺乏“显著性”不易通过文字商标实质审查，且不得抢注保留字体名（如 `Source`、`得意黑`、`Smiley`、`霞鹜`）。若用于主商标，建议对转曲字形进行大幅原创艺术重构。 |
| **将字体文件嵌入网页（Webfont）/App 分发** | ✅ 允许嵌入 | 可打包用于品牌官网或小程序；对外分发字体文件时，须在同级附带对应目录中的 `LICENSE` / `OFL.txt` 原件。 |
| **单独出售字体文件本身** | 🚫 严格禁止 | `SIL OFL 1.1` 第 1 条明确禁止“单独售卖字体软件本身”；`IPA v1.0` 亦对单独分发有严格限制（仅允许 `The Unlicense` 公共领域字体无限制分发，但仍不建议单独售卖字库）。 |

### 本库协议分布特别提示
* **`SIL OFL 1.1`**（120 个家族）：开源字体黄金标准，允许商业印刷、广告、嵌入与二次设计，仅限制“不可单独卖字体软件”与“衍生字体不可用保留名”。其中 `FontAwesomeFree` 仅对其字体文件采用 `SIL OFL 1.1`（其官网另行分发的独立 SVG/JS 采用 CC BY 4.0，本库仅收录 `OFL` 授权的 `.otf` 字体文件）。
* **`Apache License 2.0`**（`Luckiest Guy`、`Permanent Marker`、`Roboto Slab`、`Material Symbols`、`Syncopate`、`Chewy`，共 6 个家族）：极度宽松的通用开源协议，无保留字体名（RFN）限制，商业与衍生使用极其自由。
* **`IPA Font License v1.0`**（`霞鹜新晰黑`、`霞鹜新致宋 Plus`、`霞鹜铭心宋`、`一点明朝体`，共 4 个家族）：日本 IPA 制定的公认开源字体协议。**用于商业广告、饮料罐印刷完全免费合法**；仅当你想修改该字库软件本身并作为新字库软件对外发布时，必须遵守协议中“不能与原名冲突且需保证受众可还原原字形”的技术条款。
* **`The Unlicense / Public Domain`**（`汇文明朝体 Plus`，1 个家族）：放弃版权进入公共领域，商业印刷、广告与任意再创作均无任何限制。
* **`M+ 自由软件许可`**（`俐方体11号`，1 个家族）：在其 `OFL.txt` 内文中授予无限商业/非商业使用、复制、修改与分发权限。

---

## 二、 已归档纯开源字体全量清单（132 个家族）

> 全部文件存放于 `fonts/` 对应风格子目录中，每个子目录均已随附从官方仓库同步拉取的 `LICENSE` / `OFL.txt` 原件以备法务审计留档。

### 01. 强冲击力展示 / 标题、西文复古哥特、科幻数码、卡通与韩日展示（`fonts/01-display-title/`，共 46 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **得意黑** Smiley Sans | `SmileySans/` (`Oblique.otf/.ttf`) | `v2.0.1` · [atelier-anchor/smiley-sans](https://github.com/atelier-anchor/smiley-sans) | `SIL OFL 1.1` | `Smiley`, `得意黑` | 窄斜体，气泡水、运动潮饮主品名与促销大字首选。 |
| **未来荧黑（全宽幅）** Glow Sans SC | `GlowSansSC/` (`Normal` / `Condensed` / `Wide`) | `v0.93` · [welai/glow-sans](https://github.com/welai/glow-sans) | `SIL OFL 1.1` | `Source` (继承) | **Condensed Heavy** 适合瘦高易拉罐正面；**Wide Heavy** 适合横幅广告与大字主标。 |
| **源石黑体** GenKiGothic2 TW | `GenKiGothic/` (`B.otf`, `H.otf`) | `v2.100` · [ButTaiwan/genyog-font](https://github.com/ButTaiwan/genyog-font) | `SIL OFL 1.1` | `Source` (继承) | 带有硬朗几何切角与微微膨胀感，适合功能/能量饮料罐体视觉。 |
| **霞鹜漫黑** LXGW Marker Gothic | `LxgwMarkerGothic/` (`Regular.ttf`) | `v1.013` · [lxgw/LxgwMarkerGothic](https://github.com/lxgw/LxgwMarkerGothic) | `SIL OFL 1.1` | 无额外 RFN | 马克笔手绘张力黑体，年轻潮牌、动漫联名与果味汽水外包装极佳。 |
| **寒蝉龙苍楷** ChillCalligraphy | `ChillCalligraphy/` (`Regular`, `Bold`, `ExtraBold.otf`) | `LongCangv3.52` · [Warren2060/ChillCalligraphy](https://github.com/Warren2060/ChillCalligraphy) | `SIL OFL 1.1` | 无额外 RFN | 潇洒霸气的毛笔行楷书法体，国潮茶饮、酒饮主视觉必杀技。 |
| **寒蝉德黑体** ChillDINGothic | `ChillDIN/` (`Regular`, `Medium`, `Bold`, `ConBold.otf`) | `v1.300` · [Warren2060/ChillDIN-ChillDINGothic](https://github.com/Warren2060/ChillDIN-ChillDINGothic) | `SIL OFL 1.1` | `ChillDIN`, `Source` | 工业标准 DIN 与思源黑体融合，电解质水与工程风包装佳选。 |
| **寒蝉宽黑体** Chill K Sans | `ChillKSans/` (`Chill-K-Sans.otf`) | `v2.002` · [Warren2060/ChillKSans](https://github.com/Warren2060/ChillKSans) | `SIL OFL 1.1` | 无额外 RFN | 未来荧黑基础上融入汉隶笔意与避让结构，兼顾现代感与东方韵味。 |
| **寒蝉探黑** ChillTanHei | `ChillTanHei/` (`Organic`, `Inorganic` 等 4 款) | `v1.00` · [Warren2060/ChillTanHei](https://github.com/Warren2060/ChillTanHei) | `SIL OFL 1.1` | `ChillTanHei` | 有机/无机/宽窄多形态探索性美术黑体，适合差异化主标题。 |
| **Dela Gothic One**（日系极重黑） | `DelaGothicOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/delagothicone)](https://github.com/google/fonts/tree/main/ofl/delagothicone) | `SIL OFL 1.1` | 无 | 超粗平头暴力日系黑体（常见汉字 `73/105`），适合梅酒、抹茶爆品海报。 |
| **马善政毛笔楷书** Ma Shan Zheng | `MaShanZheng/` (`MaShanZheng-Regular.ttf`) | Google Fonts · [google/fonts (ofl/mashanzheng)](https://github.com/google/fonts/tree/main/ofl/mashanzheng) | `SIL OFL 1.1` | 无 | 浑厚大气现代毛笔楷书，国风品牌大标与餐饮酒饮招牌首选。 |
| **钟齐志莽行书** Zhi Mang Xing | `ZhiMangXing/` (`ZhiMangXing-Regular.ttf`) | Google Fonts · [google/fonts (ofl/zhimangxing)](https://github.com/google/fonts/tree/main/ofl/zhimangxing) | `SIL OFL 1.1` | 无 | 笔锋刚健灵动的手写行书，适合茶饮、文创海报题字。 |
| **钟齐流江毛草** Liu Jian Mao Cao | `LiuJianMaoCao/` (`LiuJianMaoCao-Regular.ttf`) | Google Fonts · [google/fonts (ofl/liujianmaocao)](https://github.com/google/fonts/tree/main/ofl/liujianmaocao) | `SIL OFL 1.1` | 无 | 飞白狂放的毛笔草书，强国潮视觉冲击力主标。 |
| **站酷庆科黄油体** ZCOOL QingKe HuangYou | `ZCOOLQingKeHuangYou/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/zcoolqingkehuangyou)](https://github.com/google/fonts/tree/main/ofl/zcoolqingkehuangyou) | `SIL OFL 1.1` | 无 | 硬朗圆角窄体几何展示体，适合现代快消品与活动标题。 |
| **Anton**（西文） | `Anton/` (`Anton-Regular.ttf`) | Google Fonts · [google/fonts (ofl/anton)](https://github.com/google/fonts/tree/main/ofl/anton) | `SIL OFL 1.1` | 无 | 超粗无衬线窄体，印制 `SODA`、`330ML`、`ENERGY` 英文锚点极强。 |
| **Bebas Neue**（西文） | `BebasNeue/` (`BebasNeue-Regular.ttf`) | Google Fonts · [dharmatype/Bebas-Neue](https://github.com/dharmatype/Bebas-Neue) | `SIL OFL 1.1` | 无 | 全大写硬核窄体，`ZERO SUGAR`、`SPARKLING` 副标国际大厂感标配。 |
| **Oswald**（西文） | `Oswald/` (`Oswald[wght].ttf`) | Google Fonts · [google/fonts (ofl/oswald)](https://github.com/google/fonts/tree/main/ofl/oswald) | `SIL OFL 1.1` | `Oswald` | 经典修长无衬线可变字重，适合罐身侧面营养标签与英文副标。 |
| **Syne**（西文） | `Syne/` (`Syne[wght].ttf`) | Google Fonts · [google/fonts (ofl/syne)](https://github.com/google/fonts/tree/main/ofl/syne) | `SIL OFL 1.1` | `Syne` | 先锋艺术宽张变形展示体（极粗态极具设计感），适合精酿与潮流苏打。 |
| **Righteous**（西文） | `Righteous/` (`Righteous-Regular.ttf`) | Google Fonts · [google/fonts (ofl/righteous)](https://github.com/google/fonts/tree/main/ofl/righteous) | `SIL OFL 1.1` | `Righteous` | 复古未来派圆润几何，夜店、派对饮品与气泡水英文标语极佳。 |
| **Russo One**（西文） | `RussoOne/` (`RussoOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/russoone)](https://github.com/google/fonts/tree/main/ofl/russoone) | `SIL OFL 1.1` | `Russo` | 硬派力量感粗黑，运动饮料、电解质水与能量饮品英文大字首选。 |
| **Bangers**（西文） | `Bangers/` (`Bangers-Regular.ttf`) | Google Fonts · [google/fonts (ofl/bangers)](https://github.com/google/fonts/tree/main/ofl/bangers) | `SIL OFL 1.1` | 无 | 美式漫画爆炸感斜体大字，潮饮联名与动感促销标语佳选。 |
| **Luckiest Guy**（西文） | `LuckiestGuy/` (`LuckiestGuy-Regular.ttf`) | Google Fonts · [google/fonts (apache/luckiestguy)](https://github.com/google/fonts/tree/main/apache/luckiestguy) | `Apache 2.0` | 无 RFN 限制 | 饱满手绘广告牌风格全大写粗体，果汁汽水与快乐海报绝佳。 |
| **Monoton**（西文） | `Monoton/` (`Monoton-Regular.ttf`) | Google Fonts · [google/fonts (ofl/monoton)](https://github.com/google/fonts/tree/main/ofl/monoton) | `SIL OFL 1.1` | `Monoton` | 霓虹灯管平行条纹展示体，派对、夜场特调与音乐节物料专属。 |
| **Black Ops One**（西文） | `BlackOpsOne/` (`BlackOpsOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/blackopsone)](https://github.com/google/fonts/tree/main/ofl/blackopsone) | `SIL OFL 1.1` | 无 | 重工业模板镂空切角字体，功能饮料与硬核参数标示利器。 |
| **Alfa Slab One**（西文粗衬线） | `AlfaSlabOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/alfaslabone)](https://github.com/google/fonts/tree/main/ofl/alfaslabone) | `SIL OFL 1.1` | 无 | 极厚重广告粗衬线，适合精酿啤酒、烘焙咖啡与复古主标。 |
| **UnifrakturMaguntia**（西文哥特） | `UnifrakturMaguntia/` (`Book.ttf`) | Google Fonts · [google/fonts (ofl/unifrakturmaguntia)](https://github.com/google/fonts/tree/main/ofl/unifrakturmaguntia) | `SIL OFL 1.1` | `UnifrakturMaguntia` | 纯正德式黑体字（Fraktur），黑啤、修道院精酿酒标首选。 |
| **Pirata One**（西文哥特） | `PirataOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/pirataone)](https://github.com/google/fonts/tree/main/ofl/pirataone) | `SIL OFL 1.1` | `Pirata` | 现代改良锐利哥特体，易读性佳，适合 IPA 啤酒与暗黑潮流联名。 |
| **Fraunces**（西文复古） | `Fraunces/` (`Regular`, `Italic` 可变体) | Google Fonts · [google/fonts (ofl/fraunces)](https://github.com/google/fonts/tree/main/ofl/fraunces) | `SIL OFL 1.1` | `Fraunces` | 70 年代软萌圆头复古衬线，自然酒、燕麦奶与潮流苏打爆款。 |
| **Shrikhand**（西文复古） | `Shrikhand/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/shrikhand)](https://github.com/google/fonts/tree/main/ofl/shrikhand) | `SIL OFL 1.1` | `Shrikhand` | 70 年代波普波浪风饱满斜体，复古汽水与音乐节联名首选。 |
| **Fredericka the Great**（西文粉笔） | `FrederickatheGreat/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/frederickathegreat)](https://github.com/google/fonts/tree/main/ofl/frederickathegreat) | `SIL OFL 1.1` | 无 | 粉笔素描纹理衬线大字，咖啡馆黑板与牛皮纸手工包装绝佳。 |
| **Orbitron**（西文科幻） | `Orbitron/` (`Orbitron[wght].ttf`) | Google Fonts · [google/fonts (ofl/orbitron)](https://github.com/google/fonts/tree/main/ofl/orbitron) | `SIL OFL 1.1` | `Orbitron` | 经典未来几何科幻展示体，适合电竞能量饮品与科技主题物料。 |
| **Teko**（西文运动） | `Teko/` (`Teko[wght].ttf`) | Google Fonts · [google/fonts (ofl/teko)](https://github.com/google/fonts/tree/main/ofl/teko) | `SIL OFL 1.1` | `Teko` | 高耸方正工业窄体，数字极醒目，适合运动球衣与容量标签。 |
| **DSEG**（数码管） | `DSEG/` (`DSEG7Classic`, `DSEG14Classic`) | `v0.46` · [keshikan/DSEG](https://github.com/keshikan/DSEG) | `SIL OFL 1.1` | `DSEG` | 真实电子液晶 7 段/14 段数码管，适合生产日期、热量数值与赛博风。 |
| **Poiret One**（西文 Art Deco） | `PoiretOne/` (`PoiretOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/poiretone)](https://github.com/google/fonts/tree/main/ofl/poiretone) | `SIL OFL 1.1` | `Poiret One` | 装饰艺术几何细线体，适合杜松子酒、香槟与轻奢饮品包装。 |
| **Cinzel Decorative**（西文花饰） | `CinzelDecorative/` (`Regular`, `Bold`, `Black.ttf`) | Google Fonts · [google/fonts (ofl/cinzeldecorative)](https://github.com/google/fonts/tree/main/ofl/cinzeldecorative) | `SIL OFL 1.1` | `Cinzel` | 古罗马铭文配卷草花饰，适合高端节日礼盒、威士忌与精品咖啡。 |
| **Rye**（西文西部木刻） | `Rye/` (`Rye-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rye)](https://github.com/google/fonts/tree/main/ofl/rye) | `SIL OFL 1.1` | `Rye` | 美式西部木刻雕刻衬线，适合酒馆风精酿、姜汁啤酒与复古零食。 |
| **Bungee**（西文城市招牌） | `Bungee/` (`Bungee-Regular.ttf`) | Google Fonts · [google/fonts (ofl/bungee)](https://github.com/google/fonts/tree/main/ofl/bungee) | `SIL OFL 1.1` | `Bungee` | 立体城市招牌全大写体（支持竖排），潮饮联名与户外大牌绝佳。 |
| **Syncopate**（西文极宽科幻） | `Syncopate/` (`Regular`, `Bold.ttf`) | Google Fonts · [google/fonts (apache/syncopate)](https://github.com/google/fonts/tree/main/apache/syncopate) | `Apache 2.0` | 无 RFN 限制 | 极宽未来无衬线全大写体，能量饮料罐身环绕英文与科幻主题首选。 |
| **Reggae One**（日系锐角） | `ReggaeOne/` (`ReggaeOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/reggaeone)](https://github.com/google/fonts/tree/main/ofl/reggaeone) | `SIL OFL 1.1` | 无 | 锋利三角切角狂放日系黑体，适合热血动漫联名与能量特调。 |
| **RocknRoll One**（日系摇滚） | `RocknRollOne/` (`RocknRollOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rocknrollone)](https://github.com/google/fonts/tree/main/ofl/rocknrollone) | `SIL OFL 1.1` | 无 | 厚重圆润日系流行黑体，适合精酿果啤、音乐节与年轻潮流物料。 |
| **Black Han Sans**（韩系极粗） | `BlackHanSans/` (`BlackHanSans-Regular.ttf`) | Google Fonts · [google/fonts (ofl/blackhansans)](https://github.com/google/fonts/tree/main/ofl/blackhansans) | `SIL OFL 1.1` | 无 | 韩系极粗冲击力标题体，韩式气泡酒与跨境电商海报爆款。 |
| **寒蝉团圆体** ChillReunion | `ChillReunion/` (`Round.otf`, `Sans.otf`) | `v2.700` · [Warren2060/ChillReunion](https://github.com/Warren2060/ChillReunion) | `SIL OFL 1.1` | 无额外 RFN | 得意黑 3° 微倾二创，圆润可爱又具速度感，潮流卡通饮品主标佳选。 |
| **Train One**（日系空心卡通） | `TrainOne/` (`TrainOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/trainone)](https://github.com/google/fonts/tree/main/ofl/trainone) | `SIL OFL 1.1` | 无 | 复古铁道铭牌双线空心立体体（含汉字支持），漫画海报大字利器。 |
| **Modak**（西文果冻粗卡通） | `Modak/` (`Modak-Regular.ttf`) | Google Fonts · [google/fonts (ofl/modak)](https://github.com/google/fonts/tree/main/ofl/modak) | `SIL OFL 1.1` | `Modak` | 极度膨胀棉花糖/果冻质感卡通大字，适合果汁软糖与趣味联名主标。 |
| **Rubik Bubbles**（西文气泡体） | `RubikBubbles/` (`RubikBubbles-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rubikbubbles)](https://github.com/google/fonts/tree/main/ofl/rubikbubbles) | `SIL OFL 1.1` | `Rubik` | 带有水滴气泡吹胀轮廓的卡通体，气泡水与夏日冷饮视觉首选。 |
| **Carter One**（西文弹力卡通） | `CarterOne/` (`CarterOne.ttf`) | Google Fonts · [google/fonts (ofl/carterone)](https://github.com/google/fonts/tree/main/ofl/carterone) | `SIL OFL 1.1` | 无 | 饱满微斜富有弹力的手绘卡通粗体，休闲零食与饮品包装英文标题。 |
| **Boogaloo**（西文美漫复古） | `Boogaloo/` (`Boogaloo-Regular.ttf`) | Google Fonts · [google/fonts (ofl/boogaloo)](https://github.com/google/fonts/tree/main/ofl/boogaloo) | `SIL OFL 1.1` | 无 | 欢快六十年代美式漫画海报手写粗体，适合活动与促销主题标语。 |

### 02. 现代极简无衬线（含十万字兜底/韩系UI）与等宽数字体（`fonts/02-modern-sans/`，共 15 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **思源黑体 CN** Source Han Sans CN | `SourceHanSansCN/` (`ExtraLight`, `Light`, `Regular`, `Medium`, `Bold`, `Heavy`) | `2.005R` · [adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | `SIL OFL 1.1` | `Source` | 全字重齐备，零缺字风险；`ExtraLight`/`Light` 适合留白高级感，`Regular` 做配料表极清晰。 |
| **更纱黑体 UI SC** Sarasa UI SC | `SarasaGothicSC/` (`Regular`, `SemiBold`, `Bold`) | `v1.0.44` · [be5invis/Sarasa-Gothic](https://github.com/be5invis/Sarasa-Gothic) | `SIL OFL 1.1` | 无额外 RFN | 中英数字混排极为工整，适合电解质水、科技感饮品成分参数表。 |
| **霞鹜新晰黑** LXGW Neo XiHei | `LxgwNeoXiHei/` (`LXGWNeoXiHei.ttf`) | `v1.309` · [lxgw/LxgwNeoXiHei](https://github.com/lxgw/LxgwNeoXiHei) | `IPA Font License v1.0` | 遵守 IPA 改名条款 | 清爽柔和的人文无衬线黑体，适合极简风纯茶、气泡水包装副标与正文。 |
| **源样黑体** GenYoGothic2 TW | `GenYoGothic/` (`R`, `B`, `H.otf`) | `v2.100` · [ButTaiwan/genyog-font](https://github.com/ButTaiwan/genyog-font) | `SIL OFL 1.1` | `Source` (继承) | 带有传统印刷喇叭口微调的黑体，既有现代清晰度又带一丝温和复古味。 |
| **朱古力黑体** Chocolate Classical Sans | `ChocolateClassicalSans/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/chocolateclassicalsans)](https://github.com/google/fonts/tree/main/ofl/chocolateclassicalsans) | `SIL OFL 1.1` | 无 | 传承传统印刷骨架的现代人文无衬线，正文阅读温润清晰。 |
| **Maple Mono CN**（中英等宽） | `MapleMonoCN/` (`Regular`, `Bold.ttf`) | `v7.9` · [subframe7536/maple-font](https://github.com/subframe7536/maple-font) | `SIL OFL 1.1` | `Maple Mono` | 中英文 2:1 严格对齐圆角等宽体，成分参数表与科技感排版绝配。 |
| **Montserrat**（西文） | `Montserrat/` (`Montserrat[wght].ttf`) | Google Fonts · [google/fonts (ofl/montserrat)](https://github.com/google/fonts/tree/main/ofl/montserrat) | `SIL OFL 1.1` | `Montserrat` | 全球极简商业包装最常用的几何无衬线西文，搭配各类中文黑体均十分协调。 |
| **Inter**（西文） | `Inter/` (`Regular`, `SemiBold`, `Bold`, `Variable`) | `v4.1` · [rsms/inter](https://github.com/rsms/inter) | `SIL OFL 1.1` | `Inter` | 极简界面与小字号识别度标杆级无衬线，数字与参数表极清晰。 |
| **Space Grotesk**（西文） | `SpaceGrotesk/` (`SpaceGrotesk[wght].ttf`) | Google Fonts · [google/fonts (ofl/spacegrotesk)](https://github.com/google/fonts/tree/main/ofl/spacegrotesk) | `SIL OFL 1.1` | 无 | 带独特切角的几何科技无衬线西文，新消费与极简包装常用。 |
| **JetBrains Mono**（西文等宽） | `JetBrainsMono/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | `v2.304` · [JetBrains/JetBrainsMono](https://github.com/JetBrains/JetBrainsMono) | `SIL OFL 1.1` | `JetBrains Mono` | 含正斜体，字符区分度极高的工业等宽字体，适合条码与配料数字。 |
| **Share Tech Mono**（西文等宽） | `ShareTechMono/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/sharetechmono)](https://github.com/google/fonts/tree/main/ofl/sharetechmono) | `SIL OFL 1.1` | 无 | 硬朗切角终端风等宽体，适合机能风技术参数与批号标注。 |
| **遍黑体 P1+P2** Plangothic | `Plangothic/` (`P1-Regular.ttf`, `P2-Regular.ttf`) | `V2.9.5795` · [Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project) | `SIL OFL 1.1` | `Plangothic`, `遍黑体` | 覆盖 Unicode CJK 扩展 A 至 I 区超十万字，专治冷僻人名/古茶名缺字。 |
| **Open Sans**（西文人文无衬线） | `OpenSans/` (`[wdth,wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/opensans)](https://github.com/google/fonts/tree/main/ofl/opensans) | `SIL OFL 1.1` | 无 | 宽窄/字重双轴可变人文无衬线（含斜体），欧美包装正文标杆。 |
| **Archivo Narrow**（西文极窄） | `ArchivoNarrow/` (`[wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/archivonarrow)](https://github.com/google/fonts/tree/main/ofl/archivonarrow) | `SIL OFL 1.1` | `Archivo` | 高密度紧凑无衬线（含斜体），适合窄栏配料表与营养标签英文。 |
| **Pretendard**（韩系现代 UI） | `Pretendard/` (`Regular`, `SemiBold`, `Bold.otf`) | `v1.3.9` · [orioncactus/pretendard](https://github.com/orioncactus/pretendard) | `SIL OFL 1.1` | `Pretendard` | 韩文与拉丁几何高度协调的开源 UI 黑体，韩系极简饮品与美妆首选。 |

### 03. 国潮 / 手写 / 卡通萌系 / 花体 / 古籍楷书 / 韩系圆体与像素点阵（`fonts/03-handwriting-rounded/`，共 39 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **霞鹜文楷** LXGW WenKai | `LxgwWenKai/` (`Light`, `Regular`, `Medium.ttf`) | `v1.530` · [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | `SIL OFL 1.1` | `霞鹜`, `LXGW` 等（含附加允许） | 新中式纯茶、风味花茶、国潮文创饮品包装与文案诗句口碑首选。 |
| **霞鹜臻楷** LXGW ZhenKai | `LxgwZhenKai/` (`LXGWZhenKaiSlabGB-Regular.ttf`) | `v0.828` · [lxgw/LxgwZhenKai](https://github.com/lxgw/LxgwZhenKai) | `SIL OFL 1.1` | `霞鹜`, `LXGW` 等（含附加允许） | 比文楷更粗厚有力的现代楷书，适合作中式茶饮的罐身核心大字标题。 |
| **寒蝉半圆体** ChillRoundM | `ChillRound/` (`ChillRoundM.otf/.ttf`) | `v1.805` · [Warren2060/ChillRound](https://github.com/Warren2060/ChillRound) | `SIL OFL 1.1` | `ChillRoundF`, `ChillRoundM` | 补全简体字集，边角圆润软萌但不臃肿，适合鲜果乳饮与风味苏打。 |
| **寒蝉圆黑体** ChillRoundGothic | `ChillRoundGothic/` (`Medium`, `Bold`, `Heavy.otf`) | `v3.750` · [Warren2060/ChillRoundGothic](https://github.com/Warren2060/ChillRoundGothic) | `SIL OFL 1.1` | 无额外 RFN（见 `License.txt`） | 大陆简体全兼容的圆角黑体家族，字重丰富，适合果汁软饮与可爱风广告。 |
| **源泉圆体** GenSenRounded2 TW | `GenSenRounded/` (`B.otf`, `H.otf`) | `v2.100` · [ButTaiwan/gensen-font](https://github.com/ButTaiwan/gensen-font) | `SIL OFL 1.1` | `Source` (继承) | `Heavy` 字重极其饱满 Q 弹，果汁爆品大字吸睛度极高（印前冷僻简体需复核）。 |
| **寒蝉拙楷** ChillZhuoKai | `ChillZhuoKai/` (`ChillZhuoKai_R.ttf`) | `v1.300` · [Warren2060/ChillZhuoKai](https://github.com/Warren2060/ChillZhuoKai) | `SIL OFL 1.1` | `ChillZhuoKai` | 带手工拙朴气息的毛笔楷体，适合手工酿造果醋、山野风味茶饮标签。 |
| **小赖字体** Xiaolai | `Xiaolai/` (`Xiaolai-Regular.ttf`) | `v3.126` · [lxgw/kose-font](https://github.com/lxgw/kose-font) | `SIL OFL 1.1` | `Kose`, `小赖` 等 | 基于濑户字体补齐简体的温馨可爱手写体，果茶、酸奶、儿童饮品绝佳。 |
| **悠哉字体** Yozai | `Yozai/` (`Light`, `Regular`, `Medium.ttf`) | `v0.868` · [lxgw/yozai-font](https://github.com/lxgw/yozai-font) | `SIL OFL 1.1` | `Y.Oz`, `YOz` | 简体 `105/105` 全覆盖的轻松温柔日常手写体，轻食与果茶首选。 |
| **黑糖话梅体** BlackSugarPlumCandy | `BlackSugarPlumCandy/` (`Bold.ttf`) | GitHub Main · [lxgw/BlackSugarPlumCandy](https://github.com/lxgw/BlackSugarPlumCandy) | `SIL OFL 1.1` | `Source` (继承) | 超粗胖卡通萌系手写体（简体 `105/105`），果汁软糖、儿童饮品绝佳。 |
| **清松手写体** JasonHandwriting | `JasonHandwriting/` (`1-SemiBold`, `2-SemiBold.ttf`) | `20251204` · [max32002/JasonHandWritingFonts](https://github.com/max32002/JasonHandWritingFonts) | `SIL OFL 1.1` | 无额外 RFN | 真实原子笔手写质感；**实测提示**：1 号覆盖样本字 100%，2 号缺简体“气”字，气泡水文案请选用 1 号。 |
| **粉圆体** jf open huninn | `OpenHuninn/` (`jf-openhuninn-2.1.ttf`) | `v2.1` · [justfont/open-huninn-font](https://github.com/justfont/open-huninn-font) | `SIL OFL 1.1` | `open huninn`, `huninn` | 基于 Kosugi Maru 优化的甜美日常圆体（偏繁体基准，测试集 `77/105`，冷僻简体需核对）。 |
| **站酷快乐体** ZCOOL KuaiLe | `ZCOOLKuaiLe/` (`ZCOOLKuaiLe-Regular.ttf`) | Google Fonts · [google/fonts (ofl/zcoolkuaile)](https://github.com/google/fonts/tree/main/ofl/zcoolkuaile) | `SIL OFL 1.1` | 无 | 轻松活泼的手绘卡通圆体，休闲零食、果茶饮品与年轻化推广极佳。 |
| **站酷小薇 LOGO 体** ZCOOL XiaoWei | `ZCOOLXiaoWei/` (`ZCOOLXiaoWei-Regular.ttf`) | Google Fonts · [google/fonts (ofl/zcoolxiaowei)](https://github.com/google/fonts/tree/main/ofl/zcoolxiaowei) | `SIL OFL 1.1` | 无 | 兼具手写温度与微衬线收尾的精致艺术体，适合女性向饮品与花茶。 |
| **俐方体11号** Cubic 11 | `Cubic11/` (`Cubic_11.ttf`) | `v1.500` · [ACh-K/Cubic-11](https://github.com/ACh-K/Cubic-11) | 自由软件商用许可 | 无限制 | `11x11` 复古点阵像素字体，游戏 IP 联名罐、电竞能量饮料亮点配字。 |
| **寒蝉点阵体** ChillBitmap | `ChillBitmap/` (`7px`, `16px.ttf`) | `v2.502` · [Warren2060/ChillBitmap](https://github.com/Warren2060/ChillBitmap) | `SIL OFL 1.1` | `ChillBitmap` | `7px` 与 `16px` 双精度像素点阵（简体 `105/105`），满足硬核与高清复古需求。 |
| **缝合像素字体** Fusion Pixel | `FusionPixel/` (`12px-proportional/monospaced-zh_hans.ttf`) | `2026.11.10` · [TakWolf/fusion-pixel-font](https://github.com/TakWolf/fusion-pixel-font) | `SIL OFL 1.1` | 无额外 RFN | `12px` 大陆简体专版像素黑体（含比例与等宽版，简体 `105/105`）。 |
| **Hachi Maru Pop**（日系少女手写） | `HachiMaruPop/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/hachimarupop)](https://github.com/google/fonts/tree/main/ofl/hachimarupop) | `SIL OFL 1.1` | 无 | 甜美丸圆日系手写体（常见汉字 `71/105`），日式果茶甜点绝佳。 |
| **M PLUS Rounded 1c**（日系丸文字） | `MPLUSRounded1c/` (`Thin` 至 `Black` 6 字重) | Google Fonts · [coz-m/MPLUS_FONTS](https://github.com/coz-m/MPLUS_FONTS) | `SIL OFL 1.1` | 无 | 日本经典全字重丸文字体（常见汉字 `68/105`），纤细到超粗皆宜。 |
| **Titan One**（西文） | `TitanOne/` (`TitanOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/titanone)](https://github.com/google/fonts/tree/main/ofl/titanone) | `SIL OFL 1.1` | `Titan` | 胖圆卡通大字，非常适合果汁气泡水、维C饮品的英文品名或甜度标示。 |
| **Permanent Marker**（西文） | `PermanentMarker/` (`PermanentMarker-Regular.ttf`) | Google Fonts · [google/fonts (apache/permanentmarker)](https://github.com/google/fonts/tree/main/apache/permanentmarker) | `Apache 2.0` | 无 RFN 限制 | 街头粗马克笔手写体，涂鸦风、滑板潮饮与联名限定广告极具个性。 |
| **Lobster**（西文） | `Lobster/` (`Lobster-Regular.ttf`) | Google Fonts · [google/fonts (ofl/lobster)](https://github.com/google/fonts/tree/main/ofl/lobster) | `SIL OFL 1.1` | `Lobster` | 经典粗圆复古连笔草书展示体，甜品、复古汽水英文高频用字。 |
| **Pacifico**（西文） | `Pacifico/` (`Pacifico-Regular.ttf`) | Google Fonts · [google/fonts (ofl/pacifico)](https://github.com/google/fonts/tree/main/ofl/pacifico) | `SIL OFL 1.1` | 无 | 五十年代冲浪文化手写毛刷连笔体，阳光果饮与夏日联名绝佳。 |
| **Press Start 2P**（西文） | `PressStart2P/` (`PressStart2P-Regular.ttf`) | Google Fonts · [google/fonts (ofl/pressstart2p)](https://github.com/google/fonts/tree/main/ofl/pressstart2p) | `SIL OFL 1.1` | `Press Start 2P` | 经典 8-bit 复古街机点阵像素西文，适合搭配中文点阵像素使用。 |
| **Great Vibes**（西文优雅花体） | `GreatVibes/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/greatvibes)](https://github.com/google/fonts/tree/main/ofl/greatvibes) | `SIL OFL 1.1` | 无 | 华丽铜板连笔花体，适合香槟、起泡酒、法式甜点与礼盒题词。 |
| **Dancing Script**（西文灵动花体） | `DancingScript/` (`DancingScript[wght].ttf`) | Google Fonts · [google/fonts (ofl/dancingscript)](https://github.com/google/fonts/tree/main/ofl/dancingscript) | `SIL OFL 1.1` | 无 | 可变字重轻快手写花体，适合果茶风味标签与休闲商业海报。 |
| **Sacramento**（西文细花体） | `Sacramento/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/sacramento)](https://github.com/google/fonts/tree/main/ofl/sacramento) | `SIL OFL 1.1` | 无 | 极简单线复古签名体，高定香水、植物系饮品轻奢质感突出。 |
| **Caveat**（西文日常手写） | `Caveat/` (`Caveat[wght].ttf`) | Google Fonts · [google/fonts (ofl/caveat)](https://github.com/google/fonts/tree/main/ofl/caveat) | `SIL OFL 1.1` | `Caveat` | 自然手写笔记可变体，适合风味卡片批注与推荐语。 |
| **彭蠡文楷** Pengli WenKai | `Pengli/` (`PengliWenKai-Regular.ttf`) | `v1.034` · [lxgw/Pengli](https://github.com/lxgw/Pengli) | `SIL OFL 1.1` | `彭蠡`, `Pengli`, `霞鹜` 等 | 严格参照《古籍印刷通用字规范字形表》收字调形，古籍与非遗茶礼佳选。 |
| **Jua**（韩系卡通圆体） | `Jua/` (`Jua-Regular.ttf`) | Google Fonts · [google/fonts (ofl/jua)](https://github.com/google/fonts/tree/main/ofl/jua) | `SIL OFL 1.1` | 无 | 圆润憨态韩系手写毛刷体，适合韩风果茶、酸奶与软糖零食包装。 |
| **马路口圆体 SC** Maruko Gothic | `MarukoGothic/` (`CJKsc-Regular`, `Medium.ttf`) | `v1.015` · [max32002/maruko-gothic](https://github.com/max32002/maruko-gothic) | `SIL OFL 1.1` | 无额外 RFN | 基于 Zen Maru Gothic 补全简体三万余字，Q 弹清秀，果茶乳饮佳选。 |
| **苦累蛙圆体** Kurewa Gothic | `KurewaGothic/` (`CjkTc-Regular`, `Bold.ttf`) | `v1.071` · [max32002/kurewa-gothic](https://github.com/max32002/kurewa-gothic) | `SIL OFL 1.1` | 无额外 RFN | 带俏皮弯钩笔意的萌系圆体（常用简体全覆盖），手帐与零食包装常用。 |
| **何某手写体** NaniFont | `NaniFont/` (`Regular`, `Bold.ttf`) | `v1.046` · [max32002/nanifont](https://github.com/max32002/nanifont) | `SIL OFL 1.1` | 无额外 RFN | 稚拙童趣手写卡通体（`24,000+` 字，简体全覆盖），儿童饮品与甜品绝佳。 |
| **Cherry Bomb One**（日系气泡） | `CherryBombOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/cherrybombone)](https://github.com/google/fonts/tree/main/ofl/cherrybombone) | `SIL OFL 1.1` | 无 | 超圆胖蓬松日系气泡卡通（含假名与拉丁，不含汉字），日式副标点缀。 |
| **Mochiy Pop One**（年糕团子 POP） | `MochiyPopOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/mochiypopone)](https://github.com/google/fonts/tree/main/ofl/mochiypopone) | `SIL OFL 1.1` | 无 | 软糯团子感日系手写 POP 卡通体（`14,000+` 字形），促销与萌系奶茶首选。 |
| **Potta One**（胖刷 POP 卡通） | `PottaOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/pottaone)](https://github.com/google/fonts/tree/main/ofl/pottaone) | `SIL OFL 1.1` | 无 | 饱满粗刷弹力 POP 卡通体（含汉字支持），适合趣味餐饮与饮品宣传。 |
| **Fredoka**（西文糖果圆体） | `Fredoka/` (`Fredoka[wdth,wght].ttf`) | Google Fonts · [google/fonts (ofl/fredoka)](https://github.com/google/fonts/tree/main/ofl/fredoka) | `SIL OFL 1.1` | `Fredoka` | 圆滚滚糖果卡通双轴可变体，果汁、维 C 饮品与卡通包装标配英文。 |
| **Chewy**（西文 Q 弹手写） | `Chewy/` (`Chewy-Regular.ttf`) | Google Fonts · [google/fonts (apache/chewy)](https://github.com/google/fonts/tree/main/apache/chewy) | `Apache 2.0` | 无 RFN 限制 | 俏皮跳跃糖果手写展示体，儿童果饮与卡通联名包装绝配。 |
| **Bubblegum Sans**（西文泡泡糖） | `BubblegumSans/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/bubblegumsans)](https://github.com/google/fonts/tree/main/ofl/bubblegumsans) | `SIL OFL 1.1` | `Bubblegum` | 欢快泡泡糖手绘卡通无衬线，儿童乳饮与漫画对话英文佳选。 |
| **Comic Neue**（西文漫画体） | `ComicNeue/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | Google Fonts · [google/fonts (ofl/comicneue)](https://github.com/google/fonts/tree/main/ofl/comicneue) | `SIL OFL 1.1` | 无 | 经典 Comic Sans 现代开源重制版（全四字重），漫画分镜与轻松文案标配。 |

### 04. 经典衬线 / 粗衬线 / 复古人文、古籍明朝与传统书法篆刻（`fonts/04-serif-classic/`，共 27 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **思源宋体 CN** Source Han Serif CN | `SourceHanSerifCN/` (`ExtraLight`, `Light`, `Regular`, `SemiBold`, `Bold`, `Heavy`) | `2.003R` · [adobe-fonts/source-han-serif](https://github.com/adobe-fonts/source-han-serif) | `SIL OFL 1.1` | `Source` | 权威大陆标准宋体全字重；`ExtraLight`/`Light` 显纤细高级，`Heavy` 极具黑咖/精酿质感。 |
| **寒蝉正楷** ChillKai | `Chillkai/` (`ChillKai.ttf`) | `v2.000` · [Warren2060/Chillkai](https://github.com/Warren2060/Chillkai) | `SIL OFL 1.1` | 无额外 RFN | 纯正传统毛笔楷书提按，适合凉茶、米酒、高端礼盒装茶饮品名题字。 |
| **寒蝉锦书宋** ChillJinshuSong | `ChillJinshuSong/` (`CompactRegular`, `WideRegular`, `Pro_Regular.otf`) | `GBv2.0` · [Warren2060/ChillJinshuSong](https://github.com/Warren2060/ChillJinshuSong) | `SIL OFL 1.1` | 无额外 RFN | 融合瘦金体骨架与宋体的清峻字形，极适合东方雅致茶饮与限量风味广告。 |
| **寒蝉活字仿宋** ChillMovableType | `ChillMovableType/` (`Regular`, `ConRegular`, `ConBold.otf`) | `HuoFangSongv0.100` · [Warren2060/ChillMovableType](https://github.com/Warren2060/ChillMovableType) | `SIL OFL 1.1` | `ChillMovableType` | 古典活字印刷气息，含高瘦窄体（ConBold），适合精品冷萃与复古瓶标。 |
| **寒蝉端黑宋** ChillDuanHeiSong | `ChillDuanHeiSong/` (`ChillDuanHeiSongPro_Regular.otf`) | `v1.200` · [Warren2060/ChillDuanHeiSong](https://github.com/Warren2060/ChillDuanHeiSong) | `SIL OFL 1.1` | 无额外 RFN | 兼顾黑体粗壮骨架与宋体优雅饰角，比黑体雅致、比宋体硬朗。 |
| **敬峰中山王篆** JFZSKSealScript | `JFZSKSealScript/` (`JFZSKSealScript_V3.5.ttf`) | `V3.5` · [jeffi369/JFZSKSealScript](https://github.com/jeffi369/JFZSKSealScript) | `SIL OFL 1.1` | `JFZSKSealScript` | 稀缺纯开源数字战国古篆（测试集覆盖 `91/105`），传统名茶与印章落款神器。 |
| **霞鹜新致宋 Plus** LXGW Neo ZhiSong Plus | `LxgwNeoZhiSong/` (`LXGWNeoZhiSongPlus.ttf`) | `v1.071` · [lxgw/LxgwNeoZhiSong](https://github.com/lxgw/LxgwNeoZhiSong) | `IPA v1.0` | 遵守 IPA 改名条款 | 清秀温和的人文现代宋体，大字书卷气足、小字阅读舒适。 |
| **霞鹜铭心宋** LXGW Heart Serif | `LxgwHeartSerif/` (`LXGWHeartSerif.ttf`) | `v1.011` · [lxgw/LxgwHeartSerif](https://github.com/lxgw/LxgwHeartSerif) | `IPA v1.0` | 遵守 IPA 改名条款 | 衍生自日本心明朝体（简体 `105/105`），衬线端头圆润，文艺复古风味绝佳。 |
| **仙人掌经典宋体** Cactus Classical Serif | `CactusClassicalSerif/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/cactusclassicalserif)](https://github.com/google/fonts/tree/main/ofl/cactusclassicalserif) | `SIL OFL 1.1` | 无 | 融合古典雕版韵味与现代印刷平衡感的高颜值宋体，国风礼盒佳选。 |
| **朱雀仿宋（预览版）** Zhuque Fangsong | `ZhuqueFangsong/` (`ZhuqueFangsong-Regular.ttf`) | `v0.212` · [TrionesType/zhuque](https://github.com/TrionesType/zhuque) | `SIL OFL 1.1` | 无额外 RFN | 古典雕版仿宋美感（技术预览版，印前需核对生僻字是否缺字）。 |
| **源流明体** GenRyuMin2 TW | `GenRyuMin/` (`SB.otf`, `B.otf`) | `v2.100` · [ButTaiwan/genryu-font](https://github.com/ButTaiwan/genryu-font) | `SIL OFL 1.1` | `Source` (继承) | 横笔末端收细、比例修长，极具民国/昭和怀旧铅字书卷味。 |
| **源云明体** GenWanMin2 TW | `GenWanMin/` (`GenWanMin2TW-SB.otf`) | `v2.100` · [ButTaiwan/genwan-font](https://github.com/ButTaiwan/genwan-font) | `SIL OFL 1.1` | `Source` (继承) | 笔画交接处带有微晕墨水圆润感，模拟老式铅字印刷温暖怀旧风。 |
| **源样明体** GenYoMin2 TW | `GenYoMin/` (`SB.otf`, `B.otf`) | `v2.100` · [ButTaiwan/genyo-font](https://github.com/ButTaiwan/genyo-font) | `SIL OFL 1.1` | `Source` (继承) | 回归传统铅字印刷体骨架的明体，适用于复古饮品品牌故事长文。 |
| **汇文明朝体 Plus** HuiwenMincho | `HuiwenMincho/` (`HuiwenMincho-Plus-v2.1.ttf`) | `v2.1` · [SEKY443/HuiwenMincho-Plus](https://github.com/SEKY443/HuiwenMincho-Plus) | `The Unlicense` | 无限制（公共领域） | 还原上世纪五六十年代铅印复古质感，极具时代情怀的怀旧汽水与黑咖包装爆款。 |
| **佑字·肃** Yuji Syuku | `YujiSyuku/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/yujisyuku)](https://github.com/google/fonts/tree/main/ofl/yujisyuku) | `SIL OFL 1.1` | 无 | 日系质朴手写毛笔书法（常见汉字 `71/105`），抹茶与清酒标签首选。 |
| **Kaisei Decol**（日系装饰明朝） | `KaiseiDecol/` (`Regular`, `Medium`, `Bold.ttf`) | Google Fonts · [google/fonts (ofl/kaiseidecol)](https://github.com/google/fonts/tree/main/ofl/kaiseidecol) | `SIL OFL 1.1` | 无 | 笔画末端带小圆点饰角（`71/105`），兼具古雅与轻快时尚感。 |
| **Playfair Display**（西文） | `PlayfairDisplay/` (`PlayfairDisplay[wght].ttf`) | Google Fonts · [google/fonts (ofl/playfairdisplay)](https://github.com/google/fonts/tree/main/ofl/playfairdisplay) | `SIL OFL 1.1` | `Playfair Display` | 优雅高对比度现代衬线，精品冷萃咖啡、法式气泡水英文大字标配。 |
| **DM Serif Display**（西文） | `DMSerifDisplay/` (`Regular`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/dmserifdisplay)](https://github.com/google/fonts/tree/main/ofl/dmserifdisplay) | `SIL OFL 1.1` | `Source` (继承) | 杂志感高对比度优雅展示衬线，冷萃咖啡、精酿酒标英文利器。 |
| **Cinzel**（西文） | `Cinzel/` (`Cinzel[wght].ttf`) | Google Fonts · [google/fonts (ofl/cinzel)](https://github.com/google/fonts/tree/main/ofl/cinzel) | `SIL OFL 1.1` | `Cinzel` | 源自古罗马碑铭的大写古典衬线，适合精酿啤酒与高端礼盒包装。 |
| **Abril Fatface**（西文） | `AbrilFatface/` (`AbrilFatface-Regular.ttf`) | Google Fonts · [google/fonts (ofl/abrilfatface)](https://github.com/google/fonts/tree/main/ofl/abrilfatface) | `SIL OFL 1.1` | `Abril`, `Abril Fatface` | 极粗球形衬线广告体，强视觉存在感，非常适合复古西文饮品海报主标题。 |
| **Roboto Slab**（西文粗衬线） | `RobotoSlab/` (`RobotoSlab[wght].ttf`) | Google Fonts · [google/fonts (apache/robotoslab)](https://github.com/google/fonts/tree/main/apache/robotoslab) | `Apache 2.0` | 无 RFN 限制 | 现代机械埃及体可变字重，适合精品烘焙咖啡豆、美式零食与参数标题。 |
| **Arvo**（西文粗衬线） | `Arvo/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | Google Fonts · [google/fonts (ofl/arvo)](https://github.com/google/fonts/tree/main/ofl/arvo) | `SIL OFL 1.1` | `Arvo` | 经典几何粗衬线四字重家族，醒目稳重适合食品及精酿副标。 |
| **Source Serif 4**（西文正文衬线） | `SourceSerif4/` (`[opsz,wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/sourceserif4)](https://github.com/google/fonts/tree/main/ofl/sourceserif4) | `SIL OFL 1.1` | `Source` | 与思源宋体同门设计，双语品牌故事长文最佳西文正文衬线搭档。 |
| **Lora**（西文正文衬线） | `Lora/` (`Lora[wght]`, `Lora-Italic[wght].ttf`) | Google Fonts · [google/fonts (ofl/lora)](https://github.com/google/fonts/tree/main/ofl/lora) | `SIL OFL 1.1` | `Lora` | 温润书卷感现代正文衬线，适合茶饮与葡萄酒风味故事正文。 |
| **EB Garamond**（西文正文衬线） | `EBGaramond/` (`EBGaramond[wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/ebgaramond)](https://github.com/google/fonts/tree/main/ofl/ebgaramond) | `SIL OFL 1.1` | 无 | 复刻十六世纪经典活字，庄园咖啡与法式气泡水优雅长文佳选。 |
| **一点明朝体** I.Ming | `IMing/` (`I.Ming-8.10.ttf`) | `v8.10` · [ichitenfont/I.Ming](https://github.com/ichitenfont/I.Ming) | `IPA v1.0` | 遵守 IPA 改名条款 | 收录超 6 万字形（含扩展区生僻字）的经典传承明朝体，古籍雕版感极强。 |
| **STIX Two Text**（西文学术衬线） | `STIXTwoText/` (`[wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/stixtwotext)](https://github.com/google/fonts/tree/main/ofl/stixtwotext) | `SIL OFL 1.1` | `STIX` | 国际科学出版标准正文衬线，与 `STIX Two Math` 搭配做专业说明书。 |

### 05. 开源矢量图标、彩色 Emoji 与国际数学公式字体（`fonts/05-icons-symbols/`，共 5 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Noto Emoji**（单色矢量符号） | `NotoEmoji/` (`NotoEmoji[wght].ttf`) | Google Fonts · [google/fonts (ofl/notoemoji)](https://github.com/google/fonts/tree/main/ofl/notoemoji) | `SIL OFL 1.1` | 无 | 可变粗细的单色线稿/实心 Emoji，转曲填色后可直接印刷于罐体与物料。 |
| **Font Awesome 7 Free**（矢量图标） | `FontAwesomeFree/` (`Solid-900`, `Regular-400`, `Brands-400.otf`) | `v7.3.1` · [FortAwesome/Font-Awesome](https://github.com/FortAwesome/Font-Awesome) | `SIL OFL 1.1` | `Font Awesome` | 全球通用图标字库（仅收录 OFL 授权的桌面字体），涵盖水瓶、环保、认证图标。 |
| **Material Symbols Outlined**（谷歌图标） | `MaterialSymbols/` (`MaterialSymbolsOutlined[...].ttf`) | Google Icons · [google/material-design-icons](https://github.com/google/material-design-icons) | `Apache 2.0` | 无 RFN 限制 | 极简线性矢量图标字体，支持输入英文连字词（如 `eco`、`recycling`）直出图标。 |
| **Noto Color Emoji**（彩色矢量 Emoji） | `NotoColorEmoji/` (`NotoColorEmoji-Regular.ttf`) | Google Fonts · [google/fonts (ofl/notocoloremoji)](https://github.com/google/fonts/tree/main/ofl/notocoloremoji) | `SIL OFL 1.1` | 无 | 现代 COLRv1 彩色矢量 Emoji，无损缩放，适合新媒体海报与社交营销物料（传统印厂交付前建议转曲或高精度栅格化）。 |
| **STIX Two Math**（数学公式体） | `STIXTwoMath/` (`STIXTwoMath-Regular.ttf`) | Google Fonts · [google/fonts (ofl/stixtwomath)](https://github.com/google/fonts/tree/main/ofl/stixtwomath) | `SIL OFL 1.1` | `STIX` | 国际科研/数学排版标准公式字体（含 4,600+ 符号），适合科研成分表与技术手册。 |

---

## 三、 为何仍主动排除“闭源企业免费商用字体”

市场上部分高频流传的免费商用字体（如**阿里巴巴普惠体、OPPO Sans、HarmonyOS Sans、MiSans、优设标题黑、部分闭源站酷字体**），虽然声明可免费用于商业宣传，但均属于**闭源授权**而非标准开源字体：
* 不允许对字库文件本身进行二次开发或基于修改字形重制开源字体包；
* 授权解释权归发布企业所有，未来新版本条款可能随企业法务政策收紧。
* 若在绝对零法务灰区的原则下从事商业饮料罐大批量生产与设计二次加工，上述 **132 个纯开源字体家族** 是最安全、最自由的基石选择。

> **开源边界客观说明**：在纯正的 `SIL OFL 1.1` 中文开源字库生态中，传统“魏碑”与高成熟度简体全覆盖“汉隶”仍属行业性稀缺空白（网络上常见的部分早年免费魏碑/隶书存在版权归属争议或未采用明确开源协议，本库已严格排除）。目前库内通过带隶意笔画设计的**寒蝉宽黑体（Chill K Sans）**与常用字高覆盖的战国古篆**敬峰中山王篆（JFZSKSealScript，91/105）**作了最大限度补充。

---

## 四、 印前交付检查清单（Pre-flight Checklist）

1. **大字转曲（Create Outlines）**：发给饮料罐印厂（易拉罐金属印制、收缩膜套标印刷）的 `.ai` / `.pdf` 文件，**务必将全部文字与矢量图标字体转曲**（若使用 `Noto Color Emoji` 彩色字库且部分传统印前 RIP 不支持 COLRv1，请在导出 PDF/印刷前预先转为 CMYK 高精度位图或拆分矢量图层），避免印厂缺字替换导致印刷事故。
2. **小字可读性与生僻字兜底**：饮料罐背面配料表与营养成分表多印刷于弧面金属或高反光热缩膜上，建议正文最小字号不低于 **5.5pt 至 6pt**，优先选用 `思源黑体 CN Regular/Medium`、`霞鹜新晰黑` 或 `更纱黑体 UI SC`；遇到极其冷僻的人名/地名/古茶名缺字时，使用 `Plangothic P1 + P2`（遍黑体）或 `一点明朝体（I.Ming）` 进行字体栈兜底。使用 `ExtraLight`/`Light` 纤细字重时建议适当放大字号或提高对比度，避免印刷糊版或断线。
3. **繁体/日系基准字库与预览版复核**：`ButTaiwan` 台湾开源家族（源石/源样/源云/源流/源泉）、`粉圆体`（测试集 `77/105`）、日系字库（`Dela Gothic One` / `Yuji Syuku` / `Kaisei Decol` / `Hachi Maru Pop` / `M PLUS Rounded 1c`，约 `68～73/105`）、`敬峰中山王篆`（`91/105`）与 `清松手写体 2号`、`朱雀仿宋（v0.212）` 在最终交付印厂前，务必用设计稿实际全部汉字目视检查一遍（例如实测发现清松 2 号缺“气”字，此时应改用清松 1 号或由设计师补字转曲）。
