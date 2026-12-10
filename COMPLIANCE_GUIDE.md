# 商业广告与饮料罐包装开源商用字体合规手册

> 本目录所有归档字体均经过官方源码仓库与 `LICENSE` 原文逐一核验，**100% 符合纯开源商用协议标准（SIL OFL 1.1 / 自由软件许可）**，无任何“闭源免费商用”字体或协议模糊字库混入。

---

## 一、 实体商品包装（饮料罐）与商业广告法务红线速查

针对**饮料罐大规模生产印刷、户外/线上商业广告、电商详情页及品牌联名物料**，使用本库字体遵循以下合规边界：

| 商业行为 | 是否合法允许 | 核心条款与实操建议 |
| :--- | :--- | :--- |
| **饮料罐/瓶身大批量印刷** | ✅ 完全允许 | `SIL OFL 1.1` 与 M+ 自由软件许可均不限制商业用途、不限制实体商品印数、不收取版税。 |
| **商业广告海报、视频、电商 Banner** | ✅ 完全允许 | 可直接作为核心文案、促销标语字体，用于线上线下商业投放。 |
| **瓶身是否必须标注字体版权说明** | ❌ 无需标注 | 印刷在饮料罐上的图文属于“基于字体生成的静态设计成品”，而非“分发字体软件本身”，无需在罐体印刷字体出处或协议全文。 |
| **设计师将文字转曲后微调笔画** | ✅ 允许修改 | 允许将字形转曲后进行连笔、拉长、倾斜、特效描边等艺术加工；若对外分发修改后的**字体安装包（.ttf/.otf）**，则不得沿用原保留字体名（RFN）且须继续以相同 OFL 1.1 协议开源。 |
| **直接作为商标（Logo）注册** | ⚠️ 需二次设计 | 开源协议允许商用，但标准电脑字库字形通常因缺乏“显著性”不易通过文字商标实质审查，且不得抢注保留字体名（如 `Source`、`得意黑`、`Smiley`、`霞鹜`）。若用于主商标，建议对转曲字形进行大幅原创艺术重构。 |
| **将字体文件嵌入网页（Webfont）/App 分发** | ✅ 允许嵌入 | 可打包用于品牌官网或小程序；若对外提供字体文件下载或软件内置分发，必须在同级附带对应目录中的 `LICENSE` / `OFL.txt` 原件。 |
| **单独出售字体文件本身** | 🚫 严格禁止 | `SIL OFL 1.1` 第 1 条明确禁止“单独售卖字体软件本身”，但随设计成品、实体饮料罐或商业软件捆绑销售完全合法。 |

---

## 二、 已归档精选纯开源字体全量清单（15 个家族）

> 全部文件存放于 `fonts/` 对应风格子目录中，每个子目录均已随附从官方仓库同步拉取的 `LICENSE` / `OFL.txt` 原件以备法务审计留档。

### 01. 强冲击力展示 / 标题体（`fonts/01-display-title/`）
适合饮料罐正面主品名、核心卖点大字、广告弹窗大标题与视觉冲击排版。

| 字体名称 | 目录与核心归档文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **得意黑**<br>Smiley Sans | `fonts/01-display-title/SmileySans/`<br>`SmileySans-Oblique.otf` / `.ttf` | `v2.0.1`<br>[atelier-anchor/smiley-sans](https://github.com/atelier-anchor/smiley-sans) | `SIL OFL 1.1` | `Smiley`, `得意黑` | 现代窄斜体，自带速度感与潮流张力，非常适合气泡水、运动饮料、潮饮主品名与促销大字。 |
| **未来荧黑（简体）**<br>Glow Sans SC | `fonts/01-display-title/GlowSansSC/`<br>`Normal` (Regular 至 Heavy) + `Condensed` (Bold 至 Heavy) | `v0.93`<br>[welai/glow-sans](https://github.com/welai/glow-sans) | `SIL OFL 1.1`（字库本体）<br>`MIT`（构建脚本） | 继承自思源黑体（`Source`） | **极力推荐 Condensed Heavy**，窄高厚重几何感，竖排或横排印在瘦高摩登罐正面极具货架辨识度。 |
| **霞鹜漫黑**<br>LXGW Marker Gothic | `fonts/01-display-title/LxgwMarkerGothic/`<br>`LXGWMarkerGothic-Regular.ttf` | `v1.013`<br>[lxgw/LxgwMarkerGothic](https://github.com/lxgw/LxgwMarkerGothic) | `SIL OFL 1.1` | 无额外新增 RFN | 模拟马克笔手绘的粗黑体，笔画活泼有漫画感，适合果汁汽水、年轻二次元联名或趣味广告文案。 |
| **Anton**（西文配字） | `fonts/01-display-title/Anton/`<br>`Anton-Regular.ttf` | Google Fonts<br>[google/fonts (ofl/anton)](https://github.com/google/fonts/tree/main/ofl/anton) | `SIL OFL 1.1` | 无 | 超粗无衬线窄体（纯英文/数字），印在罐身做 `SODA`、`ENERGY`、`330ML` 等视觉锚点极具冲击力。 |
| **Bebas Neue**（西文配字） | `fonts/01-display-title/BebasNeue/`<br>`BebasNeue-Regular.ttf` | `dharmatype` / Google Fonts<br>[dharmatype/Bebas-Neue](https://github.com/dharmatype/Bebas-Neue) | `SIL OFL 1.1` | 无 | 全大写硬核工业窄体（纯英文/数字），非常适合 `ZERO SUGAR`、`SPARKLING`、成分参数标签大字。 |

### 02. 现代极简无衬线体（`fonts/02-modern-sans/`）
适合配料表、营养成分表、极简风苏打水/冷泡茶包装、品牌副标题与严谨说明信息。

| 字体名称 | 目录与核心归档文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **思源黑体 CN**<br>Source Han Sans CN | `fonts/02-modern-sans/SourceHanSansCN/`<br>`Regular` / `Medium` / `Bold` / `Heavy` | `2.005R`<br>[adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | `SIL OFL 1.1` | `Source` | 符合中国大陆国标简体规范与标点排版，生僻配料名绝不缺字；`Regular` 做配料表极清晰，`Heavy` 可兼作极简风主标。 |
| **更纱黑体 UI SC**<br>Sarasa UI SC | `fonts/02-modern-sans/SarasaGothicSC/`<br>`Regular` / `SemiBold` / `Bold` | `v1.0.44`<br>[be5invis/Sarasa-Gothic](https://github.com/be5invis/Sarasa-Gothic) | `SIL OFL 1.1` | 无额外 RFN（含 Inter 与 Source 版权声明） | 融合 Iosevka、Inter 与思源黑体优势，中英数字等比混排极为工整，非常适合能量饮料、科技功能水参数表。 |

### 03. 国潮 / 手写 / 圆润艺术体（`fonts/03-handwriting-rounded/`）
适合新中式茶饮、水果汽水、乳茶酸奶、游戏联名与亲和力品牌表达。

| 字体名称 | 目录与核心归档文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **霞鹜文楷**<br>LXGW WenKai | `fonts/03-handwriting-rounded/LxgwWenKai/`<br>`Regular` / `Medium` | `v1.530`<br>[lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | `SIL OFL 1.1` | `霞鹜`, `霞鶩`, `落霞孤鹜`, `落霞孤鶩`, `LXGW`（含附加允许） | 兼具楷书温润笔意与现代高识别度，新中式纯茶、风味花茶、国潮文创饮品包装与海报口碑首选。 |
| **寒蝉半圆体（全圆家族）**<br>ChillRoundM | `fonts/03-handwriting-rounded/ChillRound/`<br>`ChillRoundM.otf` / `.ttf` | `v1.805`<br>[Warren2060/ChillRound](https://github.com/Warren2060/ChillRound) | `SIL OFL 1.1` | `ChillRoundF`, `ChillRoundM` | 基于圆体补全简体字集，边角圆润软萌但不臃肿，适合鲜果乳饮、风味苏打、温和亲民风格产品线。 |
| **源泉圆体**<br>GenSenRounded2 TW | `fonts/03-handwriting-rounded/GenSenRounded/`<br>`GenSenRounded2TW-B` / `-H` | `v2.100`<br>[ButTaiwan/gensen-font](https://github.com/ButTaiwan/gensen-font) | `SIL OFL 1.1` | `Source`（继承自思源黑体） | `Heavy` 字重极其饱满 Q 弹，作果汁爆品大字吸睛度极高；注意该版本偏传统繁/日字形标准，大陆简体超冷僻字需印前复核。 |
| **俐方体11号**<br>Cubic 11 | `fonts/03-handwriting-rounded/Cubic11/`<br>`Cubic_11.ttf` | `v1.500`<br>[ACh-K/Cubic-11](https://github.com/ACh-K/Cubic-11) | 自由软件商用许可<br>（`OFL.txt` 实质为 M+ 自由许可） | 无限制 | 11x11 复古点阵像素字体，非常适合电竞能量饮料、像素游戏 IP 联名罐、复古怀旧汽水专题广告。 |

### 04. 经典衬线 / 复古人文体（`fonts/04-serif-classic/`）
适合冷萃咖啡、精酿啤酒、高端气泡水、国风茶酒与典雅礼品装。

| 字体名称 | 目录与核心归档文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **思源宋体 CN**<br>Source Han Serif CN | `fonts/04-serif-classic/SourceHanSerifCN/`<br>`Regular` / `SemiBold` / `Bold` / `Heavy` | `2.003R`<br>[adobe-fonts/source-han-serif](https://github.com/adobe-fonts/source-han-serif) | `SIL OFL 1.1` | `Source` | 大陆规范字形，文化底蕴与高级感兼具；`Heavy` 超粗宋体做精酿或精品黑咖大标极具视觉重量。 |
| **寒蝉正楷**<br>ChillKai | `fonts/04-serif-classic/Chillkai/`<br>`ChillKai.ttf` | `v2.000`<br>[Warren2060/Chillkai](https://github.com/Warren2060/Chillkai) | `SIL OFL 1.1` | 无额外新增 RFN | 比文楷更具传统毛笔楷书提按风骨，适合传统凉茶、风味米酒、国风礼盒装品名题字。 |
| **源流明体**<br>GenRyuMin2 TW | `fonts/04-serif-classic/GenRyuMin/`<br>`GenRyuMin2TW-SB` / `-B` | `v2.100`<br>[ButTaiwan/genryu-font](https://github.com/ButTaiwan/genryu-font) | `SIL OFL 1.1` | `Source`（继承自思源宋体） | 相比思源宋体，横笔末端收细、比例更修长，极具民国/昭和复古铅字书卷味，适合复古风味饮品包装。 |
| **朱雀仿宋（技术预览版）**<br>Zhuque Fangsong | `fonts/04-serif-classic/ZhuqueFangsong/`<br>`ZhuqueFangsong-Regular.ttf` | `v0.212`<br>[TrionesType/zhuque](https://github.com/TrionesType/zhuque) | `SIL OFL 1.1` | 无额外新增 RFN | 仿宋雕版印刷美感，适合冷萃茶品、手冲咖啡风味卡与诗意副标；因属 `v0.212` 预览版，印前需确认所用全部汉字均有字形。 |

---

## 三、 常见“免费商用”但非纯开源字体避坑对照表（已主动排除）

在商用找字过程中，以下高频推荐字体**虽然标称“免费商用”，但并非严格意义上的开源字体（或不满足 OFL/MIT/Apache 基线）**，故本库已主动排除。若后续确需混用，请务必自行审查官网授权条款：

1. **阿里巴巴普惠体 / OPPO Sans / HarmonyOS Sans / MiSans**：
   * **性质**：企业闭源免费商用字库，**非开源字体**。
   * **风险点**：官方授权通常**禁止修改字体软件或对原字形进行衍生软件二次分发**，部分厂商协议要求不可单独提取字形重制为另一套字库；用于纯印刷虽通常免费，但远不如 `SIL OFL 1.1` 彻底自由无束缚。
2. **优设标题黑 / 站酷系列（高端黑、快乐体、文艺体等）**：
   * **性质**：设计平台/企业发布的免费商用字库，**未采用标准开源许可证**。
   * **风险点**：无标准化 `OFL` / `MIT` 国际条款约束，后续版本条款变更或字形微调转曲后的衍生界定不如标准开源协议清晰。
3. **霞鹜新晰黑（LXGW Neo XiHei）**：
   * **性质**：开源字体，采用 **`IPA Font License Agreement v1.0`**。
   * **风险点**：虽属公认开源协议，但 IPA 协议包含“修改分发必须提供可还原回原字体的差分程序”等特殊技术义务，且不在本次确立的 `SIL OFL 1.1 / Apache 2.0 / MIT` 白名单中，故选用同属 `SIL OFL 1.1` 的**更纱黑体**与**思源黑体**替代。

---

## 四、 印前交付检查清单（Pre-flight Checklist）

1. **大字转曲（Create Outlines）**：发给饮料罐印厂（易拉罐金属印制、收缩膜套标印刷）的 `.ai` / `.pdf` 文件，**务必将全部文字转曲**，避免印厂缺字替换导致印刷事故。
2. **小字可读性**：饮料罐背面配料表与营养成分表多印刷于弧面金属或高反光热缩膜上，建议正文最小字号不低于 **5.5pt 至 6pt**，优先选用 `思源黑体 CN Regular/Medium` 或 `更纱黑体 UI SC`，避免使用过细的 `Light` 或艺术手写体印配料表。
3. **跨文混排基准**：当使用 `Anton` 或 `Bebas Neue` 搭配中文大标题时，注意在排版软件中手动微调西文与汉字的基线偏移（Baseline Shift）及字距，确保视觉重心对齐。
