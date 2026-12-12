#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
纯开源商用字体画册构建脚本（build_showcase.py）
功能：
1. 从 font-showcase.html 读取 FONTS 元数据清单。
2. 按固定文案策略（中文/日系：纯开源商用字体chunkaiyuanshangyongziti；纯西文：chunkaiyuanshangyongziti；
   图标/数学/数码管/韩文/生僻字：保留最小特征样例）利用 fontTools 抽取极简 WOFF2 子集至 cache/subsets/。
3. 将子集编码为 Base64 Data URI 内联写回 font-showcase.html，并精简前端自由试字控件与字号调节逻辑，
   输出真正零外链、低内存占用的单文件 HTML 画册。
"""

import base64
from collections import Counter
import io
import json
import re
from pathlib import Path
from typing import Optional, Tuple

from fontTools.subset import Options, Subsetter, load_font
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT_DIR = Path(__file__).resolve().parent
HTML_PATH = ROOT_DIR / "font-showcase.html"
CACHE_SUBSET_DIR = ROOT_DIR / "cache" / "subsets"

FIXED_TRIAL_TEXT = "纯开源商用字体chunkaiyuanshangyongziti"
FIXED_LATIN_TEXT = "chunkaiyuanshangyongziti"
PLANGOTHIC_SAMPLE = "𠮷 𪚥 𰻞 𫖮 𬭚 爨 · 纯开源商用字体chunkaiyuanshangyongziti"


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
) -> Tuple[bytes, int]:
    """将源字体文件按给定文本精确子集化并压缩为 WOFF2 字节流，返回 (woff2_bytes, 保留字形数)。"""
    font = load_font(str(src_path), Options())

    # 若为可变字体且指定了目标字重，优先实例化静态字重以剔除 gvar/fvar 体积开销
    if "fvar" in font and target_weight is not None:
        axes = {axis.axisTag: axis for axis in font["fvar"].axes}
        if "wght" in axes:
            axis = axes["wght"]
            clamped = max(axis.minValue, min(axis.maxValue, float(target_weight)))
            # 其他轴固定在默认值，避免多轴体积冗余
            axis_limits = {
                tag: ax.defaultValue for tag, ax in axes.items() if tag != "wght"
            }
            axis_limits["wght"] = clamped
            try:
                font = instancer.instantiateVariableFont(font, axis_limits, inplace=True)
            except Exception:
                # 少数复杂可变字体若静态实例化失败，回退为保留可变轴直接子集化
                font = load_font(str(src_path), Options())

    options = Options()
    options.flavor = "woff2"
    # 保留所有 OpenType 排版特性（确保 Material Symbols 连字等正常生效）与彩色字形表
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
        # 少数第三方字体的 GSUB/GPOS 布局表存在格式瑕疵时，剔除布局表后回退子集化
        font.close()
        font = load_font(str(src_path), Options())
        for tbl in ("GSUB", "GPOS"):
            if tbl in font:
                del font[tbl]
        subsetter = Subsetter(options=options)
        subsetter.populate(text=text)
        subsetter.subset(font)

    # 校验子集后有效字形数量（除 .notdef 外）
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

    return woff2_bytes, real_glyphs


def build_font_faces(fonts: list[dict]) -> Tuple[str, dict]:
    """生成全部 @font-face 内联规则并返回统计信息。"""
    face_blocks = []
    total_raw_bytes = 0
    total_woff2_bytes = 0
    empty_warnings = []

    for meta in fonts:
        text = get_target_text(meta)
        target_wght = parse_target_weight(meta)
        css_family = meta["cssFamily"]

        # 特殊处理：遍黑体由 P1 与 P2 两个字库文件共同组成
        if meta["id"] == "Plangothic":
            src_files = [
                ROOT_DIR / "fonts/02-modern-sans/Plangothic/PlangothicP1-Regular.ttf",
                ROOT_DIR / "fonts/02-modern-sans/Plangothic/PlangothicP2-Regular.ttf",
            ]
        else:
            src_files = [ROOT_DIR / meta["localPath"]]

        for idx, src_path in enumerate(src_files):
            if not src_path.exists():
                raise FileNotFoundError(f"找不到字体文件: {src_path}")

            total_raw_bytes += src_path.stat().st_size
            suffix = f"_{idx + 1}" if len(src_files) > 1 else ""
            cache_file = f"{meta['id']}{suffix}.woff2"
            cache_path = CACHE_SUBSET_DIR / cache_file
            # 若缓存子集比源字体及本构建脚本更新，直接复用以加快重复打包速度
            if (
                cache_path.exists()
                and cache_path.stat().st_mtime
                >= max(src_path.stat().st_mtime, Path(__file__).stat().st_mtime)
            ):
                woff2_bytes = cache_path.read_bytes()
                tt_tmp = TTFont(io.BytesIO(woff2_bytes), lazy=True)
                real_glyphs = max(0, len(tt_tmp.getGlyphOrder()) - 1)
                tt_tmp.close()
            else:
                woff2_bytes, real_glyphs = subset_to_woff2(
                    src_path, text, target_weight=target_wght, cache_name=cache_file
                )
            if real_glyphs == 0:
                empty_warnings.append(f"{meta['id']} ({src_path.name})")

            total_woff2_bytes += len(woff2_bytes)
            b64 = base64.b64encode(woff2_bytes).decode("ascii")

            # 检查子集产物是否仍保留 fvar 可变轴，决定 CSS font-weight 声明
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


def transform_html(html: str, new_font_faces: str, updated_fonts: list[dict]) -> str:
    """替换 font-showcase.html 中的 @font-face 区块，并精简试字输入框与字号渲染逻辑。"""
    # 1. 替换全部 @font-face 规则为 Base64 WOFF2 内联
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

    # 2. 更新 :root 与 body 样式：加入 --sample-size 变量，body 改用系统字体避免子集混排断层
    html = html.replace(
        "  --accent: #38bdf8;\n}",
        "  --accent: #38bdf8;\n  --sample-size: 32px;\n}",
    )
    html = re.sub(
        r"(body\s*\{[^}]*font-family:\s*)[^;]+;",
        r"\1'Microsoft YaHei', 'PingFang SC', 'Segoe UI', sans-serif;",
        html,
        count=1,
    )

    # 3. 调整控制栏布局为 2 列（字号滑块 + 关键词搜索）
    html = html.replace(
        "/* 控制输入行：试字输入框、字号滑块、关键词搜索 */\n.bar-controls {\n  display: grid;\n  grid-template-columns: minmax(260px, 1.8fr) minmax(190px, 1fr) minmax(200px, 1fr);",
        "/* 控制输入行：字号滑块、关键词搜索 */\n.bar-controls {\n  display: grid;\n  grid-template-columns: minmax(220px, 1fr) minmax(240px, 1.4fr);",
    )

    # 4. 为条目卡片启用 content-visibility 离屏按需绘制，并让 .sp-sample 读取 --sample-size
    html = html.replace(
        ".specimen-item {\n  background: var(--panel);",
        ".specimen-item {\n  content-visibility: auto;\n  contain-intrinsic-size: auto 96px;\n  background: var(--panel);",
    )
    html = html.replace(
        ".sp-sample {\n  color: #f8fafc;",
        ".sp-sample {\n  font-size: var(--sample-size, 32px);\n  color: #f8fafc;",
    )

    # 5. 移除试字输入框，收窄字号滑块为 20~48px 并绑定 updateSampleSize()
    old_controls_re = re.compile(
        r'<div class="bar-controls">.*?</div>\s*(?=<div class="tabs">)', re.S
    )
    new_controls = (
        '<div class="bar-controls">\n'
        '      <div class="size-wrap">\n'
        '        <span class="input-label">字号</span>\n'
        '        <input id="inSize" type="range" min="20" max="48" value="32" oninput="updateSampleSize()" />\n'
        '        <span class="size-val" id="sizeVal">32px</span>\n'
        '      </div>\n'
        '      <div class="input-wrap">\n'
        '        <span class="input-label">搜索</span>\n'
        '        <input id="inSearch" type="text" placeholder="字体名 / 风格 / OFL / 西文" oninput="renderFonts()" />\n'
        '      </div>\n'
        '    </div>\n\n    '
    )
    html, cnt = old_controls_re.subn(lambda _: new_controls, html, count=1)
    if cnt != 1:
        raise RuntimeError("替换 .bar-controls 失败")

    # 6. 更新底部提示说明
    old_note_re = re.compile(r'<section class="note-box">.*?</section>', re.S)
    new_note = (
        '<section class="note-box">\n'
        '    <strong>单文件轻量子集说明：</strong>\n'
        '    本画册已内联固定文案（<code>纯开源商用字体chunkaiyuanshangyongziti</code> 及专属图标/符号样例）的 WOFF2 极简子集，支持零外链、极低内存离线浏览与“风格大类 × 语种体系 × 风格细分”三维筛选；'
        '点击任意字体右上角 <code>📁 文件夹</code> 可复制本地 <code>fonts\\</code> 完整字库路径，合规细节见 <code>COMPLIANCE_GUIDE.md</code>。\n'
        '  </section>'
    )
    html, cnt = old_note_re.subn(lambda _: new_note, html, count=1)
    if cnt != 1:
        raise RuntimeError("替换 .note-box 失败")

    # 7. 更新 FONTS 数组 JSON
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

    # 8. 替换脚本中的文案抽取与 renderFonts 逻辑（新增 updateSampleSize，移除 inSample）
    old_js_re = re.compile(
        r"// 从混排文本中提取纯西文.*?function setViewMode\(mode\)", re.S
    )
    new_js_head = (
        f"const FIXED_TRIAL_TEXT = '{FIXED_TRIAL_TEXT}';\n"
        f"const FIXED_LATIN_TEXT = '{FIXED_LATIN_TEXT}';\n\n"
        "// 通过 CSS 变量即时更新字号，避免拖动滑块时重建全部 DOM 节点\n"
        "function updateSampleSize() {\n"
        "  const size = Number(document.getElementById('inSize').value || 32);\n"
        "  document.getElementById('sizeVal').textContent = size + 'px';\n"
        "  document.getElementById('fontGrid').style.setProperty('--sample-size', size + 'px');\n"
        "}\n\n"
        "// 获取每款字体的固定展示文案（中文/日系展示全串，纯西文展示拉丁串，特殊字体展示内置特征样例）\n"
        "function getSpecimenText(font) {\n"
        "  if (font.sampleText) return font.sampleText;\n"
        "  return font.isCjk ? FIXED_TRIAL_TEXT : FIXED_LATIN_TEXT;\n"
        "}\n\n"
        "function setViewMode(mode)"
    )
    html, cnt = old_js_re.subn(lambda _: new_js_head, html, count=1)
    if cnt != 1:
        # 幂等重跑时匹配已更新的函数头
        idempotent_re = re.compile(
            r"const FIXED_TRIAL_TEXT = .*?function setViewMode\(mode\)", re.S
        )
        html, cnt = idempotent_re.subn(lambda _: new_js_head, html, count=1)
        if cnt != 1:
            raise RuntimeError("替换固定文案工具函数失败")

    old_render_re = re.compile(
        r"function renderFonts\(\) \{.*?\n\}\n\nlet toastTimer", re.S
    )
    new_render = (
        "function renderFonts() {\n"
        "  const grid = document.getElementById('fontGrid');\n"
        "  const kw = (document.getElementById('inSearch').value || '').trim().toLowerCase();\n\n"
        "  let list = currentCategory === 'all' ? FONTS : FONTS.filter(f => f.category === currentCategory);\n"
        "  if (currentLang !== 'all') {\n"
        "    list = list.filter(f => f.scriptLang === currentLang);\n"
        "  }\n"
        "  if (typeof currentTag !== 'undefined' && currentTag !== 'all') {\n"
        "    list = list.filter(f => Array.isArray(f.tags) && f.tags.includes(currentTag));\n"
        "  }\n"
        "  if (onlySelected) {\n"
        "    list = list.filter(f => selectedIds.has(f.id));\n"
        "  }\n"
        "  if (kw) {\n"
        "    list = list.filter(f =>\n"
        "      (f.name + ' ' + f.enName + ' ' + f.catLabel + ' ' + f.role + ' ' + f.license + ' ' + (f.desc || '') + ' ' + (Array.isArray(f.tags) ? f.tags.join(' ') : '')).toLowerCase().includes(kw)\n"
        "    );\n"
        "  }\n\n"
        "  document.getElementById('countPill').textContent = `显示 ${list.length} / ${FONTS.length} 款`;\n\n"
        "  if (list.length === 0) {\n"
        "    grid.innerHTML = `\n"
        "      <div class=\"empty-state\">\n"
        "        <div>${onlySelected && selectedIds.size === 0 ? '尚未勾选任何对比字体，请先在字体右上角点击“+ 对比”。' : '当前筛选条件下没有匹配的字体。'}</div>\n"
        "        <button class=\"chip active\" onclick=\"resetFilters()\">显示全部 ${FONTS.length} 款字体</button>\n"
        "      </div>\n"
        "    `;\n"
        "    return;\n"
        "  }\n\n"
        "  grid.innerHTML = list.map(f => {\n"
        "    const isPinned = selectedIds.has(f.id);\n"
        "    const sampleText = getSpecimenText(f);\n"
        "    const folderPath = getFontFolderPath(f.localPath);\n"
        "    const wghtMatch = f.enName.match(/wght=(\\d+)/);\n"
        "    const fontWeight = wghtMatch ? wghtMatch[1] : 'normal';\n"
        "    return `\n"
        "      <article class=\"specimen-item ${isPinned ? 'pinned' : ''}\">\n"
        "        <div class=\"sp-head\">\n"
        "          <div class=\"sp-title\">\n"
        "            <span class=\"sp-name\">${escapeHtml(f.name)}</span>\n"
        "            <span class=\"sp-en\">${escapeHtml(f.enName)}${f.isCjk ? '' : ' · 仅西文'}</span>\n"
        "          </div>\n"
        "          <div class=\"sp-actions\">\n"
        "            <button class=\"sp-folder\" type=\"button\" title=\"复制文件夹路径：${escapeHtml(folderPath)}\" onclick=\"copyFontFolder('${f.id}', this)\">📁 文件夹</button>\n"
        "            <button class=\"sp-pin ${isPinned ? 'active' : ''}\" type=\"button\" onclick=\"toggleSelect('${f.id}')\">${isPinned ? '✓ 已选' : '+ 对比'}</button>\n"
        "          </div>\n"
        "        </div>\n"
        "        <div class=\"sp-sample\" style=\"font-family:'${f.cssFamily}', sans-serif; font-weight:${fontWeight}; font-feature-settings:'liga' 1;\">${escapeHtml(sampleText)}</div>\n"
        "      </article>\n"
        "    `;\n"
        "  }).join('');\n"
        "}\n\n"
        "let toastTimer"
    )
    html, cnt = old_render_re.subn(lambda _: new_render, html, count=1)
    if cnt != 1:
        raise RuntimeError("替换 renderFonts 失败")

    # 9. 初始化时同步字号变量
    html = html.replace(
        "updateSelectionBar();\nrenderFonts();",
        "updateSelectionBar();\nupdateSampleSize();\nrenderFonts();",
    )
    # 防止重复替换导致出现两次 updateSampleSize()
    html = html.replace(
        "updateSampleSize();\nupdateSampleSize();",
        "updateSampleSize();",
    )

    # 10. 自动同步头部数量角标、分类标签与语种标签统计数字
    total_cnt = len(updated_fonts)
    cat_counts = Counter(f.get("category", "") for f in updated_fonts)
    lang_counts = Counter(f.get("scriptLang", "") for f in updated_fonts)

    html = re.sub(
        r'(<span class="count-pill" id="countPill">)显示 \d+ / \d+ 款(</span>)',
        rf"\g<1>显示 {total_cnt} / {total_cnt} 款\g<2>",
        html,
        count=1,
    )

    tab_replacements = {
        "all": total_cnt,
        "01-display-title": cat_counts["01-display-title"],
        "02-modern-sans": cat_counts["02-modern-sans"],
        "03-handwriting-rounded": cat_counts["03-handwriting-rounded"],
        "04-serif-classic": cat_counts["04-serif-classic"],
        "05-icons-symbols": cat_counts["05-icons-symbols"],
    }
    for key, val in tab_replacements.items():
        html = re.sub(
            rf"(onclick=\"filterCategory\('{re.escape(key)}',\s*this\)\">[^<]*?)\(\d+\)(</button>)",
            rf"\g<1>({val})\g<2>",
            html,
            count=1,
        )

    lang_replacements = {
        "all": total_cnt,
        "zh": lang_counts["zh"],
        "en": lang_counts["en"],
        "ja": lang_counts["ja"],
        "ko": lang_counts["ko"],
        "sym": lang_counts["sym"],
    }
    for key, val in lang_replacements.items():
        html = re.sub(
            rf"(onclick=\"filterLang\('{re.escape(key)}',\s*this\)\">[^<]*?)\(\d+\)(</button>)",
            rf"\g<1>({val})\g<2>",
            html,
            count=1,
        )

    # 同步细粒度子风格标签统计数字（若页面存在 .tag-tabs）
    tag_counts = Counter()
    for f in updated_fonts:
        for t in f.get("tags") or []:
            tag_counts[t] += 1
    tag_keys = [
        "scifi-mecha",
        "calligraphy",
        "antique-fangsong",
        "fashion-serif",
        "retro-gothic",
        "pixel",
        "cartoon-round",
        "handwriting-script",
        "ui-sans",
        "mono-code",
        "icons-symbols",
    ]
    tag_replacements = {"all": total_cnt}
    for k in tag_keys:
        tag_replacements[k] = tag_counts[k]
    for key, val in tag_replacements.items():
        html = re.sub(
            rf"(onclick=\"filterTag\('{re.escape(key)}',\s*this\)\">[^<]*?)\(\d+\)(</button>)",
            rf"\g<1>({val})\g<2>",
            html,
            count=1,
        )

    return html


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    match = re.search(r"const FONTS = (\[.*?\]);", html, re.S)
    if not match:
        raise RuntimeError("未能从 font-showcase.html 解析 FONTS 数组")

    fonts = json.loads(match.group(1))
    updated_fonts = update_fonts_metadata(fonts)
    new_font_faces, stats = build_font_faces(updated_fonts)
    new_html = transform_html(html, new_font_faces, updated_fonts)
    HTML_PATH.write_text(new_html, encoding="utf-8")

    html_kb = round(HTML_PATH.stat().st_size / 1024, 2)
    print(json.dumps({**stats, "output_html_kb": html_kb}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
