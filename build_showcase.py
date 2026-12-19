#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
纯开源商用字体画册构建与审计脚本（build_showcase.py）
功能：
1. 以 fonts-catalog.json 作为唯一数据源（SSOT），执行完整目录与协议原件前置审计（validate_catalog）。
2. 按固定文案策略与专属 sampleText，利用 fontTools 抽取极简 WOFF2 子集至 cache/subsets/；
   对含 COLR/CPAL 表的 COLRv1 彩色字体自动跳过破坏性实例化，保证渐变色板表完整保留。
3. 将子集编码为 Base64 Data URI 内联写回 font-showcase.html，并依据 fonts-catalog.json
   动态渲染 8 大风格大类 × 5 语种 × 14 细粒度标签筛选栏，输出零外链单文件画册。
4. 支持 --export-tables 导出供 README.md 与 COMPLIANCE_GUIDE.md 同步使用的 Markdown 表格，
   支持 --check-docs 校验两份文档与元数据中心的一致性。
"""

import argparse
import base64
from collections import Counter
import html as html_lib
import io
import json
import re
import sys
from pathlib import Path
from typing import Optional, Tuple

from fontTools.subset import Options, Subsetter, load_font
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT_DIR = Path(__file__).resolve().parent
CATALOG_PATH = ROOT_DIR / "fonts-catalog.json"
HTML_PATH = ROOT_DIR / "font-showcase.html"
README_PATH = ROOT_DIR / "README.md"
COMPLIANCE_PATH = ROOT_DIR / "COMPLIANCE_GUIDE.md"
CACHE_SUBSET_DIR = ROOT_DIR / "cache" / "subsets"
EXPORT_TABLES_PATH = ROOT_DIR / "cache" / "exported_tables.md"

FIXED_TRIAL_TEXT = "纯开源商用字体chunkaiyuanshangyongziti"
FIXED_LATIN_TEXT = "chunkaiyuanshangyongziti"
PLANGOTHIC_SAMPLE = "𠮷 𪚥 𰻞 𫖮 𬭚 爨 · 纯开源商用字体chunkaiyuanshangyongziti"

OLD_CATEGORY_DIRS = (
    "01-display-title",
    "02-modern-sans",
    "03-handwriting-rounded",
    "04-serif-classic",
    "05-icons-symbols",
)


def load_catalog() -> dict:
    """加载单一数据源 fonts-catalog.json。"""
    if not CATALOG_PATH.exists():
        raise FileNotFoundError(f"找不到元数据中心: {CATALOG_PATH}")
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def has_license_file(family_path: Path) -> bool:
    """判断家族目录内是否存在开源授权原件。"""
    for f in family_path.iterdir():
        if not f.is_file():
            continue
        low = f.name.lower()
        if "license" in low or "ofl" in low or "copying" in low:
            return True
    return False


def validate_catalog(catalog: dict) -> None:
    """校验元数据、磁盘 8 大目录结构、孤儿目录及授权原件完整性。"""
    fonts_dir = ROOT_DIR / "fonts"
    categories = catalog.get("categories", [])
    cat_ids = {c["id"] for c in categories}
    lang_ids = {l["id"] for l in catalog.get("langs", [])}
    tag_ids = {t["id"] for t in catalog.get("tags", [])}

    # 1. 校验一级目录结构
    disk_top_dirs = {d.name for d in fonts_dir.iterdir() if d.is_dir()}
    if disk_top_dirs != cat_ids:
        raise RuntimeError(
            f"fonts/ 一级目录与 catalog 不一致！磁盘={sorted(disk_top_dirs)}, 预期={sorted(cat_ids)}"
        )

    # 2. 扫描磁盘所有家族目录
    disk_families = set()
    for cat_id in sorted(disk_top_dirs):
        for fam_dir in (fonts_dir / cat_id).iterdir():
            if fam_dir.is_dir():
                disk_families.add((cat_id, fam_dir.name))

    # 3. 校验 families 元数据与协议原件
    families = catalog.get("families", [])
    catalog_fam_keys = set()
    for fam in families:
        key = (fam["category"], fam["familyDir"])
        if key in catalog_fam_keys:
            raise RuntimeError(f"families 存在重复家族记录: {key}")
        catalog_fam_keys.add(key)
        fam_path = fonts_dir / fam["category"] / fam["familyDir"]
        if not fam_path.is_dir():
            raise FileNotFoundError(f"家族目录不存在: {fam_path}")
        if not has_license_file(fam_path):
            raise RuntimeError(f"家族目录缺少 LICENSE/OFL 授权原件: {fam_path}")

    if disk_families != catalog_fam_keys:
        orphan = sorted(disk_families - catalog_fam_keys)
        missing = sorted(catalog_fam_keys - disk_families)
        raise RuntimeError(f"磁盘家族目录与 catalog 不一致！孤儿={orphan}, 缺失={missing}")

    # 4. 校验每条展字重条目
    seen_ids = set()
    seen_css = set()
    font_fam_keys = set()
    for meta in catalog.get("fonts", []):
        fid = meta["id"]
        css = meta["cssFamily"]
        if fid in seen_ids:
            raise RuntimeError(f"fonts 存在重复 id: {fid}")
        if css in seen_css:
            raise RuntimeError(f"fonts 存在重复 cssFamily: {css}")
        seen_ids.add(fid)
        seen_css.add(css)

        if meta["category"] not in cat_ids:
            raise RuntimeError(f"{fid} 的 category 无效: {meta['category']}")
        if meta["scriptLang"] not in lang_ids:
            raise RuntimeError(f"{fid} 的 scriptLang 无效: {meta['scriptLang']}")
        for t in meta.get("tags") or []:
            if t not in tag_ids:
                raise RuntimeError(f"{fid} 包含未定义 tag: {t}")

        expected_prefix = f"fonts/{meta['category']}/"
        if not meta["localPath"].startswith(expected_prefix):
            raise RuntimeError(f"{fid} 的 localPath 未归属目录 {expected_prefix}: {meta['localPath']}")

        parts = meta["localPath"].split("/")
        if len(parts) < 4:
            raise RuntimeError(f"{fid} 的 localPath 格式异常: {meta['localPath']}")
        font_fam_keys.add((parts[1], parts[2]))

        for rel in [meta["localPath"], *meta.get("extraPaths", [])]:
            full = ROOT_DIR / rel
            if not full.is_file():
                raise FileNotFoundError(f"{fid} 找不到字体文件: {full}")

    missing_in_fonts = sorted(disk_families - font_fam_keys)
    if missing_in_fonts:
        raise RuntimeError(f"以下家族目录未被 fonts 展字重引用: {missing_in_fonts}")


def get_target_text(font_meta: dict) -> str:
    """根据字体语种与特殊属性，决定其固定展示文案及需要抽取的字符集合。"""
    if font_meta["id"] == "Plangothic":
        return PLANGOTHIC_SAMPLE
    if font_meta.get("sampleText"):
        return font_meta["sampleText"]
    if font_meta.get("isCjk"):
        return FIXED_TRIAL_TEXT
    return FIXED_LATIN_TEXT


def parse_target_weight(font_meta: dict) -> Optional[int]:
    """从 enName 中解析可变字体的目标字重实例值（如 wght=700）。"""
    match = re.search(r"wght=(\d+)", font_meta.get("enName", ""))
    return int(match.group(1)) if match else None


def subset_to_woff2(
    src_path: Path,
    text: str,
    target_weight: Optional[int] = None,
    cache_name: Optional[str] = None,
    require_color: bool = False,
) -> Tuple[bytes, int, bool]:
    """将源字体文件按给定文本精确子集化并压缩为 WOFF2 字节流，返回 (woff2_bytes, 保留字形数, 是否含COLR)。"""
    font = load_font(str(src_path), Options())
    is_color = "COLR" in font and "CPAL" in font

    # 若为非彩色可变字体且指定了目标字重，优先实例化静态字重以剔除 gvar/fvar 体积开销；
    # 对 COLRv1 彩色字体跳过静态实例化，避免破坏 PaintVar* 彩色渐变指令。
    if (not is_color) and ("fvar" in font) and (target_weight is not None):
        axes = {axis.axisTag: axis for axis in font["fvar"].axes}
        if "wght" in axes:
            axis = axes["wght"]
            clamped = max(axis.minValue, min(axis.maxValue, float(target_weight)))
            axis_limits = {
                tag: ax.defaultValue for tag, ax in axes.items() if tag != "wght"
            }
            axis_limits["wght"] = clamped
            try:
                font = instancer.instantiateVariableFont(font, axis_limits, inplace=True)
            except Exception:
                font = load_font(str(src_path), Options())

    options = Options()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.notdef_outline = True
    options.recalc_bounds = True
    options.recalc_timestamp = False
    options.drop_tables += ["DSIG", "meta"]

    subsetter = Subsetter(options=options)
    subsetter.populate(text=text)
    try:
        subsetter.subset(font)
    except Exception:
        # 少数第三方字体的 GSUB/GPOS 布局表存在格式瑕疵时，仅剔除布局表后回退子集化（严禁丢弃 COLR/CPAL）
        font.close()
        font = load_font(str(src_path), Options())
        for tbl in ("GSUB", "GPOS"):
            if tbl in font:
                del font[tbl]
        subsetter = Subsetter(options=options)
        subsetter.populate(text=text)
        subsetter.subset(font)

    if require_color and is_color and ("COLR" not in font or "CPAL" not in font):
        raise RuntimeError(f"COLRv1 彩色字体 {src_path.name} 子集化后丢失 COLR/CPAL 表！")
    is_color = "COLR" in font and "CPAL" in font

    glyph_order = font.getGlyphOrder()
    real_glyphs = max(0, len(glyph_order) - 1)

    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    woff2_bytes = buf.getvalue()
    font.close()

    if cache_name:
        CACHE_SUBSET_DIR.mkdir(parents=True, exist_ok=True)
        (CACHE_SUBSET_DIR / cache_name).write_bytes(woff2_bytes)

    return woff2_bytes, real_glyphs, is_color


def build_font_faces(fonts: list[dict]) -> Tuple[str, dict]:
    """生成全部 @font-face 内联规则并返回统计信息。"""
    face_blocks = []
    total_raw_bytes = 0
    total_woff2_bytes = 0
    empty_warnings = []
    color_verified = []

    for meta in fonts:
        text = get_target_text(meta)
        target_wght = parse_target_weight(meta)
        css_family = meta["cssFamily"]

        src_files = [ROOT_DIR / meta["localPath"], *(ROOT_DIR / p for p in meta.get("extraPaths", []))]

        for idx, src_path in enumerate(src_files):
            if not src_path.exists():
                raise FileNotFoundError(f"找不到字体文件: {src_path}")

            total_raw_bytes += src_path.stat().st_size
            suffix = f"_{idx + 1}" if len(src_files) > 1 else ""
            cache_file = f"{meta['id']}{suffix}.woff2"
            cache_path = CACHE_SUBSET_DIR / cache_file
            if (
                cache_path.exists()
                and cache_path.stat().st_mtime
                >= max(src_path.stat().st_mtime, Path(__file__).stat().st_mtime, CATALOG_PATH.stat().st_mtime)
            ):
                woff2_bytes = cache_path.read_bytes()
                tt_tmp = TTFont(io.BytesIO(woff2_bytes), lazy=True)
                real_glyphs = max(0, len(tt_tmp.getGlyphOrder()) - 1)
                is_color = "COLR" in tt_tmp and "CPAL" in tt_tmp
                tt_tmp.close()
            else:
                require_color = "color-font" in (meta.get("tags") or [])
                woff2_bytes, real_glyphs, is_color = subset_to_woff2(
                    src_path,
                    text,
                    target_weight=target_wght,
                    cache_name=cache_file,
                    require_color=require_color,
                )
            if real_glyphs == 0:
                empty_warnings.append(f"{meta['id']} ({src_path.name})")
            if is_color:
                color_verified.append(meta["id"])

            total_woff2_bytes += len(woff2_bytes)
            b64 = base64.b64encode(woff2_bytes).decode("ascii")

            tt_check = TTFont(io.BytesIO(woff2_bytes), lazy=True)
            has_fvar = "fvar" in tt_check
            tt_check.close()

            if has_fvar:
                css_weight = "100 900"
            elif target_wght is not None:
                css_weight = str(target_wght)
            else:
                css_weight = "normal"

            face_blocks.append(
                "@font-face {\n"
                f"  font-family: '{css_family}';\n"
                f"  src: url('data:font/woff2;base64,{b64}') format('woff2');\n"
                f"  font-weight: {css_weight};\n"
                "  font-style: normal;\n"
                "  font-display: swap;\n"
                "}"
            )

    stats = {
        "font_count": len(fonts),
        "face_count": len(face_blocks),
        "raw_mb": round(total_raw_bytes / (1024 * 1024), 2),
        "woff2_kb": round(total_woff2_bytes / 1024, 2),
        "empty_warnings": empty_warnings,
        "color_fonts_verified": color_verified,
    }
    return "\n".join(face_blocks), stats


def update_fonts_metadata(fonts: list[dict]) -> list[dict]:
    """同步更新 FONTS 元数据中的固定文案字段（如 Plangothic 样例文本）。"""
    updated = []
    for meta in fonts:
        item = dict(meta)
        if item["id"] == "Plangothic":
            item["sampleText"] = PLANGOTHIC_SAMPLE
        updated.append(item)
    return updated


def render_filter_bars(catalog: dict, updated_fonts: list[dict]) -> Tuple[str, str, str]:
    """根据 fonts-catalog.json 动态生成 8 大类、5 语种、14 风格标签三组筛选栏 HTML。"""
    total_cnt = len(updated_fonts)
    cat_counts = Counter(f.get("category", "") for f in updated_fonts)
    lang_counts = Counter(f.get("scriptLang", "") for f in updated_fonts)
    tag_counts = Counter()
    for f in updated_fonts:
        for t in f.get("tags") or []:
            tag_counts[t] += 1

    cat_buttons = [f'      <button class="chip active" onclick="filterCategory(\'all\', this)">全部 ({total_cnt})</button>']
    for c in catalog["categories"]:
        cid = c["id"]
        label = html_lib.escape(c.get("shortLabel") or c["label"])
        cat_buttons.append(
            f'      <button class="chip" onclick="filterCategory(\'{cid}\', this)">{label} ({cat_counts[cid]})</button>'
        )
    tabs_html = '<div class="tabs">\n' + "\n".join(cat_buttons) + "\n    </div>"

    lang_buttons = [
        '      <span class="lang-label">语种体系</span>',
        f'      <button class="chip subtle-lang active" onclick="filterLang(\'all\', this)">全部语种 ({total_cnt})</button>',
    ]
    for lg in catalog["langs"]:
        lid = lg["id"]
        label = html_lib.escape(lg["label"])
        lang_buttons.append(
            f'      <button class="chip subtle-lang" onclick="filterLang(\'{lid}\', this)">{label} ({lang_counts[lid]})</button>'
        )
    lang_html = '<div class="lang-tabs">\n' + "\n".join(lang_buttons) + "\n    </div>"

    tag_buttons = [
        '      <span class="lang-label">风格细分</span>',
        f'      <button class="chip subtle-lang active" onclick="filterTag(\'all\', this)">全部风格 ({total_cnt})</button>',
    ]
    for tg in catalog["tags"]:
        tid = tg["id"]
        label = html_lib.escape(tg["label"])
        tag_buttons.append(
            f'      <button class="chip subtle-lang" onclick="filterTag(\'{tid}\', this)">{label} ({tag_counts[tid]})</button>'
        )
    tag_html = '<div class="lang-tabs tag-tabs">\n' + "\n".join(tag_buttons) + "\n    </div>"

    return tabs_html, lang_html, tag_html


def transform_html(html: str, new_font_faces: str, catalog: dict, updated_fonts: list[dict]) -> str:
    """替换 font-showcase.html 中的 @font-face、筛选栏、底部提示与 FONTS 数组。"""
    style_start = html.find("<style>")
    root_start = html.find(":root {")
    if style_start == -1 or root_start == -1:
        raise RuntimeError("未找到 <style> 或 :root { 标记")
    html = (
        html[: style_start + len("<style>")]
        + "\n"
        + new_font_faces
        + "\n\n"
        + html[root_start:]
    )

    cat_num = len(catalog["categories"])
    lang_num = len(catalog["langs"])
    tag_num = len(catalog["tags"])

    old_note_re = re.compile(r'<section class="note-box">.*?</section>', re.S)
    new_note = (
        '<section class="note-box">\n'
        '    <strong>单文件轻量子集说明：</strong>\n'
        f'    本画册已内联固定文案（<code>纯开源商用字体chunkaiyuanshangyongziti</code> 及无障碍防混淆、COLRv1 彩色艺术字与专属图标样例）的 WOFF2 极简子集，支持零外链、极低内存离线浏览与“{cat_num} 大风格目录 × {lang_num} 大语种 × {tag_num} 项风格细分”三维筛选；'
        '点击任意字体右上角 <code>📁 文件夹</code> 可复制本地 <code>fonts\\</code> 完整字库路径，合规细节见 <code>COMPLIANCE_GUIDE.md</code>。\n'
        '  </section>'
    )
    html, cnt = old_note_re.subn(lambda _: new_note, html, count=1)
    if cnt != 1:
        raise RuntimeError("替换 .note-box 失败")

    fonts_json = json.dumps(updated_fonts, ensure_ascii=False)
    html, cnt = re.subn(
        r"const FONTS = \[.*?\];",
        lambda _: f"const FONTS = {fonts_json};",
        html,
        count=1,
        flags=re.S,
    )
    if cnt != 1:
        raise RuntimeError("替换 FONTS 数组失败")

    total_cnt = len(updated_fonts)
    html = re.sub(
        r"<title>.*?</title>",
        f"<title>纯开源商用字体 · {total_cnt} 款字重高密度完整对比画册</title>",
        html,
        count=1,
    )
    html = re.sub(
        r'(<span class="count-pill" id="countPill">)显示 \d+ / \d+ 款(</span>)',
        rf"\g<1>显示 {total_cnt} / {total_cnt} 款\g<2>",
        html,
        count=1,
    )

    tabs_html, lang_html, tag_html = render_filter_bars(catalog, updated_fonts)
    html, cnt = re.subn(r'<div class="tabs">.*?</div>', lambda _: tabs_html, html, count=1, flags=re.S)
    if cnt != 1:
        raise RuntimeError("替换 .tabs 失败")

    html, cnt = re.subn(r'<div class="lang-tabs">.*?</div>', lambda _: lang_html, html, count=1, flags=re.S)
    if cnt != 1:
        raise RuntimeError("替换 .lang-tabs 失败")

    html, cnt = re.subn(r'<div class="lang-tabs tag-tabs">.*?</div>', lambda _: tag_html, html, count=1, flags=re.S)
    if cnt != 1:
        raise RuntimeError("替换 .tag-tabs 失败")

    return html


def compute_repo_summary(catalog: dict) -> dict:
    """计算全库核心统计与协议分布，用于文档导出与核验。"""
    fonts_dir = ROOT_DIR / "fonts"
    total_font_files = 0
    for f in fonts_dir.rglob("*"):
        if f.is_file() and f.suffix.lower() in (".ttf", ".otf", ".ttc"):
            total_font_files += 1

    lic_counts = Counter()
    for fam in catalog["families"]:
        lic = fam["license"].strip("`")
        if "SIL OFL" in lic:
            lic_counts["SIL OFL 1.1"] += 1
        elif "Apache" in lic:
            lic_counts["Apache 2.0"] += 1
        elif "IPA" in lic:
            lic_counts["IPA Font License v1.0"] += 1
        elif "ISC" in lic:
            lic_counts["ISC"] += 1
        elif "MIT" in lic:
            lic_counts["MIT"] += 1
        elif "Unlicense" in lic:
            lic_counts["The Unlicense"] += 1
        elif "M+" in lic:
            lic_counts["M+ 自由软件许可"] += 1
        else:
            lic_counts[lic] += 1

    return {
        "family_count": len(catalog["families"]),
        "font_entry_count": len(catalog["fonts"]),
        "total_font_files": total_font_files,
        "license_counts": dict(lic_counts),
    }


def export_tables(catalog: dict) -> None:
    """导出按 8 大目录分组的 README 与 COMPLIANCE 表格片段至 cache/exported_tables.md。"""
    summary = compute_repo_summary(catalog)
    lines = [
        "# 元数据导出汇总（供文档同步使用）\n",
        f"- 家族总数: {summary['family_count']}\n",
        f"- 展字重总数: {summary['font_entry_count']}\n",
        f"- 核心字体文件总数: {summary['total_font_files']}\n",
        f"- 协议分布: {json.dumps(summary['license_counts'], ensure_ascii=False)}\n\n",
    ]
    by_cat = {c["id"]: [] for c in catalog["categories"]}
    for fam in catalog["families"]:
        by_cat[fam["category"]].append(fam)

    lines.append("## README.md 分组表格\n\n")
    for c in catalog["categories"]:
        fams = by_cat[c["id"]]
        lines.append(f"### {c['label']}（`fonts/{c['id']}/`，共 {len(fams)} 家族）\n\n")
        lines.append("| 字体名称 | 目录 | 开源协议 | 适用场景 |\n| :--- | :--- | :--- | :--- |\n")
        for fam in fams:
            lines.append(f"| {fam['displayName']} | {fam['readmeDirCol']} | {fam['license']} | {fam['readmeUsage']} |\n")
        lines.append("\n")

    lines.append("## COMPLIANCE_GUIDE.md 分组表格\n\n")
    for c in catalog["categories"]:
        fams = by_cat[c["id"]]
        lines.append(f"### {c['label']}（`fonts/{c['id']}/`，共 {len(fams)} 个家族）\n\n")
        lines.append("| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 商业广告与包装搭配建议 |\n")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |\n")
        for fam in fams:
            lines.append(
                f"| {fam['complianceName']} | {fam['complianceFilesCol']} | {fam['versionRepo']} | "
                f"{fam['complianceLicense']} | {fam['rfn']} | {fam['complianceTip']} |\n"
            )
        lines.append("\n")

    EXPORT_TABLES_PATH.parent.mkdir(parents=True, exist_ok=True)
    EXPORT_TABLES_PATH.write_text("".join(lines), encoding="utf-8")
    print(f"已导出表格与统计至 {EXPORT_TABLES_PATH}")


def check_docs(catalog: dict) -> int:
    """校验 README.md 与 COMPLIANCE_GUIDE.md 与 fonts-catalog.json 的一致性。"""
    summary = compute_repo_summary(catalog)
    fam_cnt = str(summary["family_count"])
    entry_cnt = str(summary["font_entry_count"])
    errors = []

    for doc_path in (README_PATH, COMPLIANCE_PATH):
        text = doc_path.read_text(encoding="utf-8")
        name = doc_path.name
        if fam_cnt not in text:
            errors.append(f"{name} 未包含最新家族总数 {fam_cnt}")
        if doc_path == README_PATH and entry_cnt not in text:
            errors.append(f"{name} 未包含最新展字重数 {entry_cnt}")
        for old_dir in OLD_CATEGORY_DIRS:
            if old_dir in text:
                errors.append(f"{name} 仍残留旧目录名: {old_dir}")
        for cat in catalog["categories"]:
            if cat["id"] not in text:
                errors.append(f"{name} 缺少新目录名: {cat['id']}")
        for fam in catalog["families"]:
            token = f"`{fam['familyDir']}/`"
            if token not in text:
                errors.append(f"{name} 表格缺少家族目录: {token}")
        # 检查是否存在未转义的半角波浪号（排除代码块与 URL）
        stripped = re.sub(r"```.*?```", "", text, flags=re.S)
        stripped = re.sub(r"`[^`]*`", "", stripped)
        for idx, line in enumerate(stripped.splitlines(), 1):
            if re.search(r"(?<!\\)(?<!~)~(?!~)", line):
                errors.append(f"{name} 第 {idx} 行存在未转义半角波浪号 `~`: {line[:60]}")

    if errors:
        print("文档一致性校验失败:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"文档一致性校验全部通过！（家族数={fam_cnt}，展字重数={entry_cnt}，8 大目录与全部家族 100% 匹配）")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="纯开源商用字体画册构建与审计脚本")
    parser.add_argument("--export-tables", action="store_true", help="导出分组 Markdown 清单至 cache/exported_tables.md")
    parser.add_argument("--check-docs", action="store_true", help="校验 README.md 与 COMPLIANCE_GUIDE.md 一致性")
    args = parser.parse_args()

    catalog = load_catalog()
    validate_catalog(catalog)

    if args.export_tables:
        export_tables(catalog)
        return

    if args.check_docs:
        sys.exit(check_docs(catalog))

    html = HTML_PATH.read_text(encoding="utf-8")
    updated_fonts = update_fonts_metadata(catalog["fonts"])
    new_font_faces, stats = build_font_faces(updated_fonts)
    new_html = transform_html(html, new_font_faces, catalog, updated_fonts)
    HTML_PATH.write_text(new_html, encoding="utf-8")

    html_kb = round(HTML_PATH.stat().st_size / 1024, 2)
    print(json.dumps({**stats, "output_html_kb": html_kb}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
