# 商业广告与饮料罐包装开源商用字体合规手册（293 家族全量版）

> 本目录所有归档字体均经过官方源码仓库与 `LICENSE` / `OFL.txt` 原文逐一核验，**100% 符合纯开源商用协议标准（`SIL OFL 1.1` / `Apache 2.0` / `MIT` / `ISC` / `The Unlicense` / `M+ 自由许可` / `IPA Font License v1.0`）**，坚决不混入任何“闭源免费商用”字体或协议模糊字库。

---

## 一、 实体商品包装（饮料罐）与商业广告法务红线速查

针对**饮料罐大规模生产印刷、户外/线上商业广告、电商详情页及品牌联名物料**，使用本库 **293 个字体家族（475 个字体文件）** 遵循以下合规边界：

| 商业行为 | 是否合法允许 | 核心条款与实操建议 |
| :--- | :--- | :--- |
| **饮料罐/瓶身大批量印刷** | ✅ 完全允许 | 收录的所有协议（含 `SIL OFL 1.1`、`Apache 2.0`、`MIT`、`ISC`、`IPA v1.0`、`The Unlicense`、`M+`）均不限制商业用途、不限制印数、零版税。 |
| **商业广告海报、视频、电商 Banner** | ✅ 完全允许 | 可直接作为核心文案、促销标语字体，用于线上线下商业投放。 |
| **瓶身是否必须标注字体版权说明** | ❌ 无需标注 | 印刷在饮料罐上的图文属于“静态设计成品”，而非“分发字体软件本身”，无需在罐体印刷字体出处或协议全文。 |
| **设计师将文字转曲后微调笔画** | ✅ 允许修改 | 允许将字形转曲后进行连笔、拉长、特效描边等艺术加工。若对外分发修改后的**字体安装包（.ttf/.otf）**，则：`OFL 1.1` 不得沿用保留字体名（RFN）且须同协议开源；`IPA v1.0` 须更改字体名并遵守衍生声明要求。 |
| **直接作为商标（Logo）注册** | ⚠️ 需二次设计 | 标准字库字形通常因缺乏“显著性”不易通过文字商标实质审查，且不得抢注保留字体名（如 `Source`、`得意黑`、`Smiley`、`霞鹜`）。若用于主商标，建议对转曲字形进行大幅原创艺术重构。 |
| **将字体文件嵌入网页（Webfont）/App 分发** | ✅ 允许嵌入 | 可打包用于品牌官网或小程序；对外分发字体文件时，须在同级附带对应目录中的 `LICENSE` / `OFL.txt` 原件。 |
| **单独出售字体文件本身** | 🚫 严格禁止 | `SIL OFL 1.1` 第 1 条明确禁止“单独售卖字体软件本身”；`IPA v1.0` 亦对单独分发有严格限制（仅允许 `The Unlicense` 公共领域字体无限制分发，但仍不建议单独售卖字库）。 |

### 本库协议分布特别提示
* **`SIL OFL 1.1`**（269 个家族）：开源字体黄金标准，允许商业印刷、广告、嵌入与二次设计，仅限制“不可单独卖字体软件”与“衍生字体不可用保留名”。其中 `FontAwesomeFree` 仅对其字体文件采用 `SIL OFL 1.1`（其官网另行分发的独立 SVG/JS 采用 CC BY 4.0，本库仅收录 `OFL` 授权的 `.otf` 字体文件）；`Weather Icons` 字体文件采用 `SIL OFL 1.1`、配套 CSS 代码采用 `MIT`（本库仅收录 `.ttf` 字体文件并留档官方授权声明）。
* **`Apache License 2.0`**（`Luckiest Guy`、`Permanent Marker`、`Roboto Slab`、`Material Symbols`、`Syncopate`、`Chewy`、`Ultra`、`Special Elite`、`Satisfy`，共 9 个家族）：极度宽松的通用开源协议，无保留字体名（RFN）限制，商业与衍生使用极其自由。
* **`IPA Font License v1.0`**（`霞鹜新晰黑`、`霞鹜新致宋 Plus`、`霞鹜铭心宋`、`一点明朝体`，共 4 个家族）：日本 IPA 制定的公认开源字体协议。**用于商业广告、饮料罐印刷完全免费合法**；仅当你想修改该字库软件本身并作为新字库软件对外发布时，必须遵守协议中“不能与原名冲突且需保证受众可还原原字形”的技术条款。
* **`MIT License`**（`Fluent System Icons`、`Phosphor Icons`、`Tabler Icons`、`Symbols Nerd Font`、`Bootstrap Icons`、`Boxicons`、`Devicon`、`Ionicons`，共 8 个家族）：极其宽松的标准 OSI 开源许可，商业印刷、网页嵌入及衍生重构均无限制，无保留字体名（RFN）限制，随源码或字体包分发时保留原版权声明与 `LICENSE` 即可。其中 `Symbols Nerd Font` 聚合多套标准开源图标集（均属 `SIL OFL 1.1` / `MIT` / `Apache 2.0` 零争议白名单），按上游主仓 `MIT` 许可随附 `LICENSE` 原件分发；`Devicon` 内含的第三方品牌图标仅限用于指向对应技术产品，勿用作自有品牌商标。
* **`ISC License`**（`Lucide Icons`，共 1 个家族，内含部分衍生自 Feather 的 `MIT` 图标）：与 MIT 同等极度宽松的标准 OSI 开源许可，无 RFN 限制，商业应用与修改自由度极高。
* **`The Unlicense / Public Domain`**（`汇文明朝体 Plus`，1 个家族）：放弃版权进入公共领域，商业印刷、广告与任意再创作均无任何限制。
* **`M+ 自由软件许可`**（`俐方体11号`，1 个家族）：在其 `OFL.txt` 内文中授予无限商业/非商业使用、复制、修改与分发权限。

---

## 二、 已归档纯开源字体全量清单（293 个家族）

> 全部文件按 8 大正交形态分类存放于 `fonts/` 对应子目录中，每个子目录均已随附从官方仓库同步拉取的 `LICENSE` / `OFL.txt` 原件以备法务审计留档。

<!-- AUTO-GENERATED:COMPLIANCE-TABLES:START -->
### 01 现代无衬线与 UI 正文（`fonts/01-sans-modern/`，共 35 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Andika**（启蒙易读） | `Andika/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | `v6.101` · [google/fonts (ofl/andika)](https://github.com/google/fonts/tree/main/ofl/andika) | `SIL OFL 1.1` | `Andika`, `SIL` | SIL 国际打造的识字与易读无衬线家族，采用贴近手写习惯的单层 a/g，适合儿童产品包装与国际多语种说明。 |
| **Archivo Narrow**（西文极窄） | `ArchivoNarrow/` (`[wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/archivonarrow)](https://github.com/google/fonts/tree/main/ofl/archivonarrow) | `SIL OFL 1.1` | `Archivo` | 高密度紧凑无衬线（含斜体），适合窄栏配料表与营养标签英文。 |
| **Atkinson Hyperlegible Next**（无障碍） | `AtkinsonHyperlegibleNext/` (`[wght]`, `Italic[wght].ttf`) | `v2.001` · [google/fonts (ofl/atkinsonhyperlegiblenext)](https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegiblenext) | `SIL OFL 1.1` | 无 | 盲文研究所出品，极致区分易混字符（`1/l/I`、`0/O`），最适合产品说明书、医药/食品警示标与低视力友好物料。 |
| **寒蝉高黑体** ChillGSans | `ChillGSans/` (`ChillGSans_Medium.otf`) | `v1.102` · [Warren2060/ChillGSans](https://github.com/Warren2060/ChillGSans) | `SIL OFL 1.1` | 无额外 RFN | 融合未来荧黑与 Cabin 手写感的瘦高现代黑体，瓶身窄栏标签与极简副标佳选。 |
| **寒蝉云墨黑** | `ChillYunmoGothic/` (`ChillYunmoGothicMedium.otf`) | `main` · [Warren2060/ChillYunmoGothic](https://github.com/Warren2060/ChillYunmoGothic) | `SIL OFL 1.1` | 无 | 27,190 字形，常用简体 `105/105` 全覆盖；圆角处理使黑体更柔和亲和，适合奶饮与轻食包装。 |
| **昭源黑体** Chiron Hei HK | `ChironHeiHK/` (`[wght]`, `Italic[wght].ttf`) | `v2.609` · [chiron-fonts/chiron-hei-hk](https://github.com/chiron-fonts/chiron-hei-hk) | `SIL OFL 1.1` | 无 | 传承印刷骨架的无极可变高品质中文黑体，现代极简包装与专业导视正文基石。 |
| **朱古力黑体** Chocolate Classical Sans | `ChocolateClassicalSans/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/chocolateclassicalsans)](https://github.com/google/fonts/tree/main/ofl/chocolateclassicalsans) | `SIL OFL 1.1` | 无 | 传承传统印刷骨架的现代人文无衬线，正文阅读温润清晰。 |
| **DM Sans**（极简低对比几何） | `DMSans/` (`[opsz,wght]`, `Italic[opsz,wght].ttf`) | Google Fonts · [google/fonts (ofl/dmsans)](https://github.com/google/fonts/tree/main/ofl/dmsans) | `SIL OFL 1.1` | 无 | 小字号极度清晰的低对比度几何无衬线双轴可变体，极简包装副标与说明佳选。 |
| **Figtree** | `Figtree/` (`Figtree-Italic[wght].ttf`, `Figtree[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/figtree)](https://github.com/google/fonts/tree/main/ofl/figtree) | `SIL OFL 1.1` | 无 | 比纯几何体多一份人文温度，适合面向大众消费品与数字产品的友好英文正文。 |
| **Geist**（Vercel 现代极简） | `Geist/` (`[wght]`, `Italic[wght].ttf`) | `v1.10.0` · [vercel/geist-font](https://github.com/vercel/geist-font) | `SIL OFL 1.1` | 无 | 受瑞士排版启发的当代极简主义可变无衬线，干净克制，适合科技品牌与 UI。 |
| **源样黑体** GenYoGothic2 TW | `GenYoGothic/` (`R`, `B`, `H.otf`) | `v2.100` · [ButTaiwan/genyog-font](https://github.com/ButTaiwan/genyog-font) | `SIL OFL 1.1` | `Source` (继承) | 带有传统印刷喇叭口微调的黑体，既有现代清晰度又带一丝温和复古味。 |
| **Hanken Grotesk** | `HankenGrotesk/` (`HankenGrotesk-Italic[wght].ttf`, `HankenGrotesk[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/hankengrotesk)](https://github.com/google/fonts/tree/main/ofl/hankengrotesk) | `SIL OFL 1.1` | 无 | 兼具瑞士克制美感与数字产品易读性，大小字号均表现稳健。 |
| **IBM Plex Sans**（工业人文） | `IBMPlexSans/` (`[wdth,wght]`, `Italic[wdth,wght].ttf`) | Google Fonts · [google/fonts (ofl/ibmplexsans)](https://github.com/google/fonts/tree/main/ofl/ibmplexsans) | `SIL OFL 1.1` | `Plex` | IBM 开源企业级双轴可变无衬线，理性精确，适合专业产品手册与科研包装。 |
| **Inclusive Sans**（无障碍） | `InclusiveSans/` (`InclusiveSans-Italic[wght].ttf`, `InclusiveSans[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/inclusivesans)](https://github.com/google/fonts/tree/main/ofl/inclusivesans) | `SIL OFL 1.1` | 无 | 开放字怀与清晰字符区分度，提升小字号与弱光环境下的英文可读性。 |
| **Instrument Sans** | `InstrumentSans/` (`InstrumentSans-Italic[wdth,wght].ttf`, `InstrumentSans[wdth,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/instrumentsans)](https://github.com/google/fonts/tree/main/ofl/instrumentsans) | `SIL OFL 1.1` | 无 | 与库内 `Instrument Serif` 同门绝配，适合现代品牌双语视觉体系。 |
| **Inter**（西文） | `Inter/` (`Regular`, `SemiBold`, `Bold`, `Variable`) | `v4.1` · [rsms/inter](https://github.com/rsms/inter) | `SIL OFL 1.1` | `Inter` | 极简界面与小字号识别度标杆级无衬线，数字与参数表极清晰。 |
| **Lexend**（阅读无障碍） | `Lexend/` (`Lexend[wght].ttf`) | `v1.007` · [google/fonts (ofl/lexend)](https://github.com/google/fonts/tree/main/ofl/lexend) | `SIL OFL 1.1` | `RevReading Lexend` | 科学实验优化字距与字怀宽度的可读性字体，适合长段英文说明书、营养科普折页与儿童阅读物料。 |
| **霞鹜 975 黑体** | `Lxgw975Hei/` (`LXGW975HeiSC-400W.ttf`, `LXGW975HeiSC-700W.ttf`) | `26.06.20` · [lxgw/975Hei](https://github.com/lxgw/975Hei) | `SIL OFL 1.1` | `霞鹜`, `落霞孤鹜`, `LXGW` | 30,849 字形，覆盖标准 `400W` 与粗体 `700W` 双字重；现代利落，适合配料表与品牌手册。 |
| **霞鹜新晰黑** LXGW Neo XiHei | `LxgwNeoXiHei/` (`LXGWNeoXiHei.ttf`) | `v1.309` · [lxgw/LxgwNeoXiHei](https://github.com/lxgw/LxgwNeoXiHei) | `IPA Font License v1.0` | 遵守 IPA 改名条款 | 清爽柔和的人文无衬线黑体，适合极简风纯茶、气泡水包装副标与正文。 |
| **Manrope**（西文半几何） | `Manrope/` (`Manrope[wght].ttf`) | Google Fonts · [google/fonts (ofl/manrope)](https://github.com/google/fonts/tree/main/ofl/manrope) | `SIL OFL 1.1` | 无 | 半几何现代感与柔和弧度兼备的可变无衬线，数字识别度极强，适合数据面板。 |
| **猫啃什锦黑** | `MaokenAssortedSans/` (`MaokenAssortedSans.ttf`) | `v1.70` · [maoken-fonts/MaokenAssortedSans](https://github.com/maoken-fonts/MaokenAssortedSans) | `SIL OFL 1.1` | `Assorted`, `什锦` | 32,598 字形，常用简体 `105/105` 全覆盖；注意修改并对外分发字库时须遵守保留名规则。 |
| **Montserrat**（西文） | `Montserrat/` (`Montserrat[wght].ttf`) | Google Fonts · [google/fonts (ofl/montserrat)](https://github.com/google/fonts/tree/main/ofl/montserrat) | `SIL OFL 1.1` | `Montserrat` | 全球极简商业包装最常用的几何无衬线西文，搭配各类中文黑体均十分协调。 |
| **Open Sans**（西文人文无衬线） | `OpenSans/` (`[wdth,wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/opensans)](https://github.com/google/fonts/tree/main/ofl/opensans) | `SIL OFL 1.1` | 无 | 宽窄/字重双轴可变人文无衬线（含斜体），欧美包装正文标杆。 |
| **Outfit**（西文极简品牌） | `Outfit/` (`Outfit[wght].ttf`) | Google Fonts · [google/fonts (ofl/outfit)](https://github.com/google/fonts/tree/main/ofl/outfit) | `SIL OFL 1.1` | 无 | 结构干练均衡的现代品牌几何可变体，数字与大写比例极佳，适合极简标识包装。 |
| **遍黑体 P1+P2** Plangothic | `Plangothic/` (`P1-Regular.ttf`, `P2-Regular.ttf`) | `V2.9.5795` · [Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic-Project) | `SIL OFL 1.1` | `Plangothic`, `遍黑体` | 覆盖 Unicode CJK 扩展 A 至 I 区超十万字，专治冷僻人名/古茶名缺字。 |
| **Plus Jakarta Sans**（几何 UI） | `PlusJakartaSans/` (`[wght]`, `Italic[wght].ttf`) | Google Fonts · [google/fonts (ofl/plusjakartasans)](https://github.com/google/fonts/tree/main/ofl/plusjakartasans) | `SIL OFL 1.1` | 无 | 兼具几何干练与人文亲和力的现代可变无衬线，高端消费品牌与数字产品首选。 |
| **Poppins**（西文纯几何） | `Poppins/` (`Light`, `Regular`, `Medium`, `SemiBold`, `Bold`, `Black.ttf`) | Google Fonts · [google/fonts (ofl/poppins)](https://github.com/google/fonts/tree/main/ofl/poppins) | `SIL OFL 1.1` | 无 | 全球高频纯圆形几何无衬线家族，亲和现代，适合各类快消英文副标与品名。 |
| **Pretendard**（韩系现代 UI） | `Pretendard/` (`Regular`, `SemiBold`, `Bold.otf`) | `v1.3.9` · [orioncactus/pretendard](https://github.com/orioncactus/pretendard) | `SIL OFL 1.1` | `Pretendard` | 韩文与拉丁几何高度协调的开源 UI 黑体，韩系极简饮品与美妆首选。 |
| **Readex Pro**（阅读优化） | `ReadexPro/` (`ReadexPro[HEXP,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/readexpro)](https://github.com/google/fonts/tree/main/ofl/readexpro) | `SIL OFL 1.1` | `RevReading Lexend` | 含字重与字展（`HEXP`）双可变轴，显著缓解小字号英文长段落视觉疲劳。 |
| **更纱黑体 UI SC** Sarasa UI SC | `SarasaGothicSC/` (`Regular`, `SemiBold`, `Bold`) | `v1.0.44` · [be5invis/Sarasa-Gothic](https://github.com/be5invis/Sarasa-Gothic) | `SIL OFL 1.1` | 无额外 RFN | 中英数字混排极为工整，适合电解质水、科技感饮品成分参数表。 |
| **Schibsted Grotesk** | `SchibstedGrotesk/` (`SchibstedGrotesk-Italic[wght].ttf`, `SchibstedGrotesk[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/schibstedgrotesk)](https://github.com/google/fonts/tree/main/ofl/schibstedgrotesk) | `SIL OFL 1.1` | 无 | 拥有强烈几何辨识度与极佳屏幕清晰度，标题与正文均出彩。 |
| **Sora**（西文科技无衬线） | `Sora/` (`Sora[wght].ttf`) | Google Fonts · [google/fonts (ofl/sora)](https://github.com/google/fonts/tree/main/ofl/sora) | `SIL OFL 1.1` | 无 | 字面开阔且带微几何方圆特征的现代可变体，科技硬件与功能性饮品视觉首选。 |
| **思源黑体 CN** Source Han Sans CN | `SourceHanSansCN/` (`ExtraLight`, `Light`, `Regular`, `Medium`, `Bold`, `Heavy`) | `2.005R` · [adobe-fonts/source-han-sans](https://github.com/adobe-fonts/source-han-sans) | `SIL OFL 1.1` | `Source` | 全字重齐备，零缺字风险；`ExtraLight`/`Light` 适合留白高级感，`Regular` 做配料表极清晰。 |
| **Space Grotesk**（西文） | `SpaceGrotesk/` (`SpaceGrotesk[wght].ttf`) | Google Fonts · [google/fonts (ofl/spacegrotesk)](https://github.com/google/fonts/tree/main/ofl/spacegrotesk) | `SIL OFL 1.1` | 无 | 带独特切角的几何科技无衬线西文，新消费与极简包装常用。 |
| **狮尾圆体 SC** Swei Gothic SC | `SweiGothicSC/` (`Regular`, `Bold.ttf`) | `v2.143` · [max32002/swei-gothic](https://github.com/max32002/swei-gothic) | `SIL OFL 1.1` | 无额外 RFN | 基于思源黑体移除冗笔并微圆角改造的简体黑体，包装与界面文案清爽利落。 |

### 02 经典衬线与时尚宋体（`fonts/02-serif-editorial/`，共 41 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Abril Fatface**（西文） | `AbrilFatface/` (`AbrilFatface-Regular.ttf`) | Google Fonts · [google/fonts (ofl/abrilfatface)](https://github.com/google/fonts/tree/main/ofl/abrilfatface) | `SIL OFL 1.1` | `Abril`, `Abril Fatface` | 极粗球形衬线广告体，强视觉存在感，非常适合复古西文饮品海报主标题。 |
| **Arvo**（西文粗衬线） | `Arvo/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | Google Fonts · [google/fonts (ofl/arvo)](https://github.com/google/fonts/tree/main/ofl/arvo) | `SIL OFL 1.1` | `Arvo` | 经典几何粗衬线四字重家族，醒目稳重适合食品及精酿副标。 |
| **Bodoni Moda**（高奢时尚衬线） | `BodoniModa/` (`[opsz,wght]`, `Italic[opsz,wght].ttf`) | Google Fonts · [google/fonts (ofl/bodonimoda)](https://github.com/google/fonts/tree/main/ofl/bodonimoda) | `SIL OFL 1.1` | 无 | 极高对比度现代时尚杂志双轴可变衬线，美妆护肤、起泡酒与时装大片英文标配。 |
| **仙人掌经典宋体** Cactus Classical Serif | `CactusClassicalSerif/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/cactusclassicalserif)](https://github.com/google/fonts/tree/main/ofl/cactusclassicalserif) | `SIL OFL 1.1` | 无 | 融合古典雕版韵味与现代印刷平衡感的高颜值宋体，国风礼盒佳选。 |
| **寒蝉端黑宋** ChillDuanHeiSong | `ChillDuanHeiSong/` (`ChillDuanHeiSongPro_Regular.otf`) | `v1.200` · [Warren2060/ChillDuanHeiSong](https://github.com/Warren2060/ChillDuanHeiSong) | `SIL OFL 1.1` | 无额外 RFN | 兼顾黑体粗壮骨架与宋体优雅饰角，比黑体雅致、比宋体硬朗。 |
| **寒蝉锦书宋** ChillJinshuSong | `ChillJinshuSong/` (`CompactRegular`, `WideRegular`, `Pro_Regular.otf`) | `GBv2.0` · [Warren2060/ChillJinshuSong](https://github.com/Warren2060/ChillJinshuSong) | `SIL OFL 1.1` | 无额外 RFN | 融合瘦金体骨架与宋体的清峻字形，极适合东方雅致茶饮与限量风味广告。 |
| **昭源宋体** Chiron Sung HK | `ChironSungHK/` (`[wght]`, `Italic[wght].ttf`) | `v1.024` · [chiron-fonts/chiron-sung-hk](https://github.com/chiron-fonts/chiron-sung-hk) | `SIL OFL 1.1` | 无 | 传承经典印刷骨架的无极可变现代宋体，兼顾长文阅读舒适度与高端品牌质感。 |
| **Cinzel**（西文） | `Cinzel/` (`Cinzel[wght].ttf`) | Google Fonts · [google/fonts (ofl/cinzel)](https://github.com/google/fonts/tree/main/ofl/cinzel) | `SIL OFL 1.1` | `Cinzel` | 源自古罗马碑铭的大写古典衬线，适合精酿啤酒与高端礼盒包装。 |
| **Cormorant Garamond**（细衬线） | `CormorantGaramond/` (`[wght]`, `Italic[wght].ttf`) | Google Fonts · [google/fonts (ofl/cormorantgaramond)](https://github.com/google/fonts/tree/main/ofl/cormorantgaramond) | `SIL OFL 1.1` | 无 | 修长锐利具法式浪漫感的可变衬线，精品花茶、红酒标与精致品牌故事长文首选。 |
| **DM Serif Display**（西文） | `DMSerifDisplay/` (`Regular`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/dmserifdisplay)](https://github.com/google/fonts/tree/main/ofl/dmserifdisplay) | `SIL OFL 1.1` | `Source` (继承) | 杂志感高对比度优雅展示衬线，冷萃咖啡、精酿酒标英文利器。 |
| **EB Garamond**（西文正文衬线） | `EBGaramond/` (`EBGaramond[wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/ebgaramond)](https://github.com/google/fonts/tree/main/ofl/ebgaramond) | `SIL OFL 1.1` | 无 | 复刻十六世纪经典活字，庄园咖啡与法式气泡水优雅长文佳选。 |
| **猫啃网风雅宋** | `FengYaSong/` (`MaoKenWangFengYaSong.ttf`) | `v1.30` · [maoken-fonts/fengyasong](https://github.com/maoken-fonts/fengyasong) | `SIL OFL 1.1` | 无 | 42,568 超大字形规模，常用简体 `105/105` 全覆盖；典雅耐看，极适合高端茶礼与文化出版。 |
| **源流明体** GenRyuMin2 TW | `GenRyuMin/` (`SB.otf`, `B.otf`) | `v2.100` · [ButTaiwan/genryu-font](https://github.com/ButTaiwan/genryu-font) | `SIL OFL 1.1` | `Source` (继承) | 横笔末端收细、比例修长，极具民国/昭和怀旧铅字书卷味。 |
| **源云明体** GenWanMin2 TW | `GenWanMin/` (`GenWanMin2TW-SB.otf`) | `v2.100` · [ButTaiwan/genwan-font](https://github.com/ButTaiwan/genwan-font) | `SIL OFL 1.1` | `Source` (继承) | 笔画交接处带有微晕墨水圆润感，模拟老式铅字印刷温暖怀旧风。 |
| **源样明体** GenYoMin2 TW | `GenYoMin/` (`SB.otf`, `B.otf`) | `v2.100` · [ButTaiwan/genyo-font](https://github.com/ButTaiwan/genyo-font) | `SIL OFL 1.1` | `Source` (继承) | 回归传统铅字印刷体骨架的明体，适用于复古饮品品牌故事长文。 |
| **Hina Mincho**（日系雏明朝） | `HinaMincho/` (`HinaMincho-Regular.ttf`) | `v1.100` · [google/fonts (ofl/hinamincho)](https://github.com/google/fonts/tree/main/ofl/hinamincho) | `SIL OFL 1.1` | 无 | 端庄温婉的日系复古明朝体（测试集 `5/7`、常用简体 `86/105`），印前需复核非日标汉字覆盖率。 |
| **汇文明朝体 Plus** HuiwenMincho | `HuiwenMincho/` (`HuiwenMincho-Plus-v2.1.ttf`) | `v2.1` · [SEKY443/HuiwenMincho-Plus](https://github.com/SEKY443/HuiwenMincho-Plus) | `The Unlicense` | 无限制（公共领域） | 还原上世纪五六十年代铅印复古质感，极具时代情怀的怀旧汽水与黑咖包装爆款。 |
| **Instrument Serif**（窄展示衬线） | `InstrumentSerif/` (`Regular`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/instrumentserif)](https://github.com/google/fonts/tree/main/ofl/instrumentserif) | `SIL OFL 1.1` | 无 | 修长紧凑的当代潮流杂志展示衬线，兼具复古胶片感与现代编辑杂志气质。 |
| **Italiana** | `Italiana/` (`Italiana-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/italiana)](https://github.com/google/fonts/tree/main/ofl/italiana) | `SIL OFL 1.1` | `Italiana` | 笔画极细，印刷于深底浅字或烫金工艺时建议适当控制最小字号避免断线。 |
| **Kaisei Decol**（日系装饰明朝） | `KaiseiDecol/` (`Regular`, `Medium`, `Bold.ttf`) | Google Fonts · [google/fonts (ofl/kaiseidecol)](https://github.com/google/fonts/tree/main/ofl/kaiseidecol) | `SIL OFL 1.1` | 无 | 笔画末端带小圆点饰角（`71/105`），兼具古雅与轻快时尚感。 |
| **解星特粗明朝** Kaisei Tokumin | `KaiseiTokumin/` (`Regular`, `Bold`, `ExtraBold.ttf`) | `v5.003` · [google/fonts (ofl/kaiseitokumin)](https://github.com/google/fonts/tree/main/ofl/kaiseitokumin) | `SIL OFL 1.1` | 无 | 横极细、竖极粗的强对比特明朝体（测试集 `5/7` 缺“纯开”，简体 `60/105`），专治美妆与杂志高对比时尚标题。 |
| **Libre Baskerville**（英伦衬线） | `LibreBaskerville/` (`[wght]`, `Italic[wght].ttf`) | Google Fonts · [google/fonts (ofl/librebaskerville)](https://github.com/google/fonts/tree/main/ofl/librebaskerville) | `SIL OFL 1.1` | `Libre Baskerville` | 经典 Baskerville 现代优化可变衬线，适合威士忌、英式红茶风味故事长文。 |
| **Literata**（图书衬线） | `Literata/` (`Literata-Italic[opsz,wght].ttf`, `Literata[opsz,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/literata)](https://github.com/google/fonts/tree/main/ofl/literata) | `SIL OFL 1.1` | 无 | 内置光学尺寸（`opsz`）与字重双可变轴，在电子屏与纸质印刷上均极为舒适耐读。 |
| **Lora**（西文正文衬线） | `Lora/` (`Lora[wght]`, `Lora-Italic[wght].ttf`) | Google Fonts · [google/fonts (ofl/lora)](https://github.com/google/fonts/tree/main/ofl/lora) | `SIL OFL 1.1` | `Lora` | 温润书卷感现代正文衬线，适合茶饮与葡萄酒风味故事正文。 |
| **霞鹜文楷明亮体 GB** LXGW Bright | `LxgwBright/` (`Regular`, `Medium`, `Italic.ttf`) | `v26.10.22` · [lxgw/LxgwBright](https://github.com/lxgw/LxgwBright) | `SIL OFL 1.1` | `霞鹜`, `LXGW` | 将西文人文衬线 Ysabeau 与霞鹜文楷 GB 完美混排，中英双语文化画册与品牌手册利器。 |
| **霞鹜铭心宋** LXGW Heart Serif | `LxgwHeartSerif/` (`LXGWHeartSerif.ttf`) | `v1.011` · [lxgw/LxgwHeartSerif](https://github.com/lxgw/LxgwHeartSerif) | `IPA v1.0` | 遵守 IPA 改名条款 | 衍生自日本心明朝体（简体 `105/105`），衬线端头圆润，文艺复古风味绝佳。 |
| **霞鹜新致宋 Plus** LXGW Neo ZhiSong Plus | `LxgwNeoZhiSong/` (`LXGWNeoZhiSongPlus.ttf`) | `v1.071` · [lxgw/LxgwNeoZhiSong](https://github.com/lxgw/LxgwNeoZhiSong) | `IPA v1.0` | 遵守 IPA 改名条款 | 清秀温和的人文现代宋体，大字书卷气足、小字阅读舒适。 |
| **Newsreader**（报刊光学衬线） | `Newsreader/` (`[opsz,wght]`, `Italic[opsz,wght].ttf`) | Google Fonts · [google/fonts (ofl/newsreader)](https://github.com/google/fonts/tree/main/ofl/newsreader) | `SIL OFL 1.1` | 无 | Production Type 打造的现代出版级可变衬线，长篇英文阅读质感出色。 |
| **Playfair Display**（西文） | `PlayfairDisplay/` (`PlayfairDisplay[wght].ttf`) | Google Fonts · [google/fonts (ofl/playfairdisplay)](https://github.com/google/fonts/tree/main/ofl/playfairdisplay) | `SIL OFL 1.1` | `Playfair Display` | 优雅高对比度现代衬线，精品冷萃咖啡、法式气泡水英文大字标配。 |
| **Prata** | `Prata/` (`Prata-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/prata)](https://github.com/google/fonts/tree/main/ofl/prata) | `SIL OFL 1.1` | 无 | 融合尖锐三角形衬线与优雅泪滴装饰，气质经典耐看。 |
| **Roboto Slab**（西文粗衬线） | `RobotoSlab/` (`RobotoSlab[wght].ttf`) | Google Fonts · [google/fonts (apache/robotoslab)](https://github.com/google/fonts/tree/main/apache/robotoslab) | `Apache 2.0` | 无 RFN 限制 | 现代机械埃及体可变字重，适合精品烘焙咖啡豆、美式零食与参数标题。 |
| **Rozha One** | `RozhaOne/` (`RozhaOne-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/rozhaone)](https://github.com/google/fonts/tree/main/ofl/rozhaone) | `SIL OFL 1.1` | 无 | 粗笔饱满厚重、细笔纤如发丝，用于大字号标题极具高级戏剧张力。 |
| **Shippori Mincho**（筑紫风明朝） | `ShipporiMincho/` (`Regular`, `Medium`, `SemiBold`, `Bold`, `ExtraBold.ttf`) | Google Fonts · [google/fonts (ofl/shipporimincho)](https://github.com/google/fonts/tree/main/ofl/shipporimincho) | `SIL OFL 1.1` | 无 | 优雅传统日系明朝体（测试集 `6/7`），笔画富有韵律，适合抹茶、清酒与日式礼盒。 |
| **思源宋体 CN** Source Han Serif CN | `SourceHanSerifCN/` (`ExtraLight`, `Light`, `Regular`, `SemiBold`, `Bold`, `Heavy`) | `2.003R` · [adobe-fonts/source-han-serif](https://github.com/adobe-fonts/source-han-serif) | `SIL OFL 1.1` | `Source` | 权威大陆标准宋体全字重；`ExtraLight`/`Light` 显纤细高级，`Heavy` 极具黑咖/精酿质感。 |
| **Source Serif 4**（西文正文衬线） | `SourceSerif4/` (`[opsz,wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/sourceserif4)](https://github.com/google/fonts/tree/main/ofl/sourceserif4) | `SIL OFL 1.1` | `Source` | 与思源宋体同门设计，双语品牌故事长文最佳西文正文衬线搭档。 |
| **Spectral** | `Spectral/` (`Spectral-Bold.ttf`, `Spectral-BoldItalic.ttf`, `Spectral-Italic.ttf` 等 5 文件) | `Google Fonts` · [google/fonts (ofl/spectral)](https://github.com/google/fonts/tree/main/ofl/spectral) | `SIL OFL 1.1` | 无 | 覆盖 `Regular`、`Italic`、`SemiBold`、`Bold`、`BoldItalic` 核心五款字重，比例修长优雅。 |
| **STIX Two Text**（西文学术衬线） | `STIXTwoText/` (`[wght]`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/stixtwotext)](https://github.com/google/fonts/tree/main/ofl/stixtwotext) | `SIL OFL 1.1` | `STIX` | 国际科学出版标准正文衬线，与 `STIX Two Math` 搭配做专业说明书。 |
| **狮尾四季春 SC** Swei Spring SC | `SweiSpringSC/` (`Regular`, `Bold.ttf`) | `v1.068` · [max32002/swei-spring](https://github.com/max32002/swei-spring) | `SIL OFL 1.1` | 无额外 RFN | 基于思源宋体简明化并微圆润收角改造的简体宋体，兼具文艺书卷气与现代清爽。 |
| **Yeseva One** | `YesevaOne/` (`YesevaOne-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/yesevaone)](https://github.com/google/fonts/tree/main/ofl/yesevaone) | `SIL OFL 1.1` | `Yeseva` | 兼具饱满视觉分量与古典优雅弧线，搭配极简无衬线副标极显质感。 |
| **Young Serif**（复古粗衬线） | `YoungSerif/` (`YoungSerif-Regular.ttf`) | Google Fonts · [google/fonts (ofl/youngserif)](https://github.com/google/fonts/tree/main/ofl/youngserif) | `SIL OFL 1.1` | 无 | 温润厚重的当代复古旧式粗衬线，极适合精品咖啡与燕麦奶新消费包装英文。 |
| **禅旧明朝** Zen Old Mincho | `ZenOldMincho/` (`Regular`, `Bold`, `Black.ttf`) | `v1.500` · [google/fonts (ofl/zenoldmincho)](https://github.com/google/fonts/tree/main/ofl/zenoldmincho) | `SIL OFL 1.1` | 无 | 兼具传统平衡感与极黑张力的出版明朝（测试集 `5/7` 缺“纯开”，简体 `60/105`），适合刊物与重磅海报标题。 |

### 03 展示标题、科幻、复古与彩字（`fonts/03-display-decorative/`，共 90 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Alfa Slab One**（西文粗衬线） | `AlfaSlabOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/alfaslabone)](https://github.com/google/fonts/tree/main/ofl/alfaslabone) | `SIL OFL 1.1` | 无 | 极厚重广告粗衬线，适合精酿啤酒、烘焙咖啡与复古主标。 |
| **Anton**（西文） | `Anton/` (`Anton-Regular.ttf`) | Google Fonts · [google/fonts (ofl/anton)](https://github.com/google/fonts/tree/main/ofl/anton) | `SIL OFL 1.1` | 无 | 超粗无衬线窄体，印制 `SODA`、`330ML`、`ENERGY` 英文锚点极强。 |
| **Archivo Black**（西文重黑） | `ArchivoBlack/` (`ArchivoBlack-Regular.ttf`) | Google Fonts · [google/fonts (ofl/archivoblack)](https://github.com/google/fonts/tree/main/ofl/archivoblack) | `SIL OFL 1.1` | 无 | 南美街头海报风厚重几何新怪诞粗黑，适合快消品英文大标题与促销锚点。 |
| **Audiowide**（西文电音科幻） | `Audiowide/` (`Audiowide-Regular.ttf`) | `v1.003` · [google/fonts (ofl/audiowide)](https://github.com/google/fonts/tree/main/ofl/audiowide) | `SIL OFL 1.1` | `Audiowide` | 软倒角管状流线科技展示体，适合音乐节、夜场特调与智能硬件英文大标题。 |
| **Bagel Fat One**（西文胖卡通） | `BagelFatOne/` (`BagelFatOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/bagelfatone)](https://github.com/google/fonts/tree/main/ofl/bagelfatone) | `SIL OFL 1.1` | 无 | 贝果般饱满蓬松圆胖展示体，适合烘焙甜品、牛奶饮品与趣味联名主标。 |
| **Bangers**（西文） | `Bangers/` (`Bangers-Regular.ttf`) | Google Fonts · [google/fonts (ofl/bangers)](https://github.com/google/fonts/tree/main/ofl/bangers) | `SIL OFL 1.1` | 无 | 美式漫画爆炸感斜体大字，潮饮联名与动感促销标语佳选。 |
| **Bebas Neue**（西文） | `BebasNeue/` (`BebasNeue-Regular.ttf`) | Google Fonts · [dharmatype/Bebas-Neue](https://github.com/dharmatype/Bebas-Neue) | `SIL OFL 1.1` | 无 | 全大写硬核窄体，`ZERO SUGAR`、`SPARKLING` 副标国际大厂感标配。 |
| **Big Shoulders Display**（极窄） | `BigShouldersDisplay/` (`[wght].ttf`) | Google Fonts · [google/fonts (ofl/bigshouldersdisplay)](https://github.com/google/fonts/tree/main/ofl/bigshouldersdisplay) | `SIL OFL 1.1` | 无 | 高耸紧凑工业风极窄可变展示体，适合罐身竖排英文大标与货架海报。 |
| **Black Han Sans**（韩系极粗） | `BlackHanSans/` (`BlackHanSans-Regular.ttf`) | Google Fonts · [google/fonts (ofl/blackhansans)](https://github.com/google/fonts/tree/main/ofl/blackhansans) | `SIL OFL 1.1` | 无 | 韩系极粗冲击力标题体，韩式气泡酒与跨境电商海报爆款。 |
| **Black Ops One**（西文） | `BlackOpsOne/` (`BlackOpsOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/blackopsone)](https://github.com/google/fonts/tree/main/ofl/blackopsone) | `SIL OFL 1.1` | 无 | 重工业模板镂空切角字体，功能饮料与硬核参数标示利器。 |
| **Boogaloo**（西文美漫复古） | `Boogaloo/` (`Boogaloo-Regular.ttf`) | Google Fonts · [google/fonts (ofl/boogaloo)](https://github.com/google/fonts/tree/main/ofl/boogaloo) | `SIL OFL 1.1` | 无 | 欢快六十年代美式漫画海报手写粗体，适合活动与促销主题标语。 |
| **Bricolage Grotesque**（西文怪诞） | `BricolageGrotesque/` (`[opsz,wdth,wght].ttf`) | Google Fonts · [google/fonts (ofl/bricolagegrotesque)](https://github.com/google/fonts/tree/main/ofl/bricolagegrotesque) | `SIL OFL 1.1` | 无 | 融合复古铅字幽默感的三轴可变怪诞无衬线，精品咖啡与新消费品牌爆款。 |
| **Bungee**（西文城市招牌） | `Bungee/` (`Bungee-Regular.ttf`) | Google Fonts · [google/fonts (ofl/bungee)](https://github.com/google/fonts/tree/main/ofl/bungee) | `SIL OFL 1.1` | `Bungee` | 立体城市招牌全大写体（支持竖排），潮饮联名与户外大牌绝佳。 |
| **Bungee Inline** | `BungeeInline/` (`BungeeInline-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/bungeeinline)](https://github.com/google/fonts/tree/main/ofl/bungeeinline) | `SIL OFL 1.1` | 无 | 镂空内嵌线结构精致干练，适合中大字号丝印与金属罐印。 |
| **Bungee Shade** | `BungeeShade/` (`BungeeShade-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/bungeeshade)](https://github.com/google/fonts/tree/main/ofl/bungeeshade) | `SIL OFL 1.1` | 无 | 纯矢量单色阴影，比 COLR 彩字更便于传统单色专色印刷与烫印工艺。 |
| **Bungee Spice**（COLRv1 渐变招牌） | `BungeeSpice/` (`BungeeSpice-Regular.ttf`) | `v2.000` · [google/fonts (ofl/bungeespice)](https://github.com/google/fonts/tree/main/ofl/bungeespice) | `SIL OFL 1.1` | 无 | 基于 Bungee 打造的 COLRv1 火焰渐变彩色字体，新媒体海报可直接使用，传统印刷前建议栅格化。 |
| **Bungee Tint**（彩字） | `BungeeTint/` (`BungeeTint-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/bungeetint)](https://github.com/google/fonts/tree/main/ofl/bungeetint) | `SIL OFL 1.1` | 无 | 印前提醒：含 COLRv0 彩色矢量表，传统 RIP 出片前建议转高精度 CMYK 位图或拆色图层。 |
| **Cairo Play**（彩字） | `CairoPlay/` (`CairoPlay[slnt,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/cairoplay)](https://github.com/google/fonts/tree/main/ofl/cairoplay) | `SIL OFL 1.1` | 无 | 印前提醒：含 COLRv0 彩色层表，网页与现代设计器直出，传统印厂出片请先转图。 |
| **Caprasimo**（西文复古衬线） | `Caprasimo/` (`Caprasimo-Regular.ttf`) | Google Fonts · [google/fonts (ofl/caprasimo)](https://github.com/google/fonts/tree/main/ofl/caprasimo) | `SIL OFL 1.1` | 无 | 致敬 70 年代 Cooper Black 的圆润衬线展示体，复古汽水与烘焙品牌英文首选。 |
| **Carter One**（西文弹力卡通） | `CarterOne/` (`CarterOne.ttf`) | Google Fonts · [google/fonts (ofl/carterone)](https://github.com/google/fonts/tree/main/ofl/carterone) | `SIL OFL 1.1` | 无 | 饱满微斜富有弹力的手绘卡通粗体，休闲零食与饮品包装英文标题。 |
| **Chakra Petch**（西文装甲切角） | `ChakraPetch/` (`Regular`, `Medium`, `SemiBold`, `Bold.ttf`) | `v1.000` · [google/fonts (ofl/chakrapetch)](https://github.com/google/fonts/tree/main/ofl/chakrapetch) | `SIL OFL 1.1` | 无 | 45° 倒角方形工业科幻家族（兼支持泰文），适合机能风包装参数与电竞品牌英文。 |
| **寒蝉德黑体** ChillDINGothic | `ChillDIN/` (`Regular`, `Medium`, `Bold`, `ConBold.otf`) | `v1.300` · [Warren2060/ChillDIN-ChillDINGothic](https://github.com/Warren2060/ChillDIN-ChillDINGothic) | `SIL OFL 1.1` | `ChillDIN`, `Source` | 工业标准 DIN 与思源黑体融合，电解质水与工程风包装佳选。 |
| **寒蝉端黑体** ChillDuanSans | `ChillDuanSans/` (`Regular`, `Bold`, `ExtraBold`, `CondensedBold`, `WideSemiBold`, `VF`) | `v1.30` · [Warren2060/ChillDuanSans](https://github.com/Warren2060/ChillDuanSans) | `SIL OFL 1.1` | `Duan`, `Source` (继承) | 融合 Figtree 几何骨架与思源黑体的多宽幅展示黑体家族，主标与副标全能。 |
| **寒蝉宽黑体** Chill K Sans | `ChillKSans/` (`Chill-K-Sans.otf`) | `v2.002` · [Warren2060/ChillKSans](https://github.com/Warren2060/ChillKSans) | `SIL OFL 1.1` | 无额外 RFN | 未来荧黑基础上融入汉隶笔意与避让结构，兼顾现代感与东方韵味。 |
| **寒蝉团圆体** ChillReunion | `ChillReunion/` (`Round.otf`, `Sans.otf`) | `v2.700` · [Warren2060/ChillReunion](https://github.com/Warren2060/ChillReunion) | `SIL OFL 1.1` | 无额外 RFN | 得意黑 3° 微倾二创，圆润可爱又具速度感，潮流卡通饮品主标佳选。 |
| **寒蝉探黑** ChillTanHei | `ChillTanHei/` (`Organic`, `Inorganic` 等 4 款) | `v1.00` · [Warren2060/ChillTanHei](https://github.com/Warren2060/ChillTanHei) | `SIL OFL 1.1` | `ChillTanHei` | 有机/无机/宽窄多形态探索性美术黑体，适合差异化主标题。 |
| **Cinzel Decorative**（西文花饰） | `CinzelDecorative/` (`Regular`, `Bold`, `Black.ttf`) | Google Fonts · [google/fonts (ofl/cinzeldecorative)](https://github.com/google/fonts/tree/main/ofl/cinzeldecorative) | `SIL OFL 1.1` | `Cinzel` | 古罗马铭文配卷草花饰，适合高端节日礼盒、威士忌与精品咖啡。 |
| **Climate Crisis**（西文超重） | `ClimateCrisis/` (`ClimateCrisis[YEAR].ttf`) | Google Fonts · [google/fonts (ofl/climatecrisis)](https://github.com/google/fonts/tree/main/ofl/climatecrisis) | `SIL OFL 1.1` | 无 | 超厚重实验海报展示体（支持 `YEAR` 融化形变轴），潮饮限定与音乐节主标。 |
| **Creepster**（节日惊悚体） | `Creepster/` (`Creepster-Regular.ttf`) | `v1.002` · [google/fonts (ofl/creepster)](https://github.com/google/fonts/tree/main/ofl/creepster) | `SIL OFL 1.1` | `Creepster` | 经典万圣节与怪物主题节庆展示体，填补主题节庆限定的暗黑视觉空白。 |
| **Dela Gothic One**（日系极重黑） | `DelaGothicOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/delagothicone)](https://github.com/google/fonts/tree/main/ofl/delagothicone) | `SIL OFL 1.1` | 无 | 超粗平头暴力日系黑体（常见汉字 `73/105`），适合梅酒、抹茶爆品海报。 |
| **Foldit**（COLRv1 折纸渐变） | `Foldit/` (`Foldit[wght].ttf`) | `v1.003` · [google/fonts (ofl/foldit)](https://github.com/google/fonts/tree/main/ofl/foldit) | `SIL OFL 1.1` | 无 | 利用折叠纸带几何与 COLRv1 线性渐变塑造空间深度的可变彩字，支持无级调节折纸字重。 |
| **Fraunces**（西文复古） | `Fraunces/` (`Regular`, `Italic` 可变体) | Google Fonts · [google/fonts (ofl/fraunces)](https://github.com/google/fonts/tree/main/ofl/fraunces) | `SIL OFL 1.1` | `Fraunces` | 70 年代软萌圆头复古衬线，自然酒、燕麦奶与潮流苏打爆款。 |
| **Fredericka the Great**（西文粉笔） | `FrederickatheGreat/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/frederickathegreat)](https://github.com/google/fonts/tree/main/ofl/frederickathegreat) | `SIL OFL 1.1` | 无 | 粉笔素描纹理衬线大字，咖啡馆黑板与牛皮纸手工包装绝佳。 |
| **源石黑体** GenKiGothic2 TW | `GenKiGothic/` (`B.otf`, `H.otf`) | `v2.100` · [ButTaiwan/genyog-font](https://github.com/ButTaiwan/genyog-font) | `SIL OFL 1.1` | `Source` (继承) | 带有硬朗几何切角与微微膨胀感，适合功能/能量饮料罐体视觉。 |
| **未来荧黑（全宽幅）** Glow Sans SC | `GlowSansSC/` (`Normal` / `Condensed` / `Wide`) | `v0.93` · [welai/glow-sans](https://github.com/welai/glow-sans) | `SIL OFL 1.1` | `Source` (继承) | **Condensed Heavy** 适合瘦高易拉罐正面；**Wide Heavy** 适合横幅广告与大字主标。 |
| **Honk**（COLRv1 卡通渐变） | `Honk/` (`Honk[MORF,SHLN].ttf`) | `v1.000` · [google/fonts (ofl/honk)](https://github.com/google/fonts/tree/main/ofl/honk) | `SIL OFL 1.1` | 无 | Ek Type 打造的 COLRv1 多维可变彩色卡通体，配色鲜艳醒目，适合新媒体营销与潮玩主题设计。 |
| **Kalnia Glaze**（COLRv1 琉璃衬线） | `KalniaGlaze/` (`KalniaGlaze[wdth,wght].ttf`) | `v1.110` · [google/fonts (ofl/kalniaglaze)](https://github.com/google/fonts/tree/main/ofl/kalniaglaze) | `SIL OFL 1.1` | 无 | 维多利亚高对比展示衬线与 COLRv1 琉璃彩绘渐变结合，极其适合香氛、美妆与精品甜点主标题。 |
| **荆南波波黑** | `KNBobohei/` (`KNBobohei-Bold.ttf`) | `v1.710` · [maoken-fonts/KNBobohei](https://github.com/maoken-fonts/KNBobohei) | `SIL OFL 1.1` | 无 | 19,802 字形，常用简体 `105/105` 全覆盖；活泼抓眼，极适合快消品与活动主标。 |
| **荆南缘默体** | `KNYuanmo/` (`KNYuanmo-Regular.ttf`) | `v0.74` · [maoken-fonts/KNYuanmo](https://github.com/maoken-fonts/KNYuanmo) | `SIL OFL 1.1` | 无 | 9,495 字形，常用简体 `105/105` 全覆盖；饱满圆钝极具复古招牌与包装识别度。 |
| **Luckiest Guy**（西文） | `LuckiestGuy/` (`LuckiestGuy-Regular.ttf`) | Google Fonts · [google/fonts (apache/luckiestguy)](https://github.com/google/fonts/tree/main/apache/luckiestguy) | `Apache 2.0` | 无 RFN 限制 | 饱满手绘广告牌风格全大写粗体，果汁汽水与快乐海报绝佳。 |
| **霞鹜漫黑** LXGW Marker Gothic | `LxgwMarkerGothic/` (`Regular.ttf`) | `v1.013` · [lxgw/LxgwMarkerGothic](https://github.com/lxgw/LxgwMarkerGothic) | `SIL OFL 1.1` | 无额外 RFN | 马克笔手绘张力黑体，年轻潮牌、动漫联名与果味汽水外包装极佳。 |
| **馒头黑体** Mantou Sans | `MantouSans/` (`MantouSans-Regular.ttf`) | `v1.013` · [mant0u0/MantouSans](https://github.com/mant0u0/MantouSans) | `SIL OFL 1.1` | `Mantou Sans`, `饅頭黑體` | 基于 Dela Gothic One 扩充繁简字符的厚重扁平复古大黑（实测测试集 `6/7`、常用简体 `86/105`），比原日文字体汉字覆盖更丰富，印前仍建议核字。 |
| **Metal Mania** | `MetalMania/` (`MetalMania-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/metalmania)](https://github.com/google/fonts/tree/main/ofl/metalmania) | `SIL OFL 1.1` | 无 | 尖锐利落极具叛逆张力，与深色金属易拉罐视觉绝配。 |
| **Modak**（西文果冻粗卡通） | `Modak/` (`Modak-Regular.ttf`) | Google Fonts · [google/fonts (ofl/modak)](https://github.com/google/fonts/tree/main/ofl/modak) | `SIL OFL 1.1` | `Modak` | 极度膨胀棉花糖/果冻质感卡通大字，适合果汁软糖与趣味联名主标。 |
| **Monoton**（西文） | `Monoton/` (`Monoton-Regular.ttf`) | Google Fonts · [google/fonts (ofl/monoton)](https://github.com/google/fonts/tree/main/ofl/monoton) | `SIL OFL 1.1` | `Monoton` | 霓虹灯管平行条纹展示体，派对、夜场特调与音乐节物料专属。 |
| **Nabla**（COLRv1 等距彩字） | `Nabla/` (`Nabla[EDPT,EHLT].ttf`) | `v1.003` · [google/fonts (ofl/nabla)](https://github.com/google/fonts/tree/main/ofl/nabla) | `SIL OFL 1.1` | 无 | COLRv1 矢量 3D 等距彩色艺术字，网页与现代桌面设计软件可直接无损缩放（传统印前 RIP 请转高精位图或拆分矢量）。 |
| **Orbitron**（西文科幻） | `Orbitron/` (`Orbitron[wght].ttf`) | Google Fonts · [google/fonts (ofl/orbitron)](https://github.com/google/fonts/tree/main/ofl/orbitron) | `SIL OFL 1.1` | `Orbitron` | 经典未来几何科幻展示体，适合电竞能量饮品与科技主题物料。 |
| **Oswald**（西文） | `Oswald/` (`Oswald[wght].ttf`) | Google Fonts · [google/fonts (ofl/oswald)](https://github.com/google/fonts/tree/main/ofl/oswald) | `SIL OFL 1.1` | `Oswald` | 经典修长无衬线可变字重，适合罐身侧面营养标签与英文副标。 |
| **Oxanium**（西文机甲 HUD） | `Oxanium/` (`Oxanium[wght].ttf`) | `v2.000` · [google/fonts (ofl/oxanium)](https://github.com/google/fonts/tree/main/ofl/oxanium) | `SIL OFL 1.1` | 无 | 斜切倒角机械科幻可变体，适合能源罐体英文主标、游戏 HUD 与硬件参数展示。 |
| **Pirata One**（西文哥特） | `PirataOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/pirataone)](https://github.com/google/fonts/tree/main/ofl/pirataone) | `SIL OFL 1.1` | `Pirata` | 现代改良锐利哥特体，易读性佳，适合 IPA 啤酒与暗黑潮流联名。 |
| **Poiret One**（西文 Art Deco） | `PoiretOne/` (`PoiretOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/poiretone)](https://github.com/google/fonts/tree/main/ofl/poiretone) | `SIL OFL 1.1` | `Poiret One` | 装饰艺术几何细线体，适合杜松子酒、香槟与轻奢饮品包装。 |
| **Rampart One**（日系立体） | `RampartOne/` (`RampartOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rampartone)](https://github.com/google/fonts/tree/main/ofl/rampartone) | `SIL OFL 1.1` | 无 | 日系 3D 立体阴影卡通体（日文基准，测试集 `5/7`），潮玩零食海报佳选。 |
| **Reem Kufi Fun**（彩字） | `ReemKufiFun/` (`ReemKufiFun[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/reemkufifun)](https://github.com/google/fonts/tree/main/ofl/reemkufifun) | `SIL OFL 1.1` | `Josefin Sans` | 含可变字重与 COLRv0 彩色表；注意 RFN 源自上游 `Josefin Sans`。 |
| **Reggae One**（日系锐角） | `ReggaeOne/` (`ReggaeOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/reggaeone)](https://github.com/google/fonts/tree/main/ofl/reggaeone) | `SIL OFL 1.1` | 无 | 锋利三角切角狂放日系黑体，适合热血动漫联名与能量特调。 |
| **Righteous**（西文） | `Righteous/` (`Righteous-Regular.ttf`) | Google Fonts · [google/fonts (ofl/righteous)](https://github.com/google/fonts/tree/main/ofl/righteous) | `SIL OFL 1.1` | `Righteous` | 复古未来派圆润几何，夜店、派对饮品与气泡水英文标语极佳。 |
| **RocknRoll One**（日系摇滚） | `RocknRollOne/` (`RocknRollOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rocknrollone)](https://github.com/google/fonts/tree/main/ofl/rocknrollone) | `SIL OFL 1.1` | 无 | 厚重圆润日系流行黑体，适合精酿果啤、音乐节与年轻潮流物料。 |
| **Rubik Broken Fax** | `RubikBrokenFax/` (`RubikBrokenFax-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/rubikbrokenfax)](https://github.com/google/fonts/tree/main/ofl/rubikbrokenfax) | `SIL OFL 1.1` | 无 | 与库内 `Rubik Glitch` 形成差异化条纹故障质感，赛博美学利器。 |
| **Rubik Bubbles**（西文气泡体） | `RubikBubbles/` (`RubikBubbles-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rubikbubbles)](https://github.com/google/fonts/tree/main/ofl/rubikbubbles) | `SIL OFL 1.1` | `Rubik` | 带有水滴气泡吹胀轮廓的卡通体，气泡水与夏日冷饮视觉首选。 |
| **Rubik Burned** | `RubikBurned/` (`RubikBurned-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/rubikburned)](https://github.com/google/fonts/tree/main/ofl/rubikburned) | `SIL OFL 1.1` | 无 | 轮廓边缘带强烈焦灼纹理，大字号转曲使用时张力十足。 |
| **Rubik Distressed**（做旧肌理） | `RubikDistressed/` (`RubikDistressed-Regular.ttf`) | `v2.200` · [google/fonts (ofl/rubikdistressed)](https://github.com/google/fonts/tree/main/ofl/rubikdistressed) | `SIL OFL 1.1` | 无 | 高饱和斑驳印章做旧纹理粗黑体，适合复古包装、户外装备与美式精酿标签。 |
| **Rubik Glitch**（数字故障） | `RubikGlitch/` (`RubikGlitch-Regular.ttf`) | `v2.200` · [google/fonts (ofl/rubikglitch)](https://github.com/google/fonts/tree/main/ofl/rubikglitch) | `SIL OFL 1.1` | 无 | 自带横向切片错位与故障噪声效果的赛博展示体，直接省去海报设计中的手动故障特效步骤。 |
| **Rubik Mono One**（等宽重黑） | `RubikMonoOne/` (`RubikMonoOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rubikmonoone)](https://github.com/google/fonts/tree/main/ofl/rubikmonoone) | `SIL OFL 1.1` | `Rubik` | 全大写等宽极厚重几何圆角字体，潮流贴纸、滑板品牌与限量数字标签利器。 |
| **Rubik Moonrocks** | `RubikMoonrocks/` (`RubikMoonrocks-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/rubikmoonrocks)](https://github.com/google/fonts/tree/main/ofl/rubikmoonrocks) | `SIL OFL 1.1` | 无 | 质感独特且圆润敦厚，大字号印制极其抓眼。 |
| **Rubik Spray Paint**（街头喷漆） | `RubikSprayPaint/` (`RubikSprayPaint-Regular.ttf`) | `v2.200` · [google/fonts (ofl/rubikspraypaint)](https://github.com/google/fonts/tree/main/ofl/rubikspraypaint) | `SIL OFL 1.1` | 无 | 模拟街头喷漆雾化飞溅边缘的矢量展示字体，转曲印刷前注意细节颗粒复杂度。 |
| **Rubik Vinyl** | `RubikVinyl/` (`RubikVinyl-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/rubikvinyl)](https://github.com/google/fonts/tree/main/ofl/rubikvinyl) | `SIL OFL 1.1` | 无 | 内部细密同心线条纹理，建议大字号展示以保留刻纹细节。 |
| **Rubik Wet Paint** | `RubikWetPaint/` (`RubikWetPaint-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/rubikwetpaint)](https://github.com/google/fonts/tree/main/ofl/rubikwetpaint) | `SIL OFL 1.1` | 无 | 细节丰富极具视觉记忆点，建议用于大字号主视觉锚点。 |
| **Russo One**（西文） | `RussoOne/` (`RussoOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/russoone)](https://github.com/google/fonts/tree/main/ofl/russoone) | `SIL OFL 1.1` | `Russo` | 硬派力量感粗黑，运动饮料、电解质水与能量饮品英文大字首选。 |
| **Rye**（西文西部木刻） | `Rye/` (`Rye-Regular.ttf`) | Google Fonts · [google/fonts (ofl/rye)](https://github.com/google/fonts/tree/main/ofl/rye) | `SIL OFL 1.1` | `Rye` | 美式西部木刻雕刻衬线，适合酒馆风精酿、姜汁啤酒与复古零食。 |
| **Saira Stencil One**（西文现代镂空） | `SairaStencilOne/` (`SairaStencilOne-Regular.ttf`) | `v1.004` · [google/fonts (ofl/sairastencilone)](https://github.com/google/fonts/tree/main/ofl/sairastencilone) | `SIL OFL 1.1` | 无 | 修长挺拔的现代工业喷绘模板镂空体，适合仓储箱体、机能潮牌与能量饮品英文标签。 |
| **Sedgwick Ave Display**（嘻哈涂鸦） | `SedgwickAveDisplay/` (`SedgwickAveDisplay-Regular.ttf`) | `v1.000` · [google/fonts (ofl/sedgwickavedisplay)](https://github.com/google/fonts/tree/main/ofl/sedgwickavedisplay) | `SIL OFL 1.1` | 无 | 源自纽约街头文化的粗凿记号笔斜体涂鸦风格，适合街头潮牌与动感英文标签。 |
| **Shippori Antique**（筑紫复古粗黑） | `ShipporiAntique/` (`ShipporiAntique-Regular.ttf`) | `v2.001` · [google/fonts (ofl/shipporiantique)](https://github.com/google/fonts/tree/main/ofl/shipporiantique) | `SIL OFL 1.1` | 无 | 筑紫明朝衍生雕版韵味粗黑体（测试集 `6/7` 仅缺“纯”，简体 `68/105`），适合复古潮饮与碑刻风标题。 |
| **Shrikhand**（西文复古） | `Shrikhand/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/shrikhand)](https://github.com/google/fonts/tree/main/ofl/shrikhand) | `SIL OFL 1.1` | `Shrikhand` | 70 年代波普波浪风饱满斜体，复古汽水与音乐节联名首选。 |
| **Sixtyfour Convergence**（彩字） | `SixtyfourConvergence/` (`SixtyfourConvergence[BLED,SCAN,XELA,YELA].ttf`) | `Google Fonts` · [google/fonts (ofl/sixtyfourconvergence)](https://github.com/google/fonts/tree/main/ofl/sixtyfourconvergence) | `SIL OFL 1.1` | 无 | 印前提醒：含 COLRv1 渐变矢量表，请勿破坏性实例化并在传统印刷前栅格化/分色处理。 |
| **得意黑** Smiley Sans | `SmileySans/` (`Oblique.otf/.ttf`) | `v2.0.1` · [atelier-anchor/smiley-sans](https://github.com/atelier-anchor/smiley-sans) | `SIL OFL 1.1` | `Smiley`, `得意黑` | 窄斜体，气泡水、运动潮饮主品名与促销大字首选。 |
| **Stardos Stencil** | `StardosStencil/` (`StardosStencil-Bold.ttf`, `StardosStencil-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/stardosstencil)](https://github.com/google/fonts/tree/main/ofl/stardosstencil) | `SIL OFL 1.1` | `Stardos`, `Stardos Stencil` | 比纯无衬线军工体更具粗犷复古韵味，咖啡袋与户外水壶包装极搭。 |
| **Stick**（日系直切机甲体） | `Stick/` (`Stick-Regular.ttf`) | `v1.100` · [google/fonts (ofl/stick)](https://github.com/google/fonts/tree/main/ofl/stick) | `SIL OFL 1.1` | 无 | 锐利直线与直角硬切机甲汉字展示体（测试集 `5/7` 缺“纯开”，简体 `60/105`），适合电竞、机甲联名大标。 |
| **狮尾斧头黑体 SC** Swei Ax Sans | `SweiAxSans/` (`SweiAxSansCJKsc-Black.ttf`) | `v2.129` · [max32002/swei-ax-sans](https://github.com/max32002/swei-ax-sans) | `SIL OFL 1.1` | 无 | 对思源黑体笔画末梢进行斧刃切角改造的简体全覆盖美术黑体（`44,000+` 字形、`105/105`），适合港风招牌与工业能量视觉。 |
| **狮尾半月体 SC** Swei HalfMoon | `SweiHalfMoon/` (`Regular`, `Bold`, `Black.ttf`) | `v2.125` · [max32002/swei-halfmoon](https://github.com/max32002/swei-halfmoon) | `SIL OFL 1.1` | 无 | 独特的半月衬角美术造型配合 44,000+ 全简体字形（`105/105`），兼具传统复古霓虹招牌气韵与高可靠商用交付。 |
| **Syncopate**（西文极宽科幻） | `Syncopate/` (`Regular`, `Bold.ttf`) | Google Fonts · [google/fonts (apache/syncopate)](https://github.com/google/fonts/tree/main/apache/syncopate) | `Apache 2.0` | 无 RFN 限制 | 极宽未来无衬线全大写体，能量饮料罐身环绕英文与科幻主题首选。 |
| **Syne**（西文） | `Syne/` (`Syne[wght].ttf`) | Google Fonts · [google/fonts (ofl/syne)](https://github.com/google/fonts/tree/main/ofl/syne) | `SIL OFL 1.1` | `Syne` | 先锋艺术宽张变形展示体（极粗态极具设计感），适合精酿与潮流苏打。 |
| **Teko**（西文运动） | `Teko/` (`Teko[wght].ttf`) | Google Fonts · [google/fonts (ofl/teko)](https://github.com/google/fonts/tree/main/ofl/teko) | `SIL OFL 1.1` | `Teko` | 高耸方正工业窄体，数字极醒目，适合运动球衣与容量标签。 |
| **Tektur**（西文双轴赛博） | `Tektur/` (`Tektur[wdth,wght].ttf`) | `v1.005` · [google/fonts (ofl/tektur)](https://github.com/google/fonts/tree/main/ofl/tektur) | `SIL OFL 1.1` | 无 | 宽窄/字重双轴可变模块化赛博展示体，赛博朋克联名与重工产品英文主标利器。 |
| **Train One**（日系空心卡通） | `TrainOne/` (`TrainOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/trainone)](https://github.com/google/fonts/tree/main/ofl/trainone) | `SIL OFL 1.1` | 无 | 复古铁道铭牌双线空心立体体（含汉字支持），漫画海报大字利器。 |
| **Ultra**（西文超重粗衬线） | `Ultra/` (`Ultra-Regular.ttf`) | Google Fonts · [google/fonts (apache/ultra)](https://github.com/google/fonts/tree/main/apache/ultra) | `Apache 2.0` | 无 RFN 限制 | 极高对比度超厚重克拉伦登粗衬线，美式复古零食与精品咖啡海报视觉锚点。 |
| **Unbounded**（西文先锋几何） | `Unbounded/` (`Unbounded[wght].ttf`) | Google Fonts · [google/fonts (ofl/unbounded)](https://github.com/google/fonts/tree/main/ofl/unbounded) | `SIL OFL 1.1` | 无 | 极宽字面配独特几何圆角切口可变体，数字潮牌与精酿罐身视觉张力十足。 |
| **无界黑** | `UnboundedSans/` (`UnboundedSans-Regular.ttf`) | `v1.100` · [maoken-fonts/unbounded-sans](https://github.com/maoken-fonts/unbounded-sans) | `SIL OFL 1.1` | 无 | 13,931 字形，常用简体 `105/105` 全覆盖；宽体几何结构赋予极强现代先锋气场。 |
| **UnifrakturMaguntia**（西文哥特） | `UnifrakturMaguntia/` (`Book.ttf`) | Google Fonts · [google/fonts (ofl/unifrakturmaguntia)](https://github.com/google/fonts/tree/main/ofl/unifrakturmaguntia) | `SIL OFL 1.1` | `UnifrakturMaguntia` | 纯正德式黑体字（Fraktur），黑啤、修道院精酿酒标首选。 |
| **Wallpoet** | `Wallpoet/` (`Wallpoet-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/wallpoet)](https://github.com/google/fonts/tree/main/ofl/wallpoet) | `SIL OFL 1.1` | `Wallpoet` | 极具工业装甲与航天舱门编号气息，纯大写数字排版尤其炸裂。 |
| **WDXL 润滑体 SC** | `WDXLLubrifontSC/` (`WDXLLubrifontSC-Regular.ttf`) | `v2.001` · [google/fonts (ofl/wdxllubrifontsc)](https://github.com/google/fonts/tree/main/ofl/wdxllubrifontsc) | `SIL OFL 1.1` | 无 | Google Fonts 收录的简体完整覆盖（`7/7`、`105/105`）硬朗机械圆角美术标题体，适合复古港风招牌与工业潮饮。 |
| **站酷庆科黄油体** ZCOOL QingKe HuangYou | `ZCOOLQingKeHuangYou/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/zcoolqingkehuangyou)](https://github.com/google/fonts/tree/main/ofl/zcoolqingkehuangyou) | `SIL OFL 1.1` | 无 | 硬朗圆角窄体几何展示体，适合现代快消品与活动标题。 |

### 04 毛笔书法、篆刻与古籍雕版（`fonts/04-calligraphy-antique/`，共 25 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **莫大毛笔字体** Bakudai Font | `BakudaiFont/` (`Regular`, `Bold.ttf`) | `v1.49` · [max32002/bakudaifont](https://github.com/max32002/bakudaifont) | `SIL OFL 1.1` | 无额外 RFN | 苍劲毛笔书法体（偏繁体基准，测试集 `6/7`），国潮茶饮与酒标大标题。 |
| **寒蝉龙苍楷** ChillCalligraphy | `ChillCalligraphy/` (`Regular`, `Bold`, `ExtraBold.otf`) | `LongCangv3.52` · [Warren2060/ChillCalligraphy](https://github.com/Warren2060/ChillCalligraphy) | `SIL OFL 1.1` | 无额外 RFN | 潇洒霸气的毛笔行楷书法体，国潮茶饮、酒饮主视觉必杀技。 |
| **寒蝉正楷** ChillKai | `Chillkai/` (`ChillKai.ttf`) | `v2.000` · [Warren2060/Chillkai](https://github.com/Warren2060/Chillkai) | `SIL OFL 1.1` | 无额外 RFN | 纯正传统毛笔楷书提按，适合凉茶、米酒、高端礼盒装茶饮品名题字。 |
| **寒蝉活字仿宋** ChillMovableType | `ChillMovableType/` (`Regular`, `ConRegular`, `ConBold.otf`) | `HuoFangSongv0.100` · [Warren2060/ChillMovableType](https://github.com/Warren2060/ChillMovableType) | `SIL OFL 1.1` | `ChillMovableType` | 古典活字印刷气息，含高瘦窄体（ConBold），适合精品冷萃与复古瓶标。 |
| **寒蝉拙楷** ChillZhuoKai | `ChillZhuoKai/` (`ChillZhuoKai_R.ttf`) | `v1.300` · [Warren2060/ChillZhuoKai](https://github.com/Warren2060/ChillZhuoKai) | `SIL OFL 1.1` | `ChillZhuoKai` | 带手工拙朴气息的毛笔楷体，适合手工酿造果醋、山野风味茶饮标签。 |
| **一点明朝体** I.Ming | `IMing/` (`I.Ming-8.10.ttf`) | `v8.10` · [ichitenfont/I.Ming](https://github.com/ichitenfont/I.Ming) | `IPA v1.0` | 遵守 IPA 改名条款 | 收录超 6 万字形（含扩展区生僻字）的经典传承明朝体，古籍雕版感极强。 |
| **敬峰中山王篆** JFZSKSealScript | `JFZSKSealScript/` (`JFZSKSealScript_V3.5.ttf`) | `V3.5` · [jeffi369/JFZSKSealScript](https://github.com/jeffi369/JFZSKSealScript) | `SIL OFL 1.1` | `JFZSKSealScript` | 稀缺纯开源数字战国古篆（测试集覆盖 `91/105`），传统名茶与印章落款神器。 |
| **钟齐流江毛草** Liu Jian Mao Cao | `LiuJianMaoCao/` (`LiuJianMaoCao-Regular.ttf`) | Google Fonts · [google/fonts (ofl/liujianmaocao)](https://github.com/google/fonts/tree/main/ofl/liujianmaocao) | `SIL OFL 1.1` | 无 | 飞白狂放的毛笔草书，强国潮视觉冲击力主标。 |
| **钟齐龙藏体** Long Cang | `LongCang/` (`LongCang-Regular.ttf`) | `v2.001` · [google/fonts (ofl/longcang)](https://github.com/google/fonts/tree/main/ofl/longcang) | `SIL OFL 1.1` | 无 | 与库内志莽行书、流江毛草同源的 Google Fonts 官方 OFL 毛笔行草体（简体 `105/105`），笔意连贯飘逸。 |
| **霞鹜篆书**（alpha） | `LxgwSeal/` (`LXGWSeal-Regular.ttf`) | `v0.001-alpha.10.8` · [lxgw/LxgwSeal](https://github.com/lxgw/LxgwSeal) | `SIL OFL 1.1` | `霞鹜`, `落霞孤鹜`, `LXGW` | 早期 alpha 预览版（实测 207 汉字，常用简体 `26/105`），出片前务必核验文案所需单字是否齐全。 |
| **霞鹜文楷** LXGW WenKai | `LxgwWenKai/` (`Light`, `Regular`, `Medium.ttf`) | `v1.530` · [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | `SIL OFL 1.1` | `霞鹜`, `LXGW` 等（含附加允许） | 新中式纯茶、风味花茶、国潮文创饮品包装与文案诗句口碑首选。 |
| **霞鹜臻楷** LXGW ZhenKai | `LxgwZhenKai/` (`LXGWZhenKaiSlabGB-Regular.ttf`) | `v0.828` · [lxgw/LxgwZhenKai](https://github.com/lxgw/LxgwZhenKai) | `SIL OFL 1.1` | `霞鹜`, `LXGW` 等（含附加允许） | 比文楷更粗厚有力的现代楷书，适合作中式茶饮的罐身核心大字标题。 |
| **猫啃硬笔楷书** | `MaokenYingBiKaiShu/` (`MaokenYingBiKaiShuJ_0.20.ttf`) | `v0.20` · [maoken-fonts/MaokenYingBiKaiShuJ](https://github.com/maoken-fonts/MaokenYingBiKaiShuJ) | `SIL OFL 1.1` | 无 | 常用简体 `105/105` 全覆盖；兼顾钢笔楷书锋芒与现代正文易读性（仅 1 枚私用区符号含 COLRv0 表，正文为纯单色矢量）。 |
| **马善政毛笔楷书** Ma Shan Zheng | `MaShanZheng/` (`MaShanZheng-Regular.ttf`) | Google Fonts · [google/fonts (ofl/mashanzheng)](https://github.com/google/fonts/tree/main/ofl/mashanzheng) | `SIL OFL 1.1` | 无 | 浑厚大气现代毛笔楷书，国风品牌大标与餐饮酒饮招牌首选。 |
| **彭蠡文楷** Pengli WenKai | `Pengli/` (`PengliWenKai-Regular.ttf`) | `v1.034` · [lxgw/Pengli](https://github.com/lxgw/Pengli) | `SIL OFL 1.1` | `彭蠡`, `Pengli`, `霞鹜` 等 | 严格参照《古籍印刷通用字规范字形表》收字调形，古籍与非遗茶礼佳选。 |
| **黄令东齐伋体** Qiji | `Qiji/` (`qiji-combo.ttf`) | `v0.0.4` · [LingDong-/qiji-font](https://github.com/LingDong-/qiji-font) | `SIL OFL 1.1` | `QIJI` | 还原明代木刻雕版古籍《齐伋体》真迹并合并补全字库（`7/7`），传统名茶与中式礼盒必选。 |
| **演示春风楷** Slide Chunfeng | `SlideChunfeng/` (`Slidechunfeng-Regular.ttf`) | `v1.000` · [maoken-fonts/slidefont](https://github.com/maoken-fonts/slidefont) | `SIL OFL 1.1` | 无 | 开源演示字体家族的灵动行楷分支（实测简体 `105/105`），笔画舒展自然，兼具文化质感与高易读性。 |
| **演示夏行楷** Slide Xiaxing | `SlideXiaxing/` (`Slidexiaxing-Regular.ttf`) | `v1.000` · [maoken-fonts/slidefont](https://github.com/maoken-fonts/slidefont) | `SIL OFL 1.1` | 无 | 经典开源毛笔行楷书法字体（实测简体 `105/105`），笔力雄浑飞动，极适合商业主标题与品牌海报。 |
| **剔骨仿宋** tkFangSong | `TkFangSong/` (`tkFangSong.ttf`) | `v0.0.1` · [LingDong-/tk-fangsong-font](https://github.com/LingDong-/tk-fangsong-font) | `SIL OFL 1.1` | `剔骨仿宋 (tkFangSong)` | 基于开源骨架重绘的完整雕版仿宋（测试集 `7/7`、常用简体 `105/105`），与朱雀仿宋预览版互补，书刊竖排利器。 |
| **佑字·墨** Yuji Boku | `YujiBoku/` (`YujiBoku-Regular.ttf`) | `v3.002` · [google/fonts (ofl/yujiboku)](https://github.com/google/fonts/tree/main/ofl/yujiboku) | `SIL OFL 1.1` | 无 | 浓墨粗笔苍劲毛笔书法体（测试集 `5/7` 缺“纯开”，简体 `60/105`），适合厚重牌匾、酒饮大字与碑刻风题字。 |
| **佑字·舞** Yuji Mai | `YujiMai/` (`YujiMai-Regular.ttf`) | `v3.002` · [google/fonts (ofl/yujimai)](https://github.com/google/fonts/tree/main/ofl/yujimai) | `SIL OFL 1.1` | 无 | 奔放飞动的毛笔行楷手书体（测试集 `5/7` 缺“纯开”，简体 `60/105`），适合餐饮海报、限定茶礼与文化题字。 |
| **佑字·肃** Yuji Syuku | `YujiSyuku/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/yujisyuku)](https://github.com/google/fonts/tree/main/ofl/yujisyuku) | `SIL OFL 1.1` | 无 | 日系质朴手写毛笔书法（常见汉字 `71/105`），抹茶与清酒标签首选。 |
| **禅古籍明朝** Zen Antique | `ZenAntique/` (`ZenAntique-Regular.ttf`) | `v1.001` · [google/fonts (ofl/zenantique)](https://github.com/google/fonts/tree/main/ofl/zenantique) | `SIL OFL 1.1` | 无 | 厚重复古汉字配纤细假名与拉丁字母混排（测试集 `5/7` 缺“纯开”，简体 `60/105`），适合书籍封面与文创茶礼。 |
| **钟齐志莽行书** Zhi Mang Xing | `ZhiMangXing/` (`ZhiMangXing-Regular.ttf`) | Google Fonts · [google/fonts (ofl/zhimangxing)](https://github.com/google/fonts/tree/main/ofl/zhimangxing) | `SIL OFL 1.1` | 无 | 笔锋刚健灵动的手写行书，适合茶饮、文创海报题字。 |
| **朱雀仿宋（预览版）** Zhuque Fangsong | `ZhuqueFangsong/` (`ZhuqueFangsong-Regular.ttf`) | `v0.212` · [TrionesType/zhuque](https://github.com/TrionesType/zhuque) | `SIL OFL 1.1` | 无额外 RFN | 古典雕版仿宋美感（技术预览版，印前需核对生僻字是否缺字）。 |

### 05 日常手写、花体与卡通圆体（`fonts/05-handwriting-cartoon/`，共 44 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Alex Brush** | `AlexBrush/` (`AlexBrush-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/alexbrush)](https://github.com/google/fonts/tree/main/ofl/alexbrush) | `SIL OFL 1.1` | 无 | 比传统花体更容易辨识，行距紧凑排版友好，精品烘焙与花茶英文利器。 |
| **Allura** | `Allura/` (`Allura-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/allura)](https://github.com/google/fonts/tree/main/ofl/allura) | `SIL OFL 1.1` | 无 | 字形圆润连贯，极适合小段浪漫英文副标题点缀。 |
| **黑糖话梅体** BlackSugarPlumCandy | `BlackSugarPlumCandy/` (`Bold.ttf`) | GitHub Main · [lxgw/BlackSugarPlumCandy](https://github.com/lxgw/BlackSugarPlumCandy) | `SIL OFL 1.1` | `Source` (继承) | 超粗胖卡通萌系手写体（简体 `105/105`），果汁软糖、儿童饮品绝佳。 |
| **Bubblegum Sans**（西文泡泡糖） | `BubblegumSans/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/bubblegumsans)](https://github.com/google/fonts/tree/main/ofl/bubblegumsans) | `SIL OFL 1.1` | `Bubblegum` | 欢快泡泡糖手绘卡通无衬线，儿童乳饮与漫画对话英文佳选。 |
| **Caveat**（西文日常手写） | `Caveat/` (`Caveat[wght].ttf`) | Google Fonts · [google/fonts (ofl/caveat)](https://github.com/google/fonts/tree/main/ofl/caveat) | `SIL OFL 1.1` | `Caveat` | 自然手写笔记可变体，适合风味卡片批注与推荐语。 |
| **Cherry Bomb One**（日系气泡） | `CherryBombOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/cherrybombone)](https://github.com/google/fonts/tree/main/ofl/cherrybombone) | `SIL OFL 1.1` | 无 | 超圆胖蓬松日系气泡卡通（含假名与拉丁，不含汉字），日式副标点缀。 |
| **Chewy**（西文 Q 弹手写） | `Chewy/` (`Chewy-Regular.ttf`) | Google Fonts · [google/fonts (apache/chewy)](https://github.com/google/fonts/tree/main/apache/chewy) | `Apache 2.0` | 无 RFN 限制 | 俏皮跳跃糖果手写展示体，儿童果饮与卡通联名包装绝配。 |
| **寒蝉半圆体** ChillRoundM | `ChillRound/` (`ChillRoundM.otf/.ttf`) | `v1.805` · [Warren2060/ChillRound](https://github.com/Warren2060/ChillRound) | `SIL OFL 1.1` | `ChillRoundF`, `ChillRoundM` | 补全简体字集，边角圆润软萌但不臃肿，适合鲜果乳饮与风味苏打。 |
| **寒蝉圆黑体** ChillRoundGothic | `ChillRoundGothic/` (`Medium`, `Bold`, `Heavy.otf`) | `v3.750` · [Warren2060/ChillRoundGothic](https://github.com/Warren2060/ChillRoundGothic) | `SIL OFL 1.1` | 无额外 RFN（见 `License.txt`） | 大陆简体全兼容的圆角黑体家族，字重丰富，适合果汁软饮与可爱风广告。 |
| **Comic Neue**（西文漫画体） | `ComicNeue/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | Google Fonts · [google/fonts (ofl/comicneue)](https://github.com/google/fonts/tree/main/ofl/comicneue) | `SIL OFL 1.1` | 无 | 经典 Comic Sans 现代开源重制版（全四字重），漫画分镜与轻松文案标配。 |
| **Dancing Script**（西文灵动花体） | `DancingScript/` (`DancingScript[wght].ttf`) | Google Fonts · [google/fonts (ofl/dancingscript)](https://github.com/google/fonts/tree/main/ofl/dancingscript) | `SIL OFL 1.1` | 无 | 可变字重轻快手写花体，适合果茶风味标签与休闲商业海报。 |
| **Fredoka**（西文糖果圆体） | `Fredoka/` (`Fredoka[wdth,wght].ttf`) | Google Fonts · [google/fonts (ofl/fredoka)](https://github.com/google/fonts/tree/main/ofl/fredoka) | `SIL OFL 1.1` | `Fredoka` | 圆滚滚糖果卡通双轴可变体，果汁、维 C 饮品与卡通包装标配英文。 |
| **源泉圆体** GenSenRounded2 TW | `GenSenRounded/` (`B.otf`, `H.otf`) | `v2.100` · [ButTaiwan/gensen-font](https://github.com/ButTaiwan/gensen-font) | `SIL OFL 1.1` | `Source` (继承) | `Heavy` 字重极其饱满 Q 弹，果汁爆品大字吸睛度极高（印前冷僻简体需复核）。 |
| **Great Vibes**（西文优雅花体） | `GreatVibes/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/greatvibes)](https://github.com/google/fonts/tree/main/ofl/greatvibes) | `SIL OFL 1.1` | 无 | 华丽铜板连笔花体，适合香槟、起泡酒、法式甜点与礼盒题词。 |
| **Hachi Maru Pop**（日系少女手写） | `HachiMaruPop/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/hachimarupop)](https://github.com/google/fonts/tree/main/ofl/hachimarupop) | `SIL OFL 1.1` | 无 | 甜美丸圆日系手写体（常见汉字 `71/105`），日式果茶甜点绝佳。 |
| **芫荽体** Iansui | `Iansui/` (`Iansui-Regular.ttf`) | `v1.020` · [ButTaiwan/iansui](https://github.com/ButTaiwan/iansui) | `SIL OFL 1.1` | 无 | 基于 Klee One 调整的手写楷体（偏繁体基准，测试集 `5/7`），适合文艺读物与手写签。 |
| **Italianno** | `Italianno/` (`Italianno-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/italianno)](https://github.com/google/fonts/tree/main/ofl/italianno) | `SIL OFL 1.1` | 无 | 带有干净的钢笔粗细提按对比，气质精致复古。 |
| **清松手写体** JasonHandwriting | `JasonHandwriting/` (`1-SemiBold`, `2-SemiBold.ttf`) | `20251204` · [max32002/JasonHandWritingFonts](https://github.com/max32002/JasonHandWritingFonts) | `SIL OFL 1.1` | 无额外 RFN | 真实原子笔手写质感；**实测提示**：1 号覆盖样本字 100%，2 号缺简体“气”字，气泡水文案请选用 1 号。 |
| **Jua**（韩系卡通圆体） | `Jua/` (`Jua-Regular.ttf`) | Google Fonts · [google/fonts (ofl/jua)](https://github.com/google/fonts/tree/main/ofl/jua) | `SIL OFL 1.1` | 无 | 圆润憨态韩系手写毛刷体，适合韩风果茶、酸奶与软糖零食包装。 |
| **Kaushan Script** | `KaushanScript/` (`KaushanScript-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/kaushanscript)](https://github.com/google/fonts/tree/main/ofl/kaushanscript) | `SIL OFL 1.1` | `Kaushan Script` | 笔触粗犷豪迈，与清爽几何无衬线混排反差极佳。 |
| **荆南麦圆体** | `KNMaiyuan/` (`KNMaiyuan-Regular.ttf`) | `v1.20` · [maoken-fonts/KNMaiyuan](https://github.com/maoken-fonts/KNMaiyuan) | `SIL OFL 1.1` | 无 | 17,491 字形，常用简体 `105/105` 全覆盖；甜美亲切，快消与年轻社交图文高频佳选。 |
| **苦累蛙圆体** Kurewa Gothic | `KurewaGothic/` (`CjkTc-Regular`, `Bold.ttf`) | `v1.071` · [max32002/kurewa-gothic](https://github.com/max32002/kurewa-gothic) | `SIL OFL 1.1` | 无额外 RFN | 带俏皮弯钩笔意的萌系圆体（常用简体全覆盖），手帐与零食包装常用。 |
| **Lobster**（西文） | `Lobster/` (`Lobster-Regular.ttf`) | Google Fonts · [google/fonts (ofl/lobster)](https://github.com/google/fonts/tree/main/ofl/lobster) | `SIL OFL 1.1` | `Lobster` | 经典粗圆复古连笔草书展示体，甜品、复古汽水英文高频用字。 |
| **霞鹜 975 圆体** | `Lxgw975Yuan/` (`LXGW975YuanSC-400W.ttf`, `LXGW975YuanSC-700W.ttf`) | `26.07.26` · [lxgw/975Yuan](https://github.com/lxgw/975Yuan) | `SIL OFL 1.1` | `霞鹜`, `落霞孤鹜`, `LXGW` | 30,661 字形，双字重覆盖广泛；比普通卡通圆体更现代克制，兼具可爱与可读性。 |
| **马路口圆体 SC** Maruko Gothic | `MarukoGothic/` (`CJKsc-Regular`, `Medium.ttf`) | `v1.015` · [max32002/maruko-gothic](https://github.com/max32002/maruko-gothic) | `SIL OFL 1.1` | 无额外 RFN | 基于 Zen Maru Gothic 补全简体三万余字，Q 弹清秀，果茶乳饮佳选。 |
| **Mochiy Pop One**（年糕团子 POP） | `MochiyPopOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/mochiypopone)](https://github.com/google/fonts/tree/main/ofl/mochiypopone) | `SIL OFL 1.1` | 无 | 软糯团子感日系手写 POP 卡通体（`14,000+` 字形），促销与萌系奶茶首选。 |
| **M PLUS Rounded 1c**（日系丸文字） | `MPLUSRounded1c/` (`Thin` 至 `Black` 6 字重) | Google Fonts · [coz-m/MPLUS_FONTS](https://github.com/coz-m/MPLUS_FONTS) | `SIL OFL 1.1` | 无 | 日本经典全字重丸文字体（常见汉字 `68/105`），纤细到超粗皆宜。 |
| **内海字体** NaikaiFont | `NaikaiFont/` (`Regular`, `Bold.ttf`) | `v1.89` · [max32002/naikaifont](https://github.com/max32002/naikaifont) | `SIL OFL 1.1` | 无额外 RFN | 基于濑户字体补全近五万字形的温馨手写体（测试集 `7/7`），适合果茶与轻松消费文案。 |
| **何某手写体** NaniFont | `NaniFont/` (`Regular`, `Bold.ttf`) | `v1.046` · [max32002/nanifont](https://github.com/max32002/nanifont) | `SIL OFL 1.1` | 无额外 RFN | 稚拙童趣手写卡通体（`24,000+` 字，简体全覆盖），儿童饮品与甜品绝佳。 |
| **粉圆体** jf open huninn | `OpenHuninn/` (`jf-openhuninn-2.1.ttf`) | `v2.1` · [justfont/open-huninn-font](https://github.com/justfont/open-huninn-font) | `SIL OFL 1.1` | `open huninn`, `huninn` | 基于 Kosugi Maru 优化的甜美日常圆体（偏繁体基准，测试集 `77/105`，冷僻简体需核对）。 |
| **Pacifico**（西文） | `Pacifico/` (`Pacifico-Regular.ttf`) | Google Fonts · [google/fonts (ofl/pacifico)](https://github.com/google/fonts/tree/main/ofl/pacifico) | `SIL OFL 1.1` | 无 | 五十年代冲浪文化手写毛刷连笔体，阳光果饮与夏日联名绝佳。 |
| **Permanent Marker**（西文） | `PermanentMarker/` (`PermanentMarker-Regular.ttf`) | Google Fonts · [google/fonts (apache/permanentmarker)](https://github.com/google/fonts/tree/main/apache/permanentmarker) | `Apache 2.0` | 无 RFN 限制 | 街头粗马克笔手写体，涂鸦风、滑板潮饮与联名限定广告极具个性。 |
| **Pinyon Script** | `PinyonScript/` (`PinyonScript-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/pinyonscript)](https://github.com/google/fonts/tree/main/ofl/pinyonscript) | `SIL OFL 1.1` | 无 | 典型 Copperplate 风格高倾斜连笔花体，大字号标题搭配极简衬线副标尽显贵气。 |
| **大波浪圆体** PopGothic | `PopGothic/` (`Regular`, `Bold.ttf`) | `v2.143` · [max32002/pop-gothic](https://github.com/max32002/pop-gothic) | `SIL OFL 1.1` | 无额外 RFN | 基于 Hachi Maru Pop 补字改造的气泡圆体（偏繁体基准，`5/7`），适合甜品软饮。 |
| **Potta One**（胖刷 POP 卡通） | `PottaOne/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/pottaone)](https://github.com/google/fonts/tree/main/ofl/pottaone) | `SIL OFL 1.1` | 无 | 饱满粗刷弹力 POP 卡通体（含汉字支持），适合趣味餐饮与饮品宣传。 |
| **资源圆体 CN** Resource Han Rounded | `ResourceHanRoundedCN/` (`Regular`, `Medium`, `Bold`, `Heavy.ttf`) | `v0.990` · [CyanoHao/Resource-Han-Rounded](https://github.com/CyanoHao/Resource-Han-Rounded) | `SIL OFL 1.1` | `Source` (继承) | 基于思源黑体 CN 规范字形圆角化的高完整度开源圆体，亲和圆润零缺字风险。 |
| **Sacramento**（西文细花体） | `Sacramento/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/sacramento)](https://github.com/google/fonts/tree/main/ofl/sacramento) | `SIL OFL 1.1` | 无 | 极简单线复古签名体，高定香水、植物系饮品轻奢质感突出。 |
| **Satisfy** | `Satisfy/` (`Satisfy-Regular.ttf`) | `Google Fonts` · [google/fonts (apache/satisfy)](https://github.com/google/fonts/tree/main/apache/satisfy) | `Apache 2.0` | 无 | `Apache 2.0` 协议无 RFN 限制，商业广告、转曲二次设计与衍生使用均极其自由。 |
| **Titan One**（西文） | `TitanOne/` (`TitanOne-Regular.ttf`) | Google Fonts · [google/fonts (ofl/titanone)](https://github.com/google/fonts/tree/main/ofl/titanone) | `SIL OFL 1.1` | `Titan` | 胖圆卡通大字，非常适合果汁气泡水、维C饮品的英文品名或甜度标示。 |
| **小赖字体** Xiaolai | `Xiaolai/` (`Xiaolai-Regular.ttf`) | `v3.126` · [lxgw/kose-font](https://github.com/lxgw/kose-font) | `SIL OFL 1.1` | `Kose`, `小赖` 等 | 基于濑户字体补齐简体的温馨可爱手写体，果茶、酸奶、儿童饮品绝佳。 |
| **悠哉字体** Yozai | `Yozai/` (`Light`, `Regular`, `Medium.ttf`) | `v0.868` · [lxgw/yozai-font](https://github.com/lxgw/yozai-font) | `SIL OFL 1.1` | `Y.Oz`, `YOz` | 简体 `105/105` 全覆盖的轻松温柔日常手写体，轻食与果茶首选。 |
| **Yusei Magic**（日系油性笔） | `YuseiMagic/` (`YuseiMagic-Regular.ttf`) | Google Fonts · [google/fonts (ofl/yuseimagic)](https://github.com/google/fonts/tree/main/ofl/yuseimagic) | `SIL OFL 1.1` | 无 | 粗头油性记号笔日系手写体（日文基准，测试集 `5/7`），便利店 POP 货架签佳选。 |
| **站酷快乐体** ZCOOL KuaiLe | `ZCOOLKuaiLe/` (`ZCOOLKuaiLe-Regular.ttf`) | Google Fonts · [google/fonts (ofl/zcoolkuaile)](https://github.com/google/fonts/tree/main/ofl/zcoolkuaile) | `SIL OFL 1.1` | 无 | 轻松活泼的手绘卡通圆体，休闲零食、果茶饮品与年轻化推广极佳。 |
| **站酷小薇 LOGO 体** ZCOOL XiaoWei | `ZCOOLXiaoWei/` (`ZCOOLXiaoWei-Regular.ttf`) | Google Fonts · [google/fonts (ofl/zcoolxiaowei)](https://github.com/google/fonts/tree/main/ofl/zcoolxiaowei) | `SIL OFL 1.1` | 无 | 兼具手写温度与微衬线收尾的精致艺术体，适合女性向饮品与花茶。 |

### 06 编程等宽与复古打字机（`fonts/06-monospace-code/`，共 17 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atkinson Hyperlegible Mono** | `AtkinsonHyperlegibleMono/` (`[wght]`, `Italic[wght].ttf`) | `v2.001` · [google/fonts (ofl/atkinsonhyperlegiblemono)](https://github.com/google/fonts/tree/main/ofl/atkinsonhyperlegiblemono) | `SIL OFL 1.1` | 无 | 无障碍高辨识等宽可变体，极其适合序列号、生产批号、代码演示与技术仪表盘。 |
| **Cascadia Code**（微软等宽） | `CascadiaCode/` (`Regular`, `SemiBold`, `Bold`, `Italic.ttf`) | `v2407.24` · [microsoft/cascadia-code](https://github.com/microsoft/cascadia-code) | `SIL OFL 1.1` | `Cascadia Code` | 微软官方开源终端等宽字体（支持编程连字），字形饱满清晰。 |
| **Courier Prime**（剧本打字机） | `CourierPrime/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | `v3.018` · [google/fonts (ofl/courierprime)](https://github.com/google/fonts/tree/main/ofl/courierprime) | `SIL OFL 1.1` | 无 | 经典 Courier 打字机字体的现代高清优化版，兼具打字机韵味与极佳正文印刷清晰度。 |
| **Cutive Mono** | `CutiveMono/` (`CutiveMono-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/cutivemono)](https://github.com/google/fonts/tree/main/ofl/cutivemono) | `SIL OFL 1.1` | 无 | 比做旧故障打字机更干净优雅，适合需要“文艺打字机感”的长段英文说明。 |
| **Fira Code**（编程连字等宽） | `FiraCode/` (`FiraCode[wght].ttf`) | `v6.2` · [tonsky/FiraCode](https://github.com/tonsky/FiraCode) | `SIL OFL 1.1` | 无 | 开源编程连字等宽字体标杆，适合极客包装、代码展示与技术参数标签。 |
| **Geist Mono**（极简等宽） | `GeistMono/` (`[wght]`, `Italic[wght].ttf`) | `v1.10.0` · [vercel/geist-font](https://github.com/vercel/geist-font) | `SIL OFL 1.1` | 无 | 瑞士极简风格等宽可变体，数字与符号对齐严谨，极具当代设计感。 |
| **IBM Plex Mono**（工业等宽） | `IBMPlexMono/` (`Regular`, `Medium`, `SemiBold`, `Bold`, `Italic.ttf`) | Google Fonts · [google/fonts (ofl/ibmplexmono)](https://github.com/google/fonts/tree/main/ofl/ibmplexmono) | `SIL OFL 1.1` | `Plex` | 带有优雅人文机械感与斜体细节的等宽家族，适合生产批号与精密规格标签。 |
| **Inconsolata** | `Inconsolata/` (`Inconsolata[wdth,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/inconsolata)](https://github.com/google/fonts/tree/main/ofl/inconsolata) | `SIL OFL 1.1` | 无 | 双轴可变版本灵活适配窄栏标签、技术手册与代码块排版。 |
| **Intel One Mono** | `IntelOneMono/` (`IntelOneMono-Bold.ttf`, `IntelOneMono-BoldItalic.ttf`, `IntelOneMono-Italic.ttf` 等 5 文件) | `Google Fonts` · [google/fonts (ofl/intelonemono)](https://github.com/google/fonts/tree/main/ofl/intelonemono) | `SIL OFL 1.1` | `Intel` | 兼具专业代码高辨识与无障碍易读特征；RFN 为 `Intel`。 |
| **JetBrains Mono**（西文等宽） | `JetBrainsMono/` (`Regular`, `Bold`, `Italic`, `BoldItalic.ttf`) | `v2.304` · [JetBrains/JetBrainsMono](https://github.com/JetBrains/JetBrainsMono) | `SIL OFL 1.1` | `JetBrains Mono` | 含正斜体，字符区分度极高的工业等宽字体，适合条码与配料数字。 |
| **Major Mono Display** | `MajorMonoDisplay/` (`MajorMonoDisplay-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/majormonodisplay)](https://github.com/google/fonts/tree/main/ofl/majormonodisplay) | `SIL OFL 1.1` | 无 | 极具辨识度的先锋极客展示字体，适合极少字母的品牌主视觉或副标编号。 |
| **Maple Mono CN**（中英等宽） | `MapleMonoCN/` (`Regular`, `Bold.ttf`) | `v7.9` · [subframe7536/maple-font](https://github.com/subframe7536/maple-font) | `SIL OFL 1.1` | `Maple Mono` | 中英文 2:1 严格对齐圆角等宽体，成分参数表与科技感排版绝配。 |
| **Martian Mono** | `MartianMono/` (`MartianMono[wdth,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/martianmono)](https://github.com/google/fonts/tree/main/ofl/martianmono) | `SIL OFL 1.1` | 无 | 比普通细等宽更有视觉存在感，非常适合作为科技饮品营养标签与编号主标。 |
| **Monaspace Neon** | `MonaspaceNeon/` (`MonaspaceNeon-Bold.otf`, `MonaspaceNeon-BoldItalic.otf`, `MonaspaceNeon-Italic.otf` 等 4 文件) | `v1.101` · [githubnext/monaspace](https://github.com/githubnext/monaspace) | `SIL OFL 1.1` | `Monaspace`, `Neon` 等 | 注意 RFN 包含 `Monaspace` 及其五种子家族名；科技品牌包装与代码展示标杆级等宽。 |
| **Share Tech Mono**（西文等宽） | `ShareTechMono/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/sharetechmono)](https://github.com/google/fonts/tree/main/ofl/sharetechmono) | `SIL OFL 1.1` | 无 | 硬朗切角终端风等宽体，适合机能风技术参数与批号标注。 |
| **Special Elite**（做旧打字机） | `SpecialElite/` (`SpecialElite-Regular.ttf`) | `v1.001` · [google/fonts (apache/specialelite)](https://github.com/google/fonts/tree/main/apache/specialelite) | `Apache 2.0` | 无 RFN 限制 | Apache 2.0 极宽松授权的老式打字机斑驳墨迹体，档案标签与复古咖啡盒英文首选。 |
| **Victor Mono** | `VictorMono/` (`VictorMono-Italic[wght].ttf`, `VictorMono[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/victormono)](https://github.com/google/fonts/tree/main/ofl/victormono) | `SIL OFL 1.1` | 无 | 纤细比例优雅独特，搭配其斜体版形成鲜明视觉节奏。 |

### 07 像素点阵与电子数码管（`fonts/07-pixel-retro/`，共 17 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **方舟像素字体** Ark Pixel | `ArkPixel/` (`12px-proportional/monospaced-zh_hans.ttf`) | `v2026.11.10` · [TakWolf/ark-pixel-font](https://github.com/TakWolf/ark-pixel-font) | `SIL OFL 1.1` | 无额外 RFN | 开源 `12px` 泛中日韩像素黑体（含比例与等宽简体版），游戏潮饮联名首选（注：源码 MIT、字库文件按 `OFL.txt` 发布）。 |
| **寒蝉点阵体** ChillBitmap | `ChillBitmap/` (`7px`, `16px.ttf`) | `v2.502` · [Warren2060/ChillBitmap](https://github.com/Warren2060/ChillBitmap) | `SIL OFL 1.1` | `ChillBitmap` | `7px` 与 `16px` 双精度像素点阵（简体 `105/105`），满足硬核与高清复古需求。 |
| **寒蝉月影像素** | `ChillMoonmono/` (`ChillMoonMono.otf`) | `v1.000` · [Warren2060/ChillMoonmono](https://github.com/Warren2060/ChillMoonmono) | `SIL OFL 1.1` | 无 | 经核验含 908 个拉丁/符号字形（纯西文/数字像素等宽，无汉字），适合英文像素 UI 与标签。 |
| **俐方体11号** Cubic 11 | `Cubic11/` (`Cubic_11.ttf`) | `v1.500` · [ACh-K/Cubic-11](https://github.com/ACh-K/Cubic-11) | 自由软件商用许可 | 无限制 | `11x11` 复古点阵像素字体，游戏 IP 联名罐、电竞能量饮料亮点配字。 |
| **DotGothic16**（日系点阵黑） | `DotGothic16/` (`DotGothic16-Regular.ttf`) | Google Fonts · [google/fonts (ofl/dotgothic16)](https://github.com/google/fonts/tree/main/ofl/dotgothic16) | `SIL OFL 1.1` | 无 | 经典 `16x16` 复古掌机点阵黑体（日文基准，测试集 `5/7`），电子宠物与街机感。 |
| **Doto** | `Doto/` (`Doto[ROND,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/doto)](https://github.com/google/fonts/tree/main/ofl/doto) | `SIL OFL 1.1` | 无 | 当代数码硬件与功能饮料包装极具辨识度的点阵新贵。 |
| **DSEG**（数码管） | `DSEG/` (`DSEG7Classic`, `DSEG14Classic`) | `v0.46` · [keshikan/DSEG](https://github.com/keshikan/DSEG) | `SIL OFL 1.1` | `DSEG` | 真实电子液晶 7 段/14 段数码管，适合生产日期、热量数值与赛博风。 |
| **缝合像素字体** Fusion Pixel | `FusionPixel/` (`12px-proportional/monospaced-zh_hans.ttf`) | `2026.11.10` · [TakWolf/fusion-pixel-font](https://github.com/TakWolf/fusion-pixel-font) | `SIL OFL 1.1` | 无额外 RFN | `12px` 大陆简体专版像素黑体（含比例与等宽版，简体 `105/105`）。 |
| **Handjet** | `Handjet/` (`Handjet[ELGR,ELSH,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/handjet)](https://github.com/google/fonts/tree/main/ofl/handjet) | `SIL OFL 1.1` | 无 | 内置 `ELGR`/`ELSH`/`wght` 轴，可自由在圆点、菱形、方块喷码颗粒之间切换。 |
| **Jacquard 12** | `Jacquard12/` (`Jacquard12-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/jacquard12)](https://github.com/google/fonts/tree/main/ofl/jacquard12) | `SIL OFL 1.1` | 无 | 兼具像素复古与古典哥特锋芒，极其适合潮流联名与电子音乐海报。 |
| **Micro 5** | `Micro5/` (`Micro5-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/micro5)](https://github.com/google/fonts/tree/main/ofl/micro5) | `SIL OFL 1.1` | 无 | 方正紧凑极具 80 年代电子手表与计算器屏幕韵味。 |
| **Pixelify Sans** | `PixelifySans/` (`PixelifySans[wght].ttf`) | `Google Fonts` · [google/fonts (ofl/pixelifysans)](https://github.com/google/fonts/tree/main/ofl/pixelifysans) | `SIL OFL 1.1` | 无 | 在保持硬朗阶梯像素轮廓的同时拥有现代清晰比例，极易融入当代平面设计。 |
| **Press Start 2P**（西文） | `PressStart2P/` (`PressStart2P-Regular.ttf`) | Google Fonts · [google/fonts (ofl/pressstart2p)](https://github.com/google/fonts/tree/main/ofl/pressstart2p) | `SIL OFL 1.1` | `Press Start 2P` | 经典 8-bit 复古街机点阵像素西文，适合搭配中文点阵像素使用。 |
| **Silkscreen**（西文 8-bit 像素） | `Silkscreen/` (`Regular`, `Bold.ttf`) | Google Fonts · [google/fonts (ofl/silkscreen)](https://github.com/google/fonts/tree/main/ofl/silkscreen) | `SIL OFL 1.1` | 无 | 专为小字号像素网格设计的高清 8-bit 复古英文，游戏联名与参数小标绝佳。 |
| **Sixtyfour** | `Sixtyfour/` (`Sixtyfour[BLED,SCAN].ttf`) | `Google Fonts` · [google/fonts (ofl/sixtyfour)](https://github.com/google/fonts/tree/main/ofl/sixtyfour) | `SIL OFL 1.1` | 无 | 与彩字版 `Sixtyfour Convergence` 同门，纯单色矢量版本更方便印刷与转曲。 |
| **Tiny5** | `Tiny5/` (`Tiny5-Italic[BLED,JITT,ROND,wdth,wght].ttf`, `Tiny5[BLED,JITT,ROND,wdth,wght].ttf`) | `Google Fonts` · [google/fonts (ofl/tiny5)](https://github.com/google/fonts/tree/main/ofl/tiny5) | `SIL OFL 1.1` | 无 | 含 `BLED`/`JITT`/`ROND`/`wdth`/`wght` 五大创意轴，玩法极为丰富。 |
| **VT323**（西文 CRT 终端） | `VT323/` (`VT323-Regular.ttf`) | Google Fonts · [google/fonts (ofl/vt323)](https://github.com/google/fonts/tree/main/ofl/vt323) | `SIL OFL 1.1` | 无 | 复刻 DEC VT320 文本终端屏幕扫描线像素感，赛博朋克与复古电子产品风点缀。 |

### 08 开源矢量图标与专业符号（`fonts/08-icons-symbols/`，共 24 个家族）

| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bootstrap Icons** | `BootstrapIcons/` (`bootstrap-icons.ttf`, `.woff2`) | `latest` · [twbs/icons](https://github.com/twbs/icons) | `MIT` | 无 | `MIT` 协议无 RFN 限制；含海量电商、社交、天气、UI、导航与工具图标，支持网页直引与转曲应用。 |
| **Boxicons** | `Boxicons/` (`boxicons.ttf`) | `latest` · [atisawd/boxicons](https://github.com/atisawd/boxicons) | `MIT` | 无 | `MIT` 协议无 RFN 限制；含常规、填充与常见品牌分类图标。 |
| **Devicon** | `Devicon/` (`devicon.ttf`) | `master` · [devicons/devicon](https://github.com/devicons/devicon) | `MIT` | 无 | `MIT` 协议开源（涉及第三方品牌标识时仅用于指向对应技术产品，勿用作自有商标）。 |
| **Fluent System Icons**（微软图标） | `FluentSystemIcons/` (`Regular`, `Filled.ttf`) | `v1.0` · [microsoft/fluentui-system-icons](https://github.com/microsoft/fluentui-system-icons) | `MIT` | 无 RFN 限制 | 万余枚圆角现代 UI 线性与面性桌面图标字库，商业使用与改造极度自由。 |
| **Font Awesome 7 Free**（矢量图标） | `FontAwesomeFree/` (`Solid-900`, `Regular-400`, `Brands-400.otf`) | `v7.3.1` · [FortAwesome/Font-Awesome](https://github.com/FortAwesome/Font-Awesome) | `SIL OFL 1.1` | `Font Awesome` | 全球通用图标字库（仅收录 OFL 授权的桌面字体），涵盖水瓶、环保、认证图标。 |
| **Ionicons** | `Ionicons/` (`ionicons.ttf`) | `v4.6.3` · [ionic-team/ionicons](https://github.com/ionic-team/ionicons) | `MIT` | 无 | `MIT` 协议无 RFN 限制；线条清晰锐利，适合移动端产品展示图与设计说明。 |
| **Libre Barcode 128 Text**（Code128） | `LibreBarcode128Text/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/librebarcode128text)](https://github.com/google/fonts/tree/main/ofl/librebarcode128text) | `SIL OFL 1.1` | 无 | 支持全 ASCII 的高密度 Code128 条码字体，工业机能风包装细节装饰佳选。 |
| **Libre Barcode 39 Text**（Code39） | `LibreBarcode39Text/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/librebarcode39text)](https://github.com/google/fonts/tree/main/ofl/librebarcode39text) | `SIL OFL 1.1` | 无 | 输入 `*内容*` 生成带底部数字的 Code39 条码，适合潮牌视觉装饰与内部编号。 |
| **Libre Barcode EAN13 Text**（EAN13） | `LibreBarcodeEAN13Text/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/librebarcodeean13text)](https://github.com/google/fonts/tree/main/ofl/librebarcodeean13text) | `SIL OFL 1.1` | 无 | 排版国际商品 EAN-13 条码形态（正式零售印前须以 GS1 专业软件复核校验位）。 |
| **Lucide Icons**（极简社区图标） | `LucideIcons/` (`lucide.ttf`) | `v1.0` · [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | `ISC`（含部分 Feather `MIT` 图标） | 无 RFN 限制 | 继承自 Feather Icons 的现代极简线性图标字库，线条均匀耐看。 |
| **Material Symbols Outlined**（谷歌图标） | `MaterialSymbols/` (`MaterialSymbolsOutlined[...].ttf`) | Google Icons · [google/material-design-icons](https://github.com/google/material-design-icons) | `Apache 2.0` | 无 RFN 限制 | 极简线性矢量图标字体，支持输入英文连字词（如 `eco`、`recycling`）直出图标。 |
| **Noto Color Emoji**（彩色矢量 Emoji） | `NotoColorEmoji/` (`NotoColorEmoji-Regular.ttf`) | Google Fonts · [google/fonts (ofl/notocoloremoji)](https://github.com/google/fonts/tree/main/ofl/notocoloremoji) | `SIL OFL 1.1` | 无 | 现代 COLRv1 彩色矢量 Emoji，无损缩放，适合新媒体海报与社交营销物料（传统印厂交付前建议转曲或高精度栅格化）。 |
| **Noto Emoji**（单色矢量符号） | `NotoEmoji/` (`NotoEmoji[wght].ttf`) | Google Fonts · [google/fonts (ofl/notoemoji)](https://github.com/google/fonts/tree/main/ofl/notoemoji) | `SIL OFL 1.1` | 无 | 可变粗细的单色线稿/实心 Emoji，转曲填色后可直接印刷于罐体与物料。 |
| **Noto Music**（国际乐谱符号） | `NotoMusic/` (`NotoMusic-Regular.ttf`) | Google Fonts · [google/fonts (ofl/notomusic)](https://github.com/google/fonts/tree/main/ofl/notomusic) | `SIL OFL 1.1` | 无 | 完整收录西方五线谱、谱号与音符记号，音乐节联名与黑胶文化物料绝配。 |
| **Noto Egyptian** | `NotoSansEgyptianHieroglyphs/` (`NotoSansEgyptianHieroglyphs-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/notosansegyptianhieroglyphs)](https://github.com/google/fonts/tree/main/ofl/notosansegyptianhieroglyphs) | `SIL OFL 1.1` | 无 | 矢量精度极高，放大至大幅海报或文创周边丝印依然锐利。 |
| **Noto Sans Math** | `NotoSansMath/` (`NotoSansMath-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/notosansmath)](https://github.com/google/fonts/tree/main/ofl/notosansmath) | `SIL OFL 1.1` | 无 | 与库内 `STIX Two Math` 互补，适合无衬线风格的公式、科学科普与数据报告。 |
| **Noto Sans Runic** | `NotoSansRunic/` (`NotoSansRunic-Regular.ttf`) | `Google Fonts` · [google/fonts (ofl/notosansrunic)](https://github.com/google/fonts/tree/main/ofl/notosansrunic) | `SIL OFL 1.1` | 无 | 古朴神秘的线条美学，极适合游戏设定集、威士忌酒标与先锋饰品图案。 |
| **Noto Sans Symbols**（带圈序号/控制符） | `NotoSansSymbols/` (`NotoSansSymbols[wght].ttf`) | `v2.003` · [google/fonts (ofl/notosanssymbols)](https://github.com/google/fonts/tree/main/ofl/notosanssymbols) | `SIL OFL 1.1` | 无 | 可变字重带圈数字序号（`①②③❶❷❸`）、技术控制符号（`⎋⌃⌀⌂`）与杂项符号，与 `Symbols 2` 前后区互补。 |
| **Noto Sans Symbols 2**（通用符号） | `NotoSansSymbols2/` (`Regular.ttf`) | Google Fonts · [google/fonts (ofl/notosanssymbols2)](https://github.com/google/fonts/tree/main/ofl/notosanssymbols2) | `SIL OFL 1.1` | 无 | 收录近三千枚气象、星象、箭头、256 个盲文字符及 `⌘⌥⇧⏎` 等按键机械指示符号，单色纯矢量无损缩放。 |
| **Phosphor Icons**（多字重图标） | `PhosphorIcons/` (`Regular`, `Bold`, `Fill.ttf`) | `v2.1.2` · [phosphor-icons/web](https://github.com/phosphor-icons/web) | `MIT` | 无 RFN 限制 | 设计师青睐的高一致性开源图标库（含三套字重），适合包装信息图与 UI 界面。 |
| **STIX Two Math**（数学公式体） | `STIXTwoMath/` (`STIXTwoMath-Regular.ttf`) | Google Fonts · [google/fonts (ofl/stixtwomath)](https://github.com/google/fonts/tree/main/ofl/stixtwomath) | `SIL OFL 1.1` | `STIX` | 国际科研/数学排版标准公式字体（含 4,600+ 符号），适合科研成分表与技术手册。 |
| **Symbols Nerd Font**（开发终端图标） | `SymbolsNerdFont/` (`Regular`, `Mono-Regular.ttf`) | `v3.5.1` · [ryanoasis/nerd-fonts](https://github.com/ryanoasis/nerd-fonts) | `MIT`（内含 `OFL`/`MIT` 图标集） | 无 RFN 限制 | 聚合 10,000+ 编程、Git 分支、Powerline 与终端图标的纯符号补丁字体（含常规与等宽两套），技术文档与极客物料标配。 |
| **Tabler Icons**（2px 线性图标） | `TablerIcons/` (`tabler-icons.ttf`) | `v3.57.0` · [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | `MIT` | 无 RFN 限制 | 收录超五千枚像素对齐 2px 线性矢量图标，电商、物流与产品功能标识极全。 |
| **Weather Icons**（气象环境图标） | `WeatherIcons/` (`weathericons-regular-webfont.ttf`) | `v1.100` · [erikflowers/weather-icons](https://github.com/erikflowers/weather-icons) | `SIL OFL 1.1` | 无 | 收录 200+ 晴雨雷雪、风级风向、月相潮汐与温度气压纯矢量图标，适合冷链物流、户外装备与气象看板。 |
<!-- AUTO-GENERATED:COMPLIANCE-TABLES:END -->

---

## 三、 为何仍主动排除“闭源企业免费商用字体”

市场上部分高频流传的免费商用字体（如**阿里巴巴普惠体、OPPO Sans、HarmonyOS Sans、MiSans、优设标题黑、部分闭源站酷字体**），虽然声明可免费用于商业宣传，但均属于**闭源授权**而非标准开源字体：
* 不允许对字库文件本身进行二次开发或基于修改字形重制开源字体包；
* 授权解释权归发布企业所有，未来新版本条款可能随企业法务政策收紧。
* 若在绝对零法务灰区的原则下从事商业饮料罐大批量生产与设计二次加工，上述 **293 个纯开源字体家族** 是最安全、最自由的基石选择。

> **开源边界客观说明**：在纯正的 `SIL OFL 1.1` 中文开源字库生态中，传统“魏碑”与高成熟度简体全覆盖“汉隶”仍属行业性稀缺空白（例如部分网络可见的第三方“魏碑/隶书”使用自定义非标准协议或无正式开源授权原件，本库经实测协议原件后已严格排除）。目前库内通过带隶意笔画设计的**寒蝉宽黑体（Chill K Sans）**、常用字高覆盖的战国古篆**敬峰中山王篆（JFZSKSealScript，91/105）**，以及简体全覆盖的**钟齐龙藏体（Long Cang）**、**演示夏行楷**、**演示春风楷**与复古美术黑体**WDXL 润滑体 SC / 狮尾斧头黑体 SC / 狮尾半月体 SC / 馒头黑体**实现了纯开源合法覆盖。

---

## 四、 印前交付检查清单（Pre-flight Checklist）

1. **大字转曲与 COLRv0/v1 彩色艺术字印前处理**：发给饮料罐印厂（易拉罐金属印制、收缩膜套标印刷）的 `.ai` / `.pdf` 文件，**务必将全部文字与矢量图标字体转曲**；若使用 `Noto Color Emoji` 或 `Nabla`、`Bungee Spice`、`Bungee Tint`、`Honk`、`Foldit`、`Kalnia Glaze`、`Sixtyfour Convergence`、`Cairo Play`、`Reem Kufi Fun` 等 **COLRv0/v1 彩色矢量艺术字**且传统印前 RIP 不支持 COLR/CPAL，请在导出 PDF/印刷前预先转为 CMYK 高精度位图或拆分矢量色块图层，避免印厂缺字或失色事故。
2. **小字可读性、无障碍防混淆与生僻字兜底**：饮料罐背面配料表与营养成分表多印刷于弧面金属或高反光热缩膜上，建议正文最小字号不低于 **5.5pt 至 6pt**，优先选用 `思源黑体 CN Regular/Medium`、`霞鹜新晰黑` 或 `更纱黑体 UI SC`；英文数字防混淆与低视力友好物料可选用 `Atkinson Hyperlegible Next/Mono`、`Lexend`、`Andika`、`Inclusive Sans`、`Readex Pro`、`Intel One Mono`；遇到极其冷僻的人名/地名/古茶名缺字时，使用 `Plangothic P1 + P2`（遍黑体）或 `一点明朝体（I.Ming）` 进行字体栈兜底。使用 `ExtraLight`/`Light` 纤细字重时建议适当放大字号或提高对比度，避免印刷糊版或断线。
3. **繁体/日系基准字库与预览版复核**：`ButTaiwan` 台湾开源家族（源石/源样/源云/源流/源泉/芫荽体）、`粉圆体`（测试集 `77/105`）、`莫大毛笔`（`6/7`）、`馒头黑体`（`6/7`，简体 `86/105`）、`大波浪圆体`（`5/7`）、日系字库（`Dela Gothic One` / `Rampart One` / `Stick` / `Shippori Antique` / `Yuji Syuku` / `Yuji Boku` / `Yuji Mai` / `Kaisei Decol` / `Kaisei Tokumin` / `Shippori Mincho` / `Hina Mincho`（`5/7`，简体 `86/105`）/ `Zen Old Mincho` / `Zen Antique` / `Hachi Maru Pop` / `M PLUS Rounded 1c` / `Yusei Magic` / `DotGothic16`）、`敬峰中山王篆`（`91/105`）、**`霞鹜篆书`（`v0.001-alpha.10.8`，302 字形 / 207 汉字，常用简体 `26/105`）**与 `清松手写体 2号`、`朱雀仿宋（v0.212）` 在最终交付印厂前，务必用设计稿实际全部汉字目视检查一遍（例如实测发现清松 2 号缺“气”字，部分日系字体缺简体“纯/开”字，此时应改用同风格简体全覆盖字体或由设计师补字转曲）。
4. **条形码字体使用边界**：`Libre Barcode 39/128/EAN13 Text` 非常适用于潮流装饰、内部仓储标签或排版示意；若用于需要商超 POS 机高速扫码结算的正式商品零售外包装条形码，请务必在出片前使用符合 GS1 国际标准的专业条码生成/校验工具核对静区留白（Quiet Zone）、条宽削减量（BWR）及校验位，避免印后扫码失灵。
