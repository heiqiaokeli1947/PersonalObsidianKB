#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""跨项目知识库维护工具（仅标准库，无需安装依赖）。

常用命令：
  python tools/kb.py new --type pit --title "标题" --tags pwm,ramp
  python tools/kb.py index
  python tools/kb.py lint
  python tools/kb.py search 关键词
  python tools/kb.py extract <project_memory.md> [--project 项目名]
  python tools/kb.py promote inbox/xxx.md
  python tools/kb.py audit
  python tools/kb.py datasheets
  python tools/kb.py stats
"""

import argparse
import difflib
import json
import re
import sys
import time
from datetime import date, datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

KB_ROOT = Path(__file__).resolve().parent.parent
ENTRIES_DIR = KB_ROOT / "entries"
INBOX_DIR = KB_ROOT / "inbox"
INDEX_FILE = KB_ROOT / "00-INDEX.md"
CHANGELOG_FILE = KB_ROOT / "CHANGELOG.md"
DATASHEETS_DIR = KB_ROOT / "assets" / "datasheets"
DATASHEET_MANIFEST = DATASHEETS_DIR / "manifest.json"
DATASHEET_INDEX = KB_ROOT / "01-DATASHEETS.md"
PROJECTS_ROOT = KB_ROOT.parent

TYPE_META = {
    "CON": ("constraints", "constraint", "硬约束"),
    "PAT": ("patterns", "pattern", "工程模式"),
    "REC": ("recipes", "recipe", "参考实现"),
    "PIT": ("pitfalls", "pitfall", "踩坑与修复"),
    "TOOL": ("tooling", "tool", "工具与设备"),
}
TYPE_BY_KEY = {"con": "CON", "pat": "PAT", "rec": "REC", "pit": "PIT", "tool": "TOOL"}
VERIFIED_VALUES = ("hardware", "code-only")

SKELETON = {
    "constraint": "## 约束\n\n## 原因\n\n## 违反后果\n\n## 适用范围\n\n## 来源\n",
    "pattern": "## 问题\n\n## 方案\n\n## 关键代码\n\n## 适配点\n\n## 来源\n",
    "recipe": "## 用途\n\n## 来源\n\n## 依赖\n\n## API 契约\n\n## 移植步骤\n\n## 适配点\n\n## 验证状态\n",
    "pitfall": "## 症状\n\n## 根因\n\n## 解法\n\n## 验证\n\n## 来源\n",
    "tool": "## 用途\n\n## 连接与前置条件\n\n## 使用方法\n\n## 常用命令\n\n## 已知陷阱\n\n## 来源\n",
}

SECTION_TYPE = {
    "hard constraints": "CON",
    "hard constraint": "CON",
    "硬约束": "CON",
    "engineering conventions": "PAT",
    "engineering convention": "PAT",
    "工程约定": "PAT",
    "lessons learned": "PIT",
    "lessons learn": "PIT",
    "经验教训": "PIT",
    "踩坑记录": "PIT",
}


# ---------------------------------------------------------------- 基础读写
def read_text(path):
    return Path(path).read_text(encoding="utf-8")


def write_text(path, text):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding="utf-8")


def parse_entry(path):
    """解析 front matter，返回 (meta, body)。"""
    text = read_text(path)
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text.strip()
    meta = {}
    end = 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
        if ":" in lines[i]:
            key, value = lines[i].split(":", 1)
            meta[key.strip()] = value.strip()
    body = "\n".join(lines[end + 1:]).strip()
    return meta, body


def parse_list(value):
    value = (value or "").strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [item.strip() for item in value.split(",") if item.strip()]


def norm_title(title):
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", (title or "").lower())


def slugify(title, limit=60):
    slug = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", title or "").strip("-")
    return (slug[:limit].strip("-") or "entry")


def load_entries():
    result = []
    for path in sorted(ENTRIES_DIR.rglob("*.md")):
        meta, body = parse_entry(path)
        if meta:
            meta["_path"] = path
            meta["_body"] = body
            result.append(meta)
    return result


def next_id(prefix):
    top = 0
    for path in ENTRIES_DIR.rglob("*.md"):
        match = re.match(prefix + r"-(\d+)", path.name)
        if match:
            top = max(top, int(match.group(1)))
    return "%s-%04d" % (prefix, top + 1)


def render_entry(meta, body):
    keys = ["id", "type", "title", "platform", "firmware", "verified",
            "verified_at", "projects", "reused_by", "tags", "updated", "source", "similar"]
    lines = ["---"]
    for key in keys:
        value = meta.get(key, "")
        if isinstance(value, list):
            value = "[%s]" % ", ".join(value)
        lines.append("%s: %s" % (key, value))
    lines.append("---")
    return "\n".join(lines) + "\n\n" + body.strip() + "\n"


def append_changelog(action, entry_id, title, path_hint=""):
    today = date.today().isoformat()
    line = "- %s %s %s %s" % (today, action, entry_id, title)
    if path_hint:
        line += " (%s)" % path_hint
    text = read_text(CHANGELOG_FILE) if CHANGELOG_FILE.exists() else "# 知识库变更记录\n\n"
    if not text.endswith("\n"):
        text += "\n"
    write_text(CHANGELOG_FILE, text + line + "\n")


# ---------------------------------------------------------------- 命令
def cmd_new(args):
    prefix = TYPE_BY_KEY[args.type]
    dirname, typename, _ = TYPE_META[prefix]
    entry_id = next_id(prefix)
    meta = {
        "id": entry_id,
        "type": typename,
        "title": args.title,
        "platform": args.platform or "ESP32-S3",
        "firmware": args.firmware or "MicroPython v1.28.0",
        "verified": args.verified,
        "verified_at": date.today().isoformat() if args.verified == "hardware" else "",
        "projects": parse_list(args.projects) or [args.project] if (args.projects or args.project) else [],
        "tags": parse_list(args.tags),
        "updated": date.today().isoformat(),
        "source": args.source or "",
    }
    path = ENTRIES_DIR / dirname / ("%s-%s.md" % (entry_id, slugify(args.title)))
    write_text(path, render_entry(meta, SKELETON[typename]))
    append_changelog("新建", entry_id, args.title)
    cmd_index(args)
    print("已创建：%s" % path)
    return 0


def collect_rows():
    rows = {}
    for prefix, (_, _, label) in TYPE_META.items():
        rows[prefix] = []
    for meta in load_entries():
        entry_id = meta.get("id", "")
        prefix = entry_id.split("-")[0]
        if prefix in rows:
            rows[prefix].append(meta)
    return rows


def render_index():
    rows = collect_rows()
    entries = [meta for group in rows.values() for meta in group]
    hardware = sum(1 for meta in entries if meta.get("verified") == "hardware")
    code_only = len(entries) - hardware
    lines = [
        "# 跨项目知识库索引",
        "",
        "> 本文件由 `python tools/kb.py index` 自动生成，请勿手工编辑。",
        "> 共 %d 条 · 硬件已验证 %d · 仅代码推断 %d · 生成日期 %s"
        % (len(entries), hardware, code_only, date.today().isoformat()),
        "> 数据手册索引：[01-DATASHEETS.md](01-DATASHEETS.md)（`python tools/kb.py datasheets`）",
        "",
        "## 按类型",
        "",
    ]
    for prefix in ("CON", "PAT", "REC", "PIT", "TOOL"):
        dirname, _, label = TYPE_META[prefix]
        group = sorted(rows[prefix], key=lambda m: m.get("id", ""))
        lines.append("### %s %s（%d）" % (prefix, label, len(group)))
        lines.append("")
        if not group:
            lines.extend(["_暂无条目_", ""])
            continue
        lines.append("| ID | 标题 | 平台 | 验证 | 标签 | 更新 |")
        lines.append("|---|---|---|---|---|---|")
        for meta in group:
            verified = meta.get("verified", "")
            if meta.get("verified_at"):
                verified += " / " + meta["verified_at"]
            lines.append("| [%s](entries/%s/%s) | %s | %s | %s | %s | %s |" % (
                meta.get("id", ""),
                dirname,
                meta["_path"].name,
                meta.get("title", ""),
                meta.get("platform", ""),
                verified,
                meta.get("tags", ""),
                meta.get("updated", ""),
            ))
        lines.append("")

    pending = [meta for meta in entries if meta.get("verified") != "hardware"]
    lines.extend(["## 待硬件验证（%d）" % len(pending), ""])
    if pending:
        for meta in sorted(pending, key=lambda m: m.get("id", "")):
            lines.append("- %s %s（来源：%s）" % (
                meta.get("id", ""), meta.get("title", ""), meta.get("source", "") or "-"))
    else:
        lines.append("_无_")
    lines.append("")

    tags = {}
    for meta in entries:
        for tag in parse_list(meta.get("tags", "")):
            tags[tag] = tags.get(tag, 0) + 1
    lines.extend(["## 标签", ""])
    if tags:
        lines.append(" · ".join("%s(%d)" % (tag, count) for tag, count in
                                sorted(tags.items(), key=lambda kv: (-kv[1], kv[0]))))
    else:
        lines.append("_无_")
    lines.append("")
    return "\n".join(lines)


def cmd_index(_args=None):
    write_text(INDEX_FILE, render_index())
    print("索引已重建：%s" % INDEX_FILE)
    return 0


def cmd_lint(_args=None):
    entries = load_entries()
    errors, warnings = [], []
    seen_ids, seen_titles = {}, {}

    for meta in entries:
        path = meta["_path"]
        entry_id = meta.get("id", "")
        for key in ("id", "type", "title", "verified", "updated"):
            if not meta.get(key):
                errors.append("%s 缺少必填字段 %s" % (path.name, key))
        if entry_id and not path.name.startswith(entry_id + "-"):
            errors.append("%s 文件名与 ID %s 不一致" % (path.name, entry_id))
        if meta.get("verified") and meta["verified"] not in VERIFIED_VALUES:
            errors.append("%s verified 值非法：%s" % (path.name, meta["verified"]))
        if entry_id in seen_ids:
            errors.append("ID 重复：%s（%s / %s）" % (
                entry_id, seen_ids[entry_id].name, path.name))
        seen_ids[entry_id] = path
        key = norm_title(meta.get("title", ""))
        if key in seen_titles:
            errors.append("标题重复：%s / %s" % (seen_titles[key].name, path.name))
        elif key:
            seen_titles[key] = path
        if not meta.get("tags"):
            warnings.append("%s 未设置 tags" % path.name)
        if not meta.get("source"):
            warnings.append("%s 未记录 source" % path.name)

    current = INDEX_FILE.read_text(encoding="utf-8") if INDEX_FILE.exists() else ""
    if current != render_index():
        errors.append("00-INDEX.md 不是最新，请运行 python tools/kb.py index")

    for meta in entries:
        title_key = norm_title(meta.get("title", ""))
        for other in entries:
            if other is meta:
                continue
            ratio = difflib.SequenceMatcher(
                None, title_key, norm_title(other.get("title", ""))).ratio()
            if 0.86 <= ratio < 1.0:
                warnings.append("疑似重复：%s ↔ %s（相似度 %.2f）" % (
                    meta.get("id"), other.get("id"), ratio))

    for item in warnings:
        print("[WARN] " + item)
    for item in errors:
        print("[ERROR] " + item)
    print("校验完成：%d 条，%d 错误，%d 警告" % (len(entries), len(errors), len(warnings)))
    return 1 if errors else 0


def cmd_search(args):
    keyword = args.keyword.lower()
    hits = 0
    for path in sorted(ENTRIES_DIR.rglob("*.md")):
        meta, body = parse_entry(path)
        haystack = "\n".join([meta.get("id", ""), meta.get("title", ""),
                              meta.get("tags", ""), body]).lower()
        if keyword not in haystack:
            continue
        hits += 1
        print("%s  %s  [%s]" % (meta.get("id", "?"), meta.get("title", path.stem),
                                meta.get("verified", "-")))
        print("    %s" % path)
        for line in body.splitlines():
            if keyword in line.lower():
                print("    > %s" % line.strip()[:160])
                break
    print("命中 %d 条" % hits)
    return 0 if hits else 1


def _clean_text(text):
    return re.sub(r"[\s\W_]+", "", (text or "").lower())


def bigrams(text):
    """字符二元组，对中文同样有效；纯英文短句也能近似。"""
    cleaned = _clean_text(text)
    if len(cleaned) < 2:
        return {cleaned} if cleaned else set()
    return set(cleaned[i:i + 2] for i in range(len(cleaned) - 1))


def is_duplicate(text, existing):
    """候选是全句、已有条目多为短标题，用包含关系 + 相似度双重判断。"""
    key = norm_title(text)
    for other in existing:
        if not other:
            continue
        if len(other) >= 6 and other in key:
            return True
        if difflib.SequenceMatcher(None, key[:80], other[:80]).ratio() >= 0.80:
            return True
    return False


def keywords(text):
    """提取技术关键词，用于跨语言的近似重复提示。"""
    return set(re.findall(r"[a-z0-9_]{3,}", (text or "").lower()))


def similar_entry(text, metas):
    """返回 (相似度, 条目ID)。

    综合三种信号，避免只看英文关键词导致中文条目重复入库：
    - 字符二元组 Dice：中文换措辞仍高度重合；
    - 标题序列相似度：同义改写；
    - 英文技术词 Jaccard：跨语言条目（中英混写）兜底。
    """
    src_bi = bigrams(text)
    src_kw = keywords(text)
    src_clean = _clean_text(text)
    src_head = src_clean[:80]
    best_ratio, best_id = 0.0, ""
    for meta in metas:
        base = " ".join([meta.get("title", ""), meta.get("tags", ""),
                         meta.get("_body", "")[:800]])
        tgt_bi = bigrams(" ".join([meta.get("title", ""), meta.get("tags", "")]))
        dice = (2 * len(src_bi & tgt_bi) / float(len(src_bi) + len(tgt_bi))
                if src_bi and tgt_bi else 0.0)
        seq = difflib.SequenceMatcher(
            None, src_head, _clean_text(meta.get("title", ""))[:80]).ratio()
        tgt_kw = keywords(" ".join([meta.get("title", ""), meta.get("tags", "")]))
        union = src_kw | tgt_kw
        kw = len(src_kw & tgt_kw) / float(len(union)) if union else 0.0
        cheap = max(dice, seq, kw * 0.85)
        lcs = 0.0
        if cheap >= 0.20 and src_clean:
            # 候选常是条目原文的扩写：用最长公共子串占候选长度的比例判断
            base_clean = _clean_text(base)
            if base_clean:
                lcs = difflib.SequenceMatcher(
                    None, src_clean, base_clean, autojunk=False).find_longest_match(
                    0, len(src_clean), 0, len(base_clean)).size / float(len(src_clean))
        ratio = max(cheap, lcs)
        if ratio > best_ratio:
            best_ratio, best_id = ratio, meta.get("id", "")
    return best_ratio, best_id


def cmd_extract(args):
    today = date.today().isoformat()
    created, skipped = 0, 0
    metas = load_entries()
    existing = [norm_title(meta.get("title", "")) for meta in metas]
    existing += [norm_title(parse_entry(path)[0].get("title", ""))
                 for path in INBOX_DIR.glob("*.md")]

    for source in args.sources:
        source_path = Path(source)
        if not source_path.exists():
            print("[WARN] 文件不存在：%s" % source_path)
            continue
        project = args.project or source_path.parent.name
        current_type = None
        bullets = []
        buffer = None
        for raw in read_text(source_path).splitlines():
            line = raw.rstrip()
            if line.startswith("## "):
                heading = line[3:].strip().lower()
                current_type = SECTION_TYPE.get(heading)
                buffer = None
                continue
            if current_type and re.match(r"^[-*]\s+", line):
                text = re.sub(r"^[-*]\s+", "", line).strip()
                buffer = [text]
                bullets.append((current_type, buffer))
                continue
            if current_type and buffer is not None and line.startswith((" ", "\t")) and line.strip():
                buffer.append(line.strip())
                continue
            if line.strip() == "":
                buffer = None

        for entry_type, parts in bullets:
            text = " ".join(parts).strip()
            if len(text) < 12:
                continue
            if is_duplicate(text, existing):
                skipped += 1
                continue
            ratio, nearest = similar_entry(text, metas)
            if ratio >= 0.45:
                skipped += 1
                print("跳过（疑似 %s，重合度 %.2f）：%s" % (nearest, ratio, text[:60]))
                continue
            existing.append(norm_title(text))
            prefix = entry_type
            _, typename, _ = TYPE_META[prefix]
            created += 1
            candidate = INBOX_DIR / ("%s-%s-%02d.md" % (today, prefix.lower(), created))
            meta = {
                "id": "",
                "type": typename,
                "title": text if len(text) <= 60 else text[:57] + "...",
                "platform": "ESP32-S3",
                "firmware": "",
                "verified": "code-only",
                "verified_at": "",
                "projects": [project],
                "tags": [],
                "updated": today,
                "source": str(source_path),
                "similar": nearest if ratio >= 0.25 else "",
            }
            body = "## 原始记录\n\n%s\n\n## 待补充\n\n- 症状 / 根因 / 解法\n" % text
            write_text(candidate, render_entry(meta, body))
            print("候选：%s" % candidate.name)
    print("抽取完成：新增候选 %d，跳过疑似重复 %d。请人工确认后执行 promote。" % (created, skipped))
    return 0


def cmd_promote(args):
    source = Path(args.candidate)
    if not source.is_absolute():
        source = (KB_ROOT / args.candidate) if (KB_ROOT / args.candidate).exists() else source
    meta, body = parse_entry(source)
    if not meta:
        print("[ERROR] 候选文件缺少 front matter：%s" % source)
        return 1
    typename = meta.get("type", "pitfall")
    prefix = next((key for key, value in TYPE_META.items() if value[1] == typename), None)
    if not prefix:
        print("[ERROR] 未知 type：%s" % typename)
        return 1
    dirname = TYPE_META[prefix][0]
    entry_id = next_id(prefix)
    meta["id"] = entry_id
    meta["verified"] = args.verified
    meta["verified_at"] = date.today().isoformat() if args.verified == "hardware" else ""
    meta["updated"] = date.today().isoformat()
    if args.tags:
        meta["tags"] = parse_list(args.tags)
    target = ENTRIES_DIR / dirname / ("%s-%s.md" % (entry_id, slugify(meta.get("title", ""))))
    write_text(target, render_entry(meta, body))
    source.unlink()
    append_changelog("转正", entry_id, meta.get("title", ""))
    cmd_index(None)
    print("已转正：%s" % target)
    return 0


def cmd_stats(_args=None):
    entries = load_entries()
    print("条目总数：%d" % len(entries))
    for prefix, (_, _, label) in TYPE_META.items():
        count = sum(1 for meta in entries if meta.get("id", "").startswith(prefix + "-"))
        print("  %s %s：%d" % (prefix, label, count))
    for value in VERIFIED_VALUES:
        count = sum(1 for meta in entries if meta.get("verified") == value)
        print("  verified=%s：%d" % (value, count))
    projects = {}
    for meta in entries:
        for project in parse_list(meta.get("projects", "")):
            projects[project] = projects.get(project, 0) + 1
    for project, count in sorted(projects.items(), key=lambda kv: -kv[1]):
        print("  来源 %s：%d" % (project, count))
    return 0


def parse_date(value):
    try:
        return date.fromisoformat((value or "").strip())
    except (TypeError, ValueError):
        return None


def check_source(source, projects_root):
    """核对 source 是否仍可追溯，返回问题列表（空表示正常或属于外部资料）。"""
    raw = (source or "").strip()
    if not raw:
        return []
    if re.match(r"^[A-Za-z]:[\\/]", raw) or raw.startswith("\\\\"):
        return [] if Path(raw).exists() else ["来源路径不存在：%s" % raw]
    if ":" in raw:
        name, rel = (part.strip() for part in raw.split(":", 1))
        project_dir = projects_root / name
        if not project_dir.is_dir():
            return ["来源项目不存在：%s" % name]
        if rel and Path(rel).name == "project_memory.md":
            return []  # 项目记忆存放在全局记忆目录，不在项目文件夹内
        if rel and not (project_dir / rel).exists():
            return ["来源文件不存在：%s" % (project_dir / rel)]
        return []
    name = raw.split("@")[0].split()[0]
    if (projects_root / name).is_dir():
        return []
    return []  # 手册、数据手册等外部资料，不校验本地存在性


def cmd_audit(args):
    entries = load_entries()
    projects_root = Path(args.projects_root) if args.projects_root else PROJECTS_ROOT
    today = date.today()
    errors, warnings = [], []
    stale, missing_verified_at = [], []
    cold = []

    for meta in entries:
        entry_id = meta.get("id", "?")
        if meta.get("verified") == "hardware":
            verified_at = parse_date(meta.get("verified_at"))
            if verified_at is None:
                missing_verified_at.append(entry_id)
            elif (today - verified_at).days > args.max_age_days:
                stale.append((entry_id, (today - verified_at).days,
                              meta.get("title", "")))
            elif not parse_list(meta.get("reused_by", "")) and \
                    (today - verified_at).days > args.cold_days:
                cold.append((entry_id, (today - verified_at).days,
                             meta.get("title", "")))
        for issue in check_source(meta.get("source", ""), projects_root):
            warnings.append("%s %s" % (entry_id, issue))

    backlog = []
    for path in sorted(INBOX_DIR.glob("*.md")):
        if path.name.startswith("DRAFT-"):
            continue
        meta, _ = parse_entry(path)
        created = parse_date(meta.get("updated")) or date.fromtimestamp(path.stat().st_mtime)
        days = (today - created).days
        if days > args.inbox_days:
            backlog.append((path.name, days))

    if not INDEX_FILE.exists() or read_text(INDEX_FILE) != render_index():
        errors.append("00-INDEX.md 不是最新，请运行 python tools/kb.py index")
    rendered_sheets = render_datasheets()
    if rendered_sheets and (not DATASHEET_INDEX.exists()
                            or read_text(DATASHEET_INDEX) != rendered_sheets[0]):
        errors.append("01-DATASHEETS.md 不是最新，请运行 python tools/kb.py datasheets")

    for entry_id, days, title in stale:
        print("[复验] %s 距上次硬件验证 %d 天：%s" % (entry_id, days, title))
    for entry_id, days, title in cold:
        print("[冷门] %s 已 %d 天未被复用：%s" % (entry_id, days, title))
    if missing_verified_at:
        print("[信息] 未记录验证日期：%s" % ", ".join(missing_verified_at))
    for item in warnings:
        print("[来源] %s" % item)
    for name, days in backlog:
        print("[积压] inbox/%s 已等待 %d 天" % (name, days))
    for item in errors:
        print("[ERROR] %s" % item)

    total = len(stale) + len(cold) + len(warnings) + len(backlog)
    if not total and not errors:
        print("巡检通过：%d 条，无待复验、无孤儿来源、无积压候选。" % len(entries))
    print("巡检完成：%d 条，%d 错误，%d 提示（复验阈值 %d 天，inbox 阈值 %d 天）"
          % (len(entries), len(errors), total, args.max_age_days, args.inbox_days))
    return 1 if errors else 0


def render_datasheets():
    """根据清单生成数据手册索引，返回 (文本, 条目数, 缺失数)；清单不可用时返回 None。"""
    if not DATASHEET_MANIFEST.exists():
        return None
    try:
        items = json.loads(read_text(DATASHEET_MANIFEST))
    except ValueError:
        return None

    lines = [
        "# 数据手册索引",
        "",
        "> 由 `python tools/kb.py datasheets` 根据 `assets/datasheets/manifest.json` 生成，请勿手工编辑。",
        "> 用法：先在本表按型号或类别定位，拿到接口、地址与关键参数；需要寄存器细节时再打开对应 PDF。",
        "",
        "| 型号 | 类别 | 接口 | 地址 | 供电 | 关键参数 | 文档 | 使用项目 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    missing = []
    for item in sorted(items, key=lambda row: row.get("model", "")):
        name = (item.get("file") or "").strip()
        if name and (DATASHEETS_DIR / name).exists():
            doc = "[%s](assets/datasheets/%s)" % (name, name)
        else:
            doc = "缺失"
            missing.append("%s：%s" % (item.get("model", "?"), item.get("note") or "需补"))
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            item.get("model", ""),
            item.get("category", ""),
            item.get("interface", ""),
            item.get("address", ""),
            item.get("voltage", ""),
            item.get("specs", ""),
            doc,
            "、".join(item.get("projects", [])),
        ))

    lines.extend(["", "## 缺失文档（%d）" % len(missing), ""])
    if missing:
        lines.extend("- " + row for row in missing)
    else:
        lines.append("_无_")
    sources = sorted((item.get("model", ""), item["url"])
                     for item in items if item.get("url"))
    lines.extend(["", "## 文档来源（%d）" % len(sources), ""])
    if sources:
        lines.extend("- %s：%s" % (model, url) for model, url in sources)
    else:
        lines.append("_无_")
    lines.extend(["", "## 相关条目", "",
                  "- 传感器驱动与 API：`REC-0005`",
                  "- PMS5003I 接入约束：`CON-0010`", ""])
    return "\n".join(lines), len(items), len(missing)


def cmd_datasheets(_args=None):
    rendered = render_datasheets()
    if rendered is None:
        print("[ERROR] 缺少或无法解析 %s" % DATASHEET_MANIFEST)
        return 1
    text, total, missing = rendered
    write_text(DATASHEET_INDEX, text)
    print("数据手册索引已生成：%s（%d 项，缺失 %d）" % (DATASHEET_INDEX, total, missing))
    return 0


SCAN_PATTERNS = ("*.md", "Doc/**/*.md", "domain/*.py", "driver/*.py",
                 "main.py", "boot.py", "static/index.html")


def scan_sources(projects_root):
    """扫描项目中有可能沉淀知识的文档与核心代码文件。"""
    found = set()
    for project in sorted(Path(projects_root).iterdir()):
        if not project.is_dir() or project.name.startswith((".", "_")):
            continue
        for pattern in SCAN_PATTERNS:
            for path in project.glob(pattern):
                if path.is_file():
                    found.add(path)
    return sorted(found)


def cmd_digest(args):
    reports = KB_ROOT / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    state_file = reports / ".digest-state.json"
    last = 0.0
    if state_file.exists():
        try:
            last = float(json.loads(read_text(state_file)).get("last_scan", 0))
        except (ValueError, TypeError):
            last = 0.0

    root = Path(args.projects_root) if args.projects_root else PROJECTS_ROOT
    files = scan_sources(root)
    changed = [] if not last else [path for path in files if path.stat().st_mtime > last]
    grouped = {}
    for path in changed:
        try:
            project = path.relative_to(root).parts[0]
        except ValueError:
            project = "unknown"
        grouped.setdefault(project, []).append(path)

    lines = ["# 待提炼清单 %s" % date.today().isoformat(), "",
             "> 由 `python tools/kb.py digest` 生成。仅提示可能有新知识，不代表尚未入库。", ""]
    if last:
        lines.append("> 统计起点：%s" % datetime.fromtimestamp(last).strftime("%Y-%m-%d %H:%M"))
    else:
        lines.append("> 首次运行：仅建立基线，不列出历史文件。")
    lines.append("")
    for project in sorted(grouped):
        lines.extend(["## %s（%d）" % (project, len(grouped[project])), ""])
        for path in grouped[project]:
            stamp = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
            lines.append("- `%s`  %s" % (path.relative_to(root), stamp))
        lines.append("")

    report = reports / ("pending-digest-%s.md" % date.today().strftime("%Y%m%d"))
    write_text(report, "\n".join(lines))
    write_text(state_file, json.dumps({"last_scan": time.time()}, ensure_ascii=False))
    print("变更扫描完成：%d 个文件，报告：%s" % (len(changed), report))
    return 0


def cmd_draft(_args=None):
    items = []
    for path in sorted(INBOX_DIR.glob("*.md")):
        if path.name.startswith("DRAFT-"):
            continue
        meta, _ = parse_entry(path)
        items.append((path, meta))
    if not items:
        print("inbox 无候选，无需生成草稿")
        return 0

    groups = {}
    for path, meta in items:
        groups.setdefault(meta.get("type", "unknown"), []).append((path, meta))
    lines = ["# 候选草稿 %s" % date.today().isoformat(), "",
             "> 由 `python tools/kb.py draft` 生成，只用于集中审阅；确认后逐条 promote。", "",
             "共 %d 条候选。" % len(items), ""]
    for typename in sorted(groups):
        rows = groups[typename]
        lines.extend(["## %s（%d）" % (typename, len(rows)), ""])
        for path, meta in rows:
            lines.append("- **%s**" % meta.get("title", path.stem))
            lines.append("  - 文件：`inbox/%s`" % path.name)
            if meta.get("projects"):
                lines.append("  - 项目：%s" % meta.get("projects"))
            if meta.get("similar"):
                lines.append("  - 疑似相近：%s" % meta.get("similar"))
            lines.append("  - 转正：`python tools/kb.py promote inbox/%s --verified code-only`"
                         % path.name)
        lines.append("")
    out = INBOX_DIR / ("DRAFT-%s.md" % date.today().strftime("%Y%m%d"))
    write_text(out, "\n".join(lines))
    print("候选草稿已生成：%s（%d 条）" % (out, len(items)))
    return 0


def cmd_reuse(args):
    entries = load_entries()
    target = next((meta for meta in entries if meta.get("id") == args.entry_id), None)
    if target is None:
        print("[ERROR] 找不到条目：%s" % args.entry_id)
        return 1
    reused = parse_list(target.get("reused_by", ""))
    if args.project not in reused:
        reused.append(args.project)
    meta = dict(target)
    meta["reused_by"] = reused
    meta["updated"] = date.today().isoformat()
    write_text(target["_path"], render_entry(meta, target["_body"]))
    append_changelog("复用", args.entry_id, target.get("title", ""), args.project)
    cmd_index(None)
    print("已记录复用：%s ← %s" % (args.entry_id, args.project))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description="跨项目知识库维护工具")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="新建条目骨架")
    p_new.add_argument("--type", required=True, choices=list(TYPE_BY_KEY))
    p_new.add_argument("--title", required=True)
    p_new.add_argument("--platform", default="")
    p_new.add_argument("--firmware", default="")
    p_new.add_argument("--verified", default="code-only", choices=list(VERIFIED_VALUES))
    p_new.add_argument("--project", default="")
    p_new.add_argument("--projects", default="")
    p_new.add_argument("--tags", default="")
    p_new.add_argument("--source", default="")
    p_new.set_defaults(func=cmd_new)

    sub.add_parser("index", help="重建索引").set_defaults(func=cmd_index)
    sub.add_parser("lint", help="校验条目").set_defaults(func=cmd_lint)
    sub.add_parser("datasheets", help="生成数据手册索引").set_defaults(func=cmd_datasheets)
    sub.add_parser("stats", help="统计").set_defaults(func=cmd_stats)

    p_search = sub.add_parser("search", help="检索")
    p_search.add_argument("keyword")
    p_search.set_defaults(func=cmd_search)

    p_extract = sub.add_parser("extract", help="从 project_memory 抽取候选")
    p_extract.add_argument("sources", nargs="+")
    p_extract.add_argument("--project", default="")
    p_extract.set_defaults(func=cmd_extract)

    p_promote = sub.add_parser("promote", help="候选转正")
    p_promote.add_argument("candidate")
    p_promote.add_argument("--verified", default="code-only", choices=list(VERIFIED_VALUES))
    p_promote.add_argument("--tags", default="")
    p_promote.set_defaults(func=cmd_promote)

    p_audit = sub.add_parser("audit", help="巡检：过期复验、孤儿来源、inbox 积压")
    p_audit.add_argument("--max-age-days", type=int, default=180,
                         help="硬件验证结论的复验周期，默认 180 天")
    p_audit.add_argument("--inbox-days", type=int, default=7,
                         help="inbox 候选最长等待天数，默认 7 天")
    p_audit.add_argument("--cold-days", type=int, default=365,
                         help="未被复用多久后提示为冷门，默认 365 天")
    p_audit.add_argument("--projects-root", default="",
                         help="项目根目录，默认取知识库同级目录")
    p_audit.set_defaults(func=cmd_audit)

    p_reuse = sub.add_parser("reuse", help="记录条目被某项目复用")
    p_reuse.add_argument("entry_id")
    p_reuse.add_argument("--project", required=True)
    p_reuse.set_defaults(func=cmd_reuse)

    p_digest = sub.add_parser("digest", help="扫描项目文档变更，生成待提炼清单")
    p_digest.add_argument("--projects-root", default="")
    p_digest.set_defaults(func=cmd_digest)

    sub.add_parser("draft", help="汇总 inbox 候选生成草稿").set_defaults(func=cmd_draft)
    return parser


def main():
    args = build_parser().parse_args()
    ENTRY_DIRS = [ENTRIES_DIR / name for name, _, _ in TYPE_META.values()]
    for directory in ENTRY_DIRS:
        directory.mkdir(parents=True, exist_ok=True)
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
