#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
纯开源商用字体画册构建、审计与探测工具（build_showcase.py）
核心能力：
1. 以 fonts-catalog.json 作为唯一数据源（SSOT），执行完整目录、跨层外键、协议族与授权原件前置审计。
2. 基于 Python 内置 GB2312 一级常用字集（3,755 字）扫描完整原字库 cmap 覆盖率与样张缺字清单（增量缓存）。
3. 抽取极简 WOFF2 子集至 cache/subsets/（对 COLRv1 彩色字体自动跳过破坏性实例化），
   并程序化合成 404B 全 Unicode cmap Format 13 空心方框兜底字体（Demo_TofuFallback）。
4. 从纯净模板 templates/showcase.template.html 确定性渲染零外链单文件画册 font-showcase.html。
5. 支持 --sync-docs（锚点驱动自动同步 README.md 与 COMPLIANCE_GUIDE.md）、
   --check-docs（零容忍逐字一致性校验）、--export-tables、
   --serve（本地轻量预览服务解锁原字库按需试字）、
   --inspect <文件或目录>（新字体自动探测并生成 catalog JSON 候选模板）。
"""

import argparse
import base64
from collections import Counter
import difflib
from functools import partial
import hashlib
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import mimetypes
import re
import sys
from pathlib import Path
from typing import Optional, Tuple
import webbrowser

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.subset import Options, Subsetter, load_font
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.varLib import instancer

ROOT_DIR = Path(__file__).resolve().parent
CATALOG_PATH = ROOT_DIR / "fonts-catalog.json"
TEMPLATE_PATH = ROOT_DIR / "templates" / "showcase.template.html"
HTML_PATH = ROOT_DIR / "font-showcase.html"
README_PATH = ROOT_DIR / "README.md"
COMPLIANCE_PATH = ROOT_DIR / "COMPLIANCE_GUIDE.md"
CACHE_DIR = ROOT_DIR / "cache"
CACHE_SUBSET_DIR = CACHE_DIR / "subsets"
COVERAGE_CACHE_PATH = CACHE_SUBSET_DIR / "coverage_meta.json"
EXPORT_TABLES_PATH = CACHE_DIR / "exported_tables.md"

# 子集化算法版本号：仅在修改子集策略时递增，避免调整 CLI/模板导致全库无意义重压
SUBSET_ALGO_VERSION = 2
# 缓存清单结构版本号：schemaVersion=2 统一管理 sources / metrics / subsets 三层数据
CACHE_SCHEMA_VERSION = 2
HASH_CHUNK_SIZE = 1024 * 1024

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

README_TABLES_START = "<!-- AUTO-GENERATED:README-TABLES:START -->"
README_TABLES_END = "<!-- AUTO-GENERATED:README-TABLES:END -->"
COMPLIANCE_TABLES_START = "<!-- AUTO-GENERATED:COMPLIANCE-TABLES:START -->"
COMPLIANCE_TABLES_END = "<!-- AUTO-GENERATED:COMPLIANCE-TABLES:END -->"

DESKTOP_FONT_EXTS = (".ttf", ".otf", ".ttc")


def build_gb2312_level1_chars() -> list[str]:
    """返回 GB2312 国标一级常用简体汉字列表（16 至 55 区，精确 3,755 字）。"""
    chars = []
    for row in range(16, 56):
        for col in range(1, 95):
            if row == 55 and col > 89:
                continue
            chars.append(bytes([row + 0xA0, col + 0xA0]).decode("gb2312"))
    return chars


GB2312_LEVEL1_CHARS = build_gb2312_level1_chars()
GB2312_LEVEL1_CODEPOINTS = frozenset(ord(ch) for ch in GB2312_LEVEL1_CHARS)
GB2312_LEVEL1_COUNT = len(GB2312_LEVEL1_CODEPOINTS)


def load_catalog() -> dict:
    """加载单一数据源 fonts-catalog.json。"""
    if not CATALOG_PATH.exists():
        raise FileNotFoundError(f"找不到元数据中心: {CATALOG_PATH}")
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def normalize_license_family(lic_raw: str) -> str:
    """将协议文本归一化为标准开源协议族名，便于跨层校验与文档统计。"""
    lic = str(lic_raw or "").strip().strip("`")
    low = lic.lower()
    if "sil ofl" in low or low.startswith("ofl"):
        return "SIL OFL 1.1"
    if "apache" in low:
        return "Apache 2.0"
    if "ipa" in low:
        return "IPA Font License v1.0"
    if "isc" in low:
        return "ISC"
    if "mit" in low:
        return "MIT"
    if "unlicense" in low or "public domain" in low:
        return "The Unlicense"
    if "m+" in low or "自由软件" in low:
        return "M+ 自由软件许可"
    return lic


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
    """校验元数据、磁盘 8 大目录结构、跨层外键、协议族一致性与授权原件完整性。"""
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
    fam_by_key = {}
    for fam in families:
        key = (fam["category"], fam["familyDir"])
        if key in fam_by_key:
            raise RuntimeError(f"families 存在重复家族记录: {key}")
        fam_by_key[key] = fam
        fam_path = fonts_dir / fam["category"] / fam["familyDir"]
        if not fam_path.is_dir():
            raise FileNotFoundError(f"家族目录不存在: {fam_path}")
        if not has_license_file(fam_path):
            raise RuntimeError(f"家族目录缺少 LICENSE/OFL 授权原件: {fam_path}")

    catalog_fam_keys = set(fam_by_key.keys())
    if disk_families != catalog_fam_keys:
        orphan = sorted(disk_families - catalog_fam_keys)
        missing = sorted(catalog_fam_keys - disk_families)
        raise RuntimeError(f"磁盘家族目录与 catalog 不一致！孤儿={orphan}, 缺失={missing}")

    # 4. 校验每条展字重条目及与所属家族的外键/协议族一致性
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
        fk = (parts[1], parts[2])
        font_fam_keys.add(fk)

        if meta.get("familyDir") != fk[1]:
            raise RuntimeError(f"{fid} 的 familyDir ({meta.get('familyDir')}) 与路径 ({fk[1]}) 不一致")
        if fk not in fam_by_key:
            raise RuntimeError(f"{fid} 引用的家族 {fk} 不存在于 families")

        fam_lic = normalize_license_family(fam_by_key[fk]["license"])
        font_lic = normalize_license_family(meta.get("license", ""))
        if fam_lic != font_lic:
            raise RuntimeError(
                f"{fid} 的协议族 ({font_lic}) 与所属家族 {fk[1]} ({fam_lic}) 不一致"
            )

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


def build_tofu_woff2_b64() -> str:
    """
    程序化合成全 Unicode 范围的极简空心方框兜底字体（Demo_TofuFallback）。
    利用 OpenType cmap Format 13（多对一范围恒定映射），将 U+0021 至 U+323AF 映射至空心方框，
    总 WOFF2 体积仅约 404 字节，确保缺失字符 100% 被拦截显形而绝不泄露给系统黑体。
    """
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder([".notdef", "space", "tofu"])

    pen = TTGlyphPen(None)
    pen.moveTo((100, 20))
    pen.lineTo((100, 780))
    pen.lineTo((900, 780))
    pen.lineTo((900, 20))
    pen.closePath()
    pen.moveTo((175, 95))
    pen.lineTo((825, 95))
    pen.lineTo((825, 705))
    pen.lineTo((175, 705))
    pen.closePath()
    tofu_glyph = pen.glyph()
    empty_glyph = TTGlyphPen(None).glyph()

    fb.setupGlyf({".notdef": tofu_glyph, "space": empty_glyph, "tofu": tofu_glyph})
    fb.setupHorizontalMetrics({".notdef": (1000, 100), "space": (320, 0), "tofu": (1000, 100)})
    fb.setupCharacterMap({0x20: "space", 0xFFFD: "tofu"})

    st13 = CmapSubtable.newSubtable(13)
    st13.platformID = 0
    st13.platEncID = 6
    st13.language = 0
    cmap13 = {0x20: "space", 0xA0: "space", 0x3000: "space"}
    for cp in range(0x0021, 0xD800):
        if cp not in cmap13:
            cmap13[cp] = "tofu"
    for cp in range(0xE000, 0xFFFE):
        cmap13[cp] = "tofu"
    for cp in range(0x10000, 0x323B0):
        cmap13[cp] = "tofu"
    st13.cmap = cmap13
    fb.font["cmap"].tables.append(st13)

    fb.setupHorizontalHeader(ascent=850, descent=-150)
    fb.setupNameTable({"familyName": "Demo_TofuFallback", "styleName": "Regular"})
    fb.setupOS2(sTypoAscender=850, sTypoDescender=-150, usWinAscent=850, usWinDescent=150)
    fb.setupPost()

    buf = io.BytesIO()
    fb.font.flavor = "woff2"
    fb.font.save(buf)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def load_build_cache() -> Tuple[dict, dict, bool]:
    """
    读取统一构建缓存清单 cache/subsets/coverage_meta.json。
    返回 (v2_cache, legacy_entries, is_legacy)：
    - 若磁盘为 schemaVersion=2，直接返回结构化容器且 legacy_entries 为空；
    - 若磁盘为旧版 v1 扁平字典，返回空 v2 容器并保留 legacy_entries 供一次性平滑热接管；
    - 若不存在或 JSON 损坏，自动降级为空缓存自愈。
    """
    empty_v2 = {
        "schemaVersion": CACHE_SCHEMA_VERSION,
        "sources": {},
        "metrics": {},
        "subsets": {},
    }
    if not COVERAGE_CACHE_PATH.exists():
        return empty_v2, {}, False
    try:
        data = json.loads(COVERAGE_CACHE_PATH.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return empty_v2, {}, False
    except Exception:
        return empty_v2, {}, False

    if data.get("schemaVersion") == CACHE_SCHEMA_VERSION:
        sources = data.get("sources") if isinstance(data.get("sources"), dict) else {}
        metrics = data.get("metrics") if isinstance(data.get("metrics"), dict) else {}
        subsets = data.get("subsets") if isinstance(data.get("subsets"), dict) else {}
        return (
            {
                "schemaVersion": CACHE_SCHEMA_VERSION,
                "sources": sources,
                "metrics": metrics,
                "subsets": subsets,
            },
            {},
            False,
        )

    # 旧版 v1 扁平字典格式：{font_id: {"sig": ..., "metrics": ...}}
    has_legacy = any(isinstance(v, dict) and "sig" in v and "metrics" in v for v in data.values())
    return empty_v2, (data if has_legacy else {}), has_legacy


def save_build_cache(cache: dict) -> None:
    """通过临时文件原子替换写回统一缓存清单，避免中断导致半截 JSON 损坏。"""
    CACHE_SUBSET_DIR.mkdir(parents=True, exist_ok=True)
    tmp_path = COVERAGE_CACHE_PATH.with_name(COVERAGE_CACHE_PATH.name + ".tmp")
    payload = {
        "schemaVersion": CACHE_SCHEMA_VERSION,
        "sources": cache["sources"],
        "metrics": cache["metrics"],
        "subsets": cache["subsets"],
    }
    tmp_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp_path.replace(COVERAGE_CACHE_PATH)


def compute_file_blake2b(path: Path) -> str:
    """按 1MB 分块计算源文件 128-bit blake2b 内容摘要。"""
    h = hashlib.blake2b(digest_size=16)
    with path.open("rb") as fp:
        while True:
            chunk = fp.read(HASH_CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def resolve_source_digest(
    src_path: Path,
    rel_path: str,
    sources_cache: dict,
    memo: dict,
    rebuild_cache: bool = False,
) -> Tuple[str, float]:
    """
    双级源文件指纹解析器（stat 快筛 + blake2b 内容哈希兜底）。
    返回 (blake2b_hex, st_mtime)。
    """
    if rel_path in memo:
        return memo[rel_path]

    st = src_path.stat()
    size = st.st_size
    mtime_ns = st.st_mtime_ns
    rec = sources_cache.get(rel_path)

    if (
        (not rebuild_cache)
        and isinstance(rec, dict)
        and rec.get("size") == size
        and rec.get("mtimeNs") == mtime_ns
        and isinstance(rec.get("blake2b"), str)
    ):
        digest = rec["blake2b"]
    else:
        digest = compute_file_blake2b(src_path)
        sources_cache[rel_path] = {
            "size": size,
            "mtimeNs": mtime_ns,
            "blake2b": digest,
        }

    result = (digest, st.st_mtime)
    memo[rel_path] = result
    return result


def scan_font_metrics(
    src_entries: list[Tuple[Path, str, str, float]],
    target_text: str,
    metrics_cache: dict,
    legacy_entries: dict,
    cache_key: str,
    rebuild_cache: bool = False,
) -> Tuple[dict, bool]:
    """
    扫描完整原字库集合的 cmap 覆盖率（GB2312 一级 3,755 常用简体字）与样张缺字列表。
    使用源文件 blake2b 摘要序列构建防伪签名，并支持首次从旧版 v1 清单无损迁移。
    返回 (metrics, cache_hit)。
    """
    sig_parts = [f"v{SUBSET_ALGO_VERSION}", target_text]
    for _p, rel_path, digest, _mtime in src_entries:
        sig_parts.append(f"{rel_path}:{digest}")
    signature = "|".join(sig_parts)

    if not rebuild_cache:
        cached = metrics_cache.get(cache_key)
        if isinstance(cached, dict) and cached.get("sig") == signature and isinstance(cached.get("metrics"), dict):
            return cached["metrics"], True

        # 旧版 v1 一次性平滑迁移：旧签名由 name:size:int(mtime) 组成，若完全匹配则直接复用 metrics
        legacy = legacy_entries.get(cache_key)
        if isinstance(legacy, dict) and isinstance(legacy.get("metrics"), dict):
            legacy_parts = [f"v{SUBSET_ALGO_VERSION}", target_text]
            for p, _rel, _digest, mtime in src_entries:
                legacy_parts.append(f"{p.name}:{p.stat().st_size}:{int(mtime)}")
            legacy_sig = "|".join(legacy_parts)
            if legacy.get("sig") == legacy_sig:
                metrics = legacy["metrics"]
                metrics_cache[cache_key] = {"sig": signature, "metrics": metrics}
                return metrics, True

    union_cps = set()
    has_fvar = False
    is_color = False
    glyph_total = 0

    for p, _rel, _digest, _mtime in src_entries:
        tt = TTFont(str(p), lazy=True)
        cmap = tt.getBestCmap() or {}
        union_cps.update(cmap.keys())
        if "fvar" in tt:
            has_fvar = True
        if "COLR" in tt and "CPAL" in tt:
            is_color = True
        glyph_total += len(tt.getGlyphOrder())
        tt.close()

    sc_hit = len(union_cps & GB2312_LEVEL1_CODEPOINTS)
    sc_cov = round(sc_hit / GB2312_LEVEL1_COUNT * 100.0, 1)

    seen = set()
    missing_sample = []
    for ch in target_text:
        if ch.isspace() or ch in seen:
            continue
        seen.add(ch)
        if ord(ch) not in union_cps:
            missing_sample.append(ch)

    metrics = {
        "scHit": sc_hit,
        "scCov": sc_cov,
        "missingSample": missing_sample,
        "hasFvar": has_fvar,
        "isColor": is_color,
        "glyphTotal": glyph_total,
    }
    metrics_cache[cache_key] = {"sig": signature, "metrics": metrics}
    return metrics, False


def subset_to_woff2(
    src_path: Path,
    text: str,
    target_weight: Optional[int] = None,
    cache_name: Optional[str] = None,
    require_color: bool = False,
) -> Tuple[bytes, int, bool, bool]:
    """将源字体文件按给定文本精确子集化并压缩为 WOFF2 字节流，同时返回产物特征避免二次 TTFont 反解析。"""
    font = load_font(str(src_path), Options())
    is_color = "COLR" in font and "CPAL" in font

    # 对非彩色可变字体实例化目标字重以大幅瘦身；对 COLRv1 彩色字体保留完整表结构
    if (not is_color) and ("fvar" in font) and (target_weight is not None):
        axes = {axis.axisTag: axis for axis in font["fvar"].axes}
        if "wght" in axes:
            axis = axes["wght"]
            clamped = max(axis.minValue, min(axis.maxValue, float(target_weight)))
            axis_limits = {tag: ax.defaultValue for tag, ax in axes.items() if tag != "wght"}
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
        # 少数第三方字体的 GSUB/GPOS 存在结构瑕疵时，仅剔除布局表后回退子集化（保留 COLR/CPAL）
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
    has_fvar_sub = "fvar" in font
    real_glyphs = max(0, len(font.getGlyphOrder()) - 1)

    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    woff2_bytes = buf.getvalue()
    font.close()

    if cache_name:
        CACHE_SUBSET_DIR.mkdir(parents=True, exist_ok=True)
        (CACHE_SUBSET_DIR / cache_name).write_bytes(woff2_bytes)

    return woff2_bytes, real_glyphs, is_color, has_fvar_sub


def build_font_faces_and_payload(fonts: list[dict], rebuild_cache: bool = False) -> Tuple[str, list[dict], dict]:
    """生成全部 @font-face（含 Tofu 兜底字体）、增强后的运行时 FONTS 数组及缓存命中统计。"""
    tofu_b64 = build_tofu_woff2_b64()
    face_blocks = [
        "@font-face {\n"
        "  font-family: 'Demo_TofuFallback';\n"
        f"  src: url('data:font/woff2;base64,{tofu_b64}') format('woff2');\n"
        "  font-weight: 100 900;\n"
        "  font-style: normal;\n"
        "  font-display: block;\n"
        "}"
    ]

    build_cache, legacy_entries, is_legacy = load_build_cache()
    sources_cache = build_cache["sources"]
    metrics_cache = build_cache["metrics"]
    subsets_cache = build_cache["subsets"]
    digest_memo = {}

    # 仅在旧版 v1 首次平滑热接管时参考 catalog_mtime，v2 常态运行彻底解除耦合
    catalog_mtime = CATALOG_PATH.stat().st_mtime if is_legacy else 0.0

    active_sources = set()
    active_metrics = set()
    active_woff2_files = set()

    total_raw_bytes = 0
    total_woff2_bytes = 0
    empty_warnings = []
    color_verified = []
    runtime_fonts = []
    partial_sample_count = 0

    subset_cache_hits = 0
    subset_cache_adopted = 0
    subset_rebuilt = 0
    metrics_cache_hits = 0
    metrics_rescanned = 0

    for meta in fonts:
        item = dict(meta)
        if item["id"] == "Plangothic":
            item["sampleText"] = PLANGOTHIC_SAMPLE

        text = get_target_text(item)
        target_wght = parse_target_weight(item)
        css_family = item["cssFamily"]
        rel_paths = [item["localPath"], *item.get("extraPaths", [])]
        src_entries = []
        for rel in rel_paths:
            src_path = ROOT_DIR / rel
            digest, mtime = resolve_source_digest(
                src_path, rel, sources_cache, digest_memo, rebuild_cache=rebuild_cache
            )
            active_sources.add(rel)
            src_entries.append((src_path, rel, digest, mtime))

        # 扫描完整原字库的常用简体覆盖率与真实缺字清单
        active_metrics.add(item["id"])
        metrics, metrics_hit = scan_font_metrics(
            src_entries,
            text,
            metrics_cache,
            legacy_entries,
            item["id"],
            rebuild_cache=rebuild_cache,
        )
        if metrics_hit:
            metrics_cache_hits += 1
        else:
            metrics_rescanned += 1

        item["scHit"] = metrics["scHit"]
        item["scCov"] = metrics["scCov"]
        item["missingSample"] = metrics["missingSample"]
        item["hasFvar"] = metrics["hasFvar"]
        item["isColor"] = metrics["isColor"]
        if metrics["missingSample"] and item.get("scriptLang") in ("zh", "ja"):
            partial_sample_count += 1

        require_color = "color-font" in (item.get("tags") or [])
        entry_subset_bytes = 0
        for idx, (src_path, rel_src, src_digest, src_mtime) in enumerate(src_entries):
            total_raw_bytes += src_path.stat().st_size
            suffix = f"_{idx + 1}" if len(src_entries) > 1 else ""
            cache_file = f"{item['id']}{suffix}.woff2"
            cache_path = CACHE_SUBSET_DIR / cache_file
            active_woff2_files.add(cache_file)

            # 单子集完备输入签名：算法版本 + 源路径/blake2b + 目标字重 + 彩字约束 + 样张文本
            subset_sig = (
                f"v{SUBSET_ALGO_VERSION}|{rel_src}:{src_digest}"
                f"|w={target_wght}|c={int(require_color)}|{text}"
            )
            sub_rec = subsets_cache.get(cache_file)
            woff2_bytes = None
            real_glyphs = 0
            is_color = False
            has_fvar_sub = False

            # 1) 快速命中：签名一致 + 文件存在 + 字节长度一致 + 彩字约束满足（0 次 TTFont 反解析）
            if (
                (not rebuild_cache)
                and isinstance(sub_rec, dict)
                and sub_rec.get("sig") == subset_sig
                and cache_path.is_file()
            ):
                disk_size = cache_path.stat().st_size
                if (
                    disk_size == sub_rec.get("woff2Size")
                    and (not require_color or bool(sub_rec.get("isColor")))
                ):
                    woff2_bytes = cache_path.read_bytes()
                    real_glyphs = int(sub_rec.get("realGlyphs", 0))
                    is_color = bool(sub_rec.get("isColor", False))
                    has_fvar_sub = bool(sub_rec.get("hasFvarSub", False))
                    subset_cache_hits += 1

            # 2) 首次 v1 升级平滑热接管：旧版时间戳仍新鲜时一次性提取特征回填 v2 清单，免去 3 分钟重压
            if (
                woff2_bytes is None
                and (not rebuild_cache)
                and is_legacy
                and sub_rec is None
                and cache_path.is_file()
                and cache_path.stat().st_size > 0
                and cache_path.stat().st_mtime >= max(src_mtime, catalog_mtime)
            ):
                legacy_item = legacy_entries.get(item["id"])
                legacy_sig_ok = (
                    isinstance(legacy_item, dict)
                    and isinstance(legacy_item.get("sig"), str)
                    and legacy_item["sig"].startswith(f"v{SUBSET_ALGO_VERSION}|{text}|")
                )
                if legacy_sig_ok:
                    try:
                        cand_bytes = cache_path.read_bytes()
                        tt_tmp = TTFont(io.BytesIO(cand_bytes), lazy=True)
                        cand_glyphs = max(0, len(tt_tmp.getGlyphOrder()) - 1)
                        cand_color = "COLR" in tt_tmp and "CPAL" in tt_tmp
                        cand_fvar = "fvar" in tt_tmp
                        tt_tmp.close()
                        if not (require_color and not cand_color):
                            woff2_bytes = cand_bytes
                            real_glyphs = cand_glyphs
                            is_color = cand_color
                            has_fvar_sub = cand_fvar
                            subsets_cache[cache_file] = {
                                "sig": subset_sig,
                                "woff2Size": len(woff2_bytes),
                                "realGlyphs": real_glyphs,
                                "isColor": is_color,
                                "hasFvarSub": has_fvar_sub,
                            }
                            subset_cache_adopted += 1
                    except Exception:
                        woff2_bytes = None

            # 3) 精准单文件重压（新字体、输入变更、算法升级、损坏自愈或 --rebuild-cache）
            if woff2_bytes is None:
                woff2_bytes, real_glyphs, is_color, has_fvar_sub = subset_to_woff2(
                    src_path,
                    text,
                    target_weight=target_wght,
                    cache_name=cache_file,
                    require_color=require_color,
                )
                subsets_cache[cache_file] = {
                    "sig": subset_sig,
                    "woff2Size": len(woff2_bytes),
                    "realGlyphs": real_glyphs,
                    "isColor": is_color,
                    "hasFvarSub": has_fvar_sub,
                }
                subset_rebuilt += 1

            if real_glyphs == 0:
                empty_warnings.append(f"{item['id']} ({src_path.name})")
            if is_color:
                color_verified.append(item["id"])

            entry_subset_bytes += len(woff2_bytes)
            total_woff2_bytes += len(woff2_bytes)
            b64 = base64.b64encode(woff2_bytes).decode("ascii")

            if has_fvar_sub:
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

        item["runtimeSubsetKb"] = round(entry_subset_bytes / 1024, 1)
        runtime_fonts.append(item)

    # 孤儿回收（GC）：清理已从 catalog 移除或改名的过期清单条目与磁盘 .woff2 文件
    for k in list(sources_cache.keys()):
        if k not in active_sources:
            del sources_cache[k]
    for k in list(metrics_cache.keys()):
        if k not in active_metrics:
            del metrics_cache[k]
    for k in list(subsets_cache.keys()):
        if k not in active_woff2_files:
            del subsets_cache[k]

    orphan_woff2_removed = 0
    if CACHE_SUBSET_DIR.is_dir():
        for wfile in CACHE_SUBSET_DIR.glob("*.woff2"):
            if wfile.name not in active_woff2_files:
                wfile.unlink(missing_ok=True)
                orphan_woff2_removed += 1

    save_build_cache(build_cache)

    stats = {
        "font_count": len(fonts),
        "face_count": len(face_blocks) - 1,
        "raw_mb": round(total_raw_bytes / (1024 * 1024), 2),
        "woff2_kb": round(total_woff2_bytes / 1024, 2),
        "tofu_bytes": len(base64.b64decode(tofu_b64)),
        "partial_cjk_sample_count": partial_sample_count,
        "subset_cache_hits": subset_cache_hits,
        "subset_cache_adopted": subset_cache_adopted,
        "subset_rebuilt": subset_rebuilt,
        "metrics_cache_hits": metrics_cache_hits,
        "metrics_rescanned": metrics_rescanned,
        "orphan_woff2_removed": orphan_woff2_removed,
        "empty_warnings": empty_warnings,
        "color_fonts_verified": color_verified,
    }
    return "\n".join(face_blocks), runtime_fonts, stats


def render_html_from_template(catalog: dict, font_faces_css: str, runtime_fonts: list[dict], summary: dict) -> str:
    """从纯净源码模板 templates/showcase.template.html 确定性生成单文件画册 HTML。"""
    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(f"找不到前端模板文件: {TEMPLATE_PATH}")
    tpl = TEMPLATE_PATH.read_text(encoding="utf-8")

    required_markers = (
        "<!-- __TOTAL_COUNT__ -->",
        "/* __FONT_FACES_CSS__ */",
        "/* __CATALOG_PAYLOAD_JS__ */",
        "<!-- __NOTE_BOX__ -->",
    )
    for mk in required_markers:
        if mk not in tpl:
            raise RuntimeError(f"模板缺少必需占位标记: {mk}")

    total_cnt = len(runtime_fonts)
    cat_num = len(catalog["categories"])
    lang_num = len(catalog["langs"])
    tag_num = len(catalog["tags"])

    payload_js = "\n".join(
        [
            f"const CATEGORIES = {json.dumps(catalog['categories'], ensure_ascii=False)};",
            f"const LANGS = {json.dumps(catalog['langs'], ensure_ascii=False)};",
            f"const TAGS = {json.dumps(catalog['tags'], ensure_ascii=False)};",
            f"const REPO_META = {json.dumps({'familyCount': summary['family_count'], 'fontFileCount': summary['total_font_files']}, ensure_ascii=False)};",
            f"const FONTS = {json.dumps(runtime_fonts, ensure_ascii=False)};",
        ]
    )

    note_box = (
        '<section class="note-box">\n'
        '    <strong>双模轻量子集与缺字防伪说明：</strong>\n'
        f'    本画册覆盖全库 <strong>{summary["family_count"]} 个纯开源家族（{summary["total_font_files"]} 个桌面字体文件，{total_cnt} 款展字重）</strong>，'
        '默认内联极简 WOFF2 子集实现零外链离线秒开；在顶部输入自定义文案时，自动通过 <code>IntersectionObserver</code> 按需懒加载本地 <code>fonts/</code> 原字库（支持 <code>python build_showcase.py --serve</code> 静默直连，或双击 <code>file://</code> 下授权本地目录离线直读）。'
        f'内置 404B 全 Unicode <code>Demo_TofuFallback</code> 缺字显形兜底字体与国标一级常用简体（3,755 字）覆盖率徽章，支持“{cat_num} 大风格目录 × {lang_num} 大语种 × {tag_num} 项风格细分 × 开源协议”四维筛选；合规细节见 <code>COMPLIANCE_GUIDE.md</code>。\n'
        '  </section>'
    )

    html = tpl.replace("<!-- __TOTAL_COUNT__ -->", str(total_cnt))
    html = html.replace("/* __FONT_FACES_CSS__ */", font_faces_css, 1)
    html = html.replace("/* __CATALOG_PAYLOAD_JS__ */", payload_js, 1)
    html = html.replace("<!-- __NOTE_BOX__ -->", note_box, 1)
    return html


def compute_repo_summary(catalog: dict) -> dict:
    """计算全库核心统计与协议分布，用于文档同步与一致性核验。"""
    fonts_dir = ROOT_DIR / "fonts"
    total_font_files = sum(
        1 for f in fonts_dir.rglob("*") if f.is_file() and f.suffix.lower() in DESKTOP_FONT_EXTS
    )
    by_cat_counts = Counter(fam["category"] for fam in catalog["families"])
    lic_counts = Counter(normalize_license_family(fam["license"]) for fam in catalog["families"])
    return {
        "family_count": len(catalog["families"]),
        "font_entry_count": len(catalog["fonts"]),
        "total_font_files": total_font_files,
        "by_cat_counts": dict(by_cat_counts),
        "license_counts": dict(lic_counts),
    }


def render_readme_tables_block(catalog: dict) -> str:
    """生成 README.md 8 大分类收录表 Markdown 片段。"""
    by_cat = {c["id"]: [] for c in catalog["categories"]}
    for fam in catalog["families"]:
        by_cat[fam["category"]].append(fam)

    lines = []
    for c in catalog["categories"]:
        fams = by_cat[c["id"]]
        lines.append(f"### {c['label']}（`fonts/{c['id']}/`，共 {len(fams)} 家族）\n\n")
        lines.append("| 字体名称 | 目录 | 开源协议 | 适用场景 |\n")
        lines.append("| :--- | :--- | :--- | :--- |\n")
        for fam in fams:
            lines.append(f"| {fam['displayName']} | {fam['readmeDirCol']} | {fam['license']} | {fam['readmeUsage']} |\n")
        lines.append("\n")
    return "".join(lines).rstrip("\n")


def render_compliance_tables_block(catalog: dict) -> str:
    """生成 COMPLIANCE_GUIDE.md 8 大分类合规详表 Markdown 片段。"""
    by_cat = {c["id"]: [] for c in catalog["categories"]}
    for fam in catalog["families"]:
        by_cat[fam["category"]].append(fam)

    lines = []
    for c in catalog["categories"]:
        fams = by_cat[c["id"]]
        lines.append(f"### {c['label']}（`fonts/{c['id']}/`，共 {len(fams)} 个家族）\n\n")
        lines.append("| 字体名称 | 归档目录与核心文件 | 版本与官方仓库 | 开源协议 | 保留字体名（RFN） | 饮料罐与广告搭配建议 |\n")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |\n")
        for fam in fams:
            lines.append(
                f"| {fam['complianceName']} | {fam['complianceFilesCol']} | {fam['versionRepo']} | "
                f"{fam['complianceLicense']} | {fam['rfn']} | {fam['complianceTip']} |\n"
            )
        lines.append("\n")
    return "".join(lines).rstrip("\n")


def replace_anchor_block(text: str, start_marker: str, end_marker: str, new_body: str, doc_name: str) -> str:
    """替换文档中注释锚点包裹的自动生成区块。"""
    if start_marker not in text or end_marker not in text:
        raise RuntimeError(f"{doc_name} 缺少同步锚点: {start_marker} / {end_marker}")
    pattern = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker), re.S)
    replacement = f"{start_marker}\n{new_body}\n{end_marker}"
    updated, count = pattern.subn(lambda _: replacement, text, count=1)
    if count != 1:
        raise RuntimeError(f"{doc_name} 替换锚点区块失败")
    return updated


def render_synced_readme(text: str, catalog: dict, summary: dict) -> str:
    """生成与 SSOT 完全对齐的 README.md 内容。"""
    fam_cnt = summary["family_count"]
    file_cnt = summary["total_font_files"]
    entry_cnt = summary["font_entry_count"]

    out = text
    out = re.sub(
        r"共收录 \*\*\d+ 个纯开源字体家族（\d+ 个核心字重与风格文件）\*\*",
        f"共收录 **{fam_cnt} 个纯开源字体家族（{file_cnt} 个核心字重与风格文件）**",
        out,
        count=1,
    )
    out = re.sub(
        r"覆盖全库 \*\*\d+ 个家族共 \d+ 款精选展字重\*\*",
        f"覆盖全库 **{fam_cnt} 个家族共 {entry_cnt} 款精选展字重**",
        out,
        count=1,
    )
    out = re.sub(
        r"# 项目说明文档（共 \d+ 家族索引）",
        f"# 项目说明文档（共 {fam_cnt} 家族索引）",
        out,
        count=1,
    )
    out = re.sub(
        r"## 收录字体一览（共 \d+ 个字体家族）",
        f"## 收录字体一览（共 {fam_cnt} 个字体家族）",
        out,
        count=1,
    )
    out = re.sub(
        r"已内联全部 \*\*\d+\*\* 款精选展字重的轻量子集",
        f"已内联全部 **{entry_cnt}** 款精选展字重的轻量子集",
        out,
        count=1,
    )
    for cat in catalog["categories"]:
        cid = cat["id"]
        cnt = summary["by_cat_counts"].get(cid, 0)
        out = re.sub(
            rf"( {re.escape(cid)}/\s+# .*?（)\d+( 家族）)",
            rf"\g<1>{cnt}\g<2>",
            out,
            count=1,
        )

    out = replace_anchor_block(
        out,
        README_TABLES_START,
        README_TABLES_END,
        render_readme_tables_block(catalog),
        README_PATH.name,
    )
    return out


def render_synced_compliance(text: str, catalog: dict, summary: dict) -> str:
    """生成与 SSOT 完全对齐的 COMPLIANCE_GUIDE.md 内容。"""
    fam_cnt = summary["family_count"]
    file_cnt = summary["total_font_files"]
    lic = summary["license_counts"]

    out = text
    out = re.sub(
        r"# 商业广告与饮料罐包装开源商用字体合规手册（\d+ 家族全量版）",
        f"# 商业广告与饮料罐包装开源商用字体合规手册（{fam_cnt} 家族全量版）",
        out,
        count=1,
    )
    out = re.sub(
        r"使用本库 \*\*\d+ 个字体家族（\d+ 个字体文件）\*\*",
        f"使用本库 **{fam_cnt} 个字体家族（{file_cnt} 个字体文件）**",
        out,
        count=1,
    )
    out = re.sub(
        r"## 二、 已归档纯开源字体全量清单（\d+ 个家族）",
        f"## 二、 已归档纯开源字体全量清单（{fam_cnt} 个家族）",
        out,
        count=1,
    )
    out = re.sub(
        r"上述 \*\*\d+ 个纯开源字体家族\*\*",
        f"上述 **{fam_cnt} 个纯开源字体家族**",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`SIL OFL 1\.1`\*\*（)\d+( 个家族）)",
        rf"\g<1>{lic.get('SIL OFL 1.1', 0)}\g<2>",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`Apache License 2\.0`\*\*（[^）]*?共 )\d+( 个家族）)",
        rf"\g<1>{lic.get('Apache 2.0', 0)}\g<2>",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`IPA Font License v1\.0`\*\*（[^）]*?共 )\d+( 个家族）)",
        rf"\g<1>{lic.get('IPA Font License v1.0', 0)}\g<2>",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`MIT License`\*\*（[^）]*?共 )\d+( 个家族）)",
        rf"\g<1>{lic.get('MIT', 0)}\g<2>",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`ISC License`\*\*（[^）]*?共 )\d+( 个家族)",
        rf"\g<1>{lic.get('ISC', 0)}\g<2>",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`The Unlicense / Public Domain`\*\*（[^）]*?，)\d+( 个家族）)",
        rf"\g<1>{lic.get('The Unlicense', 0)}\g<2>",
        out,
        count=1,
    )
    out = re.sub(
        r"(\* \*\*`M\+ 自由软件许可`\*\*（[^）]*?，)\d+( 个家族）)",
        rf"\g<1>{lic.get('M+ 自由软件许可', 0)}\g<2>",
        out,
        count=1,
    )

    out = replace_anchor_block(
        out,
        COMPLIANCE_TABLES_START,
        COMPLIANCE_TABLES_END,
        render_compliance_tables_block(catalog),
        COMPLIANCE_PATH.name,
    )
    return out


def sync_docs(catalog: dict) -> int:
    """锚点驱动自动同步 README.md 与 COMPLIANCE_GUIDE.md（保留原文换行风格）。"""
    summary = compute_repo_summary(catalog)
    changed = []
    for path, renderer in ((README_PATH, render_synced_readme), (COMPLIANCE_PATH, render_synced_compliance)):
        raw = path.read_text(encoding="utf-8")
        newline = "\r\n" if "\r\n" in raw else "\n"
        norm_in = raw.replace("\r\n", "\n")
        norm_out = renderer(norm_in, catalog, summary)
        if norm_out != norm_in:
            final = norm_out.replace("\n", newline) if newline == "\r\n" else norm_out
            path.write_text(final, encoding="utf-8")
            changed.append(path.name)

    if changed:
        print(f"文档同步完成，已更新：{', '.join(changed)}（家族={summary['family_count']}，桌面字库={summary['total_font_files']}，展字重={summary['font_entry_count']}）")
    else:
        print("README.md 与 COMPLIANCE_GUIDE.md 已是最新状态，无需写入。")
    return 0


def check_docs(catalog: dict) -> int:
    """零容忍逐字比对 README.md / COMPLIANCE_GUIDE.md 与 SSOT 同步结果，并扫描排版波浪号与旧目录。"""
    summary = compute_repo_summary(catalog)
    errors = []

    for path, renderer in ((README_PATH, render_synced_readme), (COMPLIANCE_PATH, render_synced_compliance)):
        raw = path.read_text(encoding="utf-8")
        norm_in = raw.replace("\r\n", "\n")
        name = path.name

        try:
            expected = renderer(norm_in, catalog, summary)
            if norm_in != expected:
                diff = list(
                    difflib.unified_diff(
                        norm_in.splitlines(),
                        expected.splitlines(),
                        fromfile=f"{name} (当前)",
                        tofile=f"{name} (SSOT 预期)",
                        lineterm="",
                        n=1,
                    )
                )
                preview = "\n    ".join(diff[:20])
                errors.append(f"{name} 与 SSOT 不一致，请运行 python build_showcase.py --sync-docs：\n    {preview}")
        except RuntimeError as exc:
            errors.append(str(exc))

        for old_dir in OLD_CATEGORY_DIRS:
            if old_dir in norm_in:
                errors.append(f"{name} 仍残留旧目录名: {old_dir}")

        stripped = re.sub(r"```.*?```", "", norm_in, flags=re.S)
        stripped = re.sub(r"`[^`]*`", "", stripped)
        for idx, line in enumerate(stripped.splitlines(), 1):
            if re.search(r"(?<!\\)(?<!~)~(?!~)", line):
                errors.append(f"{name} 第 {idx} 行存在未转义半角波浪号 `~`: {line[:60]}")

    if errors:
        print("文档一致性校验失败:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"文档零差异校验全部通过！（家族数={summary['family_count']}，"
        f"桌面字库文件={summary['total_font_files']}，展字重数={summary['font_entry_count']}）"
    )
    return 0


def export_tables(catalog: dict) -> None:
    """保留既有 --export-tables 导出功能至 cache/exported_tables.md。"""
    summary = compute_repo_summary(catalog)
    lines = [
        "# 元数据导出汇总\n",
        f"- 家族总数: {summary['family_count']}\n",
        f"- 展字重总数: {summary['font_entry_count']}\n",
        f"- 桌面核心字体文件总数: {summary['total_font_files']}\n",
        f"- 协议分布: {json.dumps(summary['license_counts'], ensure_ascii=False)}\n\n",
        "## README.md 分组表格\n\n",
        render_readme_tables_block(catalog),
        "\n\n## COMPLIANCE_GUIDE.md 分组表格\n\n",
        render_compliance_tables_block(catalog),
        "\n",
    ]
    EXPORT_TABLES_PATH.parent.mkdir(parents=True, exist_ok=True)
    EXPORT_TABLES_PATH.write_text("".join(lines), encoding="utf-8")
    print(f"已导出表格与统计至 {EXPORT_TABLES_PATH}")


def _read_name_record(name_tbl, name_id: int) -> str:
    """优先读取英文或通用平台 name 表记录。"""
    for pid, eid, lid in ((3, 1, 0x0409), (3, 1, 0x0804), (1, 0, 0)):
        rec = name_tbl.getName(name_id, pid, eid, lid)
        if rec:
            try:
                return rec.toUnicode().strip()
            except Exception:
                continue
    for rec in name_tbl.names:
        if rec.nameID == name_id:
            try:
                return rec.toUnicode().strip()
            except Exception:
                continue
    return ""


def inspect_target(target_arg: str) -> int:
    """探测待入库字体文件或家族目录，输出元数据审计报告及标准 catalog JSON 候选模板。"""
    target = Path(target_arg)
    if not target.is_absolute():
        target = (ROOT_DIR / target).resolve()
    if not target.exists():
        print(f"错误：找不到目标路径 {target}", file=sys.stderr)
        return 1

    if target.is_dir():
        font_files = sorted(
            f for f in target.iterdir() if f.is_file() and f.suffix.lower() in DESKTOP_FONT_EXTS
        )
        if not font_files:
            print(f"错误：目录 {target} 下未找到 .ttf/.otf/.ttc 字体文件", file=sys.stderr)
            return 1
        primary = font_files[0]
        fam_dir = target.name
        has_lic = has_license_file(target)
    else:
        font_files = [target]
        primary = target
        fam_dir = target.parent.name
        has_lic = has_license_file(target.parent)

    tt = TTFont(str(primary), lazy=True)
    name_tbl = tt["name"] if "name" in tt else None
    fam_name = _read_name_record(name_tbl, 1) if name_tbl else fam_dir
    subfam = _read_name_record(name_tbl, 2) if name_tbl else "Regular"
    full_name = _read_name_record(name_tbl, 4) if name_tbl else fam_name
    version_str = _read_name_record(name_tbl, 5) if name_tbl else ""
    lic_desc = _read_name_record(name_tbl, 13) if name_tbl else ""
    weight_class = tt["OS/2"].usWeightClass if "OS/2" in tt else 400
    has_fvar = "fvar" in tt
    axes = (
        [{"tag": ax.axisTag, "min": ax.minValue, "default": ax.defaultValue, "max": ax.maxValue} for ax in tt["fvar"].axes]
        if has_fvar
        else []
    )
    is_color = "COLR" in tt and "CPAL" in tt
    glyph_count = len(tt.getGlyphOrder())
    cmap = tt.getBestCmap() or {}
    tt.close()

    cps = set(cmap.keys())
    sc_hit = len(cps & GB2312_LEVEL1_CODEPOINTS)
    sc_cov = round(sc_hit / GB2312_LEVEL1_COUNT * 100.0, 1)
    trial_missing = [ch for ch in dict.fromkeys(FIXED_TRIAL_TEXT) if ord(ch) not in cps]

    # 推断相对路径与分类
    try:
        rel_path = primary.relative_to(ROOT_DIR).as_posix()
        parts = rel_path.split("/")
        cat_guess = parts[1] if len(parts) >= 4 and parts[0] == "fonts" else "01-sans-modern"
    except ValueError:
        rel_path = str(primary)
        cat_guess = "01-sans-modern"

    ver_short = ""
    vm = re.search(r"v?\d+(?:\.\d+)+", version_str, re.I)
    if vm:
        ver_short = vm.group(0) if vm.group(0).lower().startswith("v") else f"v{vm.group(0)}"

    guess_lic = "待核验协议原件"
    lic_low = lic_desc.lower()
    if "open font license" in lic_low or re.search(r"\bofl\b", lic_low):
        guess_lic = "SIL OFL 1.1"
    elif "apache" in lic_low:
        guess_lic = "Apache 2.0"
    elif "ipa font license" in lic_low:
        guess_lic = "IPA Font License v1.0"
    elif re.search(r"\bmit license\b|\bmit\b", lic_low):
        guess_lic = "MIT"
    elif re.search(r"\bisc license\b|\bisc\b", lic_low):
        guess_lic = "ISC"

    is_cjk = sc_hit >= 100
    report = {
        "primary_file": rel_path,
        "sibling_font_files": [f.name for f in font_files],
        "has_license_file_in_dir": has_lic,
        "family_name": fam_name,
        "subfamily": subfam,
        "full_name": full_name,
        "version_raw": version_str,
        "weight_class": weight_class,
        "glyph_count": glyph_count,
        "is_variable": has_fvar,
        "axes": axes,
        "is_color_colr": is_color,
        "gb2312_l1_hit": f"{sc_hit}/{GB2312_LEVEL1_COUNT} ({sc_cov}%)",
        "missing_in_default_trial": "".join(trial_missing) if is_cjk else "(非 CJK 跳过)",
    }
    print("=== 字体元数据自动探测报告 ===")
    print(json.dumps(report, ensure_ascii=False, indent=2))

    tags_guess = []
    if is_color:
        tags_guess.append("color-font")
    template = {
        "family_template": {
            "familyDir": fam_dir,
            "category": cat_guess,
            "displayName": f"**{fam_name}**",
            "readmeDirCol": f"`{fam_dir}/`",
            "license": f"`{guess_lic}`",
            "readmeUsage": "待补充商业适用场景说明",
            "complianceName": f"**{fam_name}**",
            "complianceFilesCol": f"`{fam_dir}/` (`{primary.name}`)",
            "versionRepo": f"`{ver_short or 'latest'}` · [官方仓库](https://github.com/...)",
            "complianceLicense": f"`{guess_lic}`",
            "rfn": "待核验 LICENSE/OFL 原文",
            "complianceTip": "待补充商业印刷与搭配建议。",
        },
        "font_template": {
            "id": re.sub(r"[^A-Za-z0-9]", "", fam_dir),
            "cssFamily": "Demo_" + re.sub(r"[^A-Za-z0-9]", "", fam_dir),
            "category": cat_guess,
            "catLabel": "待填写",
            "name": fam_name,
            "enName": full_name,
            "version": ver_short or "latest",
            "license": guess_lic,
            "rfn": "待核验 LICENSE/OFL 原文",
            "localPath": rel_path,
            "role": "待填写定位",
            "desc": "待填写描述",
            "isCjk": is_cjk,
            "scriptLang": "zh" if is_cjk else "en",
            "tags": tags_guess,
            "familyDir": fam_dir,
        },
    }
    print("\n=== fonts-catalog.json 候选条目模板 ===")
    print(json.dumps(template, ensure_ascii=False, indent=2))
    return 0


def serve_showcase(port: int) -> None:
    """启动零依赖本地预览服务，解锁浏览器直连按需加载 fonts/ 原字库自定义试字。"""
    mimetypes.add_type("font/woff2", ".woff2")
    mimetypes.add_type("font/ttf", ".ttf")
    mimetypes.add_type("font/otf", ".otf")
    mimetypes.add_type("font/collection", ".ttc")

    class QuietHandler(SimpleHTTPRequestHandler):
        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()

        def log_message(self, fmt, *args):
            # 仅打印异常请求避免刷屏
            if args and len(args) >= 2 and str(args[1]).startswith(("4", "5")):
                super().log_message(fmt, *args)

    handler = partial(QuietHandler, directory=str(ROOT_DIR))
    url = f"http://127.0.0.1:{port}/font-showcase.html"
    print(f"本地预览服务已启动：{url}（按 Ctrl+C 停止）")
    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    except OSError as exc:
        print(f"端口 {port} 启动失败: {exc}，请使用 --port 指定其他端口", file=sys.stderr)
        sys.exit(1)
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n本地预览服务已关闭。")
        server.server_close()


def main() -> None:
    parser = argparse.ArgumentParser(description="纯开源商用字体画册构建、审计与探测工具")
    parser.add_argument("--export-tables", action="store_true", help="导出分组 Markdown 清单至 cache/exported_tables.md")
    parser.add_argument("--sync-docs", action="store_true", help="锚点驱动自动同步 README.md 与 COMPLIANCE_GUIDE.md")
    parser.add_argument("--check-docs", action="store_true", help="零差异校验 README.md 与 COMPLIANCE_GUIDE.md 一致性")
    parser.add_argument("--inspect", metavar="PATH", help="探测新字体文件或家族目录，输出覆盖率报告与 catalog 候选模板")
    parser.add_argument("--serve", action="store_true", help="启动本地 HTTP 预览服务以解锁原字库按需自定义试字")
    parser.add_argument("--port", type=int, default=8765, help="指定 --serve 监听端口（默认 8765）")
    parser.add_argument("--rebuild-cache", action="store_true", help="忽略本地子集与覆盖率缓存，强制全量重新生成")
    args = parser.parse_args()

    # --inspect 允许探测尚未录入 catalog 的外部或新入库文件
    if args.inspect:
        sys.exit(inspect_target(args.inspect))

    if args.serve:
        serve_showcase(args.port)
        return

    catalog = load_catalog()
    validate_catalog(catalog)

    if args.export_tables:
        export_tables(catalog)
        return

    if args.sync_docs:
        sys.exit(sync_docs(catalog))

    if args.check_docs:
        sys.exit(check_docs(catalog))

    summary = compute_repo_summary(catalog)
    font_faces_css, runtime_fonts, stats = build_font_faces_and_payload(
        catalog["fonts"], rebuild_cache=args.rebuild_cache
    )
    new_html = render_html_from_template(catalog, font_faces_css, runtime_fonts, summary)
    HTML_PATH.write_text(new_html, encoding="utf-8")

    html_kb = round(HTML_PATH.stat().st_size / 1024, 2)
    print(json.dumps({**stats, "output_html_kb": html_kb}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
