#!/usr/bin/env python3
"""
Generic Skill Purity, Template-Coverage, Link, and Script-Interface Auditor.

Designed for academic-writing-skill-builder and any child writing skill built
from it. Runs with zero third-party dependencies (Python 3.9+ stdlib only).

Usage:
    python scripts/audit_skill_purity.py [skill_dir] [--lang zh|en|auto]

Documented, Minimal Scope Boundaries (Justification Required):
1. Year-token check excludes only factual corpus/test logs
   (validation-record.md, sample-registry.md, observation-notes.md) and LICENSE,
   because those files legitimately record observed sample years and test dates.
   Rule docs, templates (.tex/.cls/.sty/.typ), and scripts are NEVER exempted.
2. CJK punctuation checks apply only outside fenced code blocks, inline code,
   URLs, and YAML frontmatter, so LaTeX/shell snippets and code identifiers are
   not falsely flagged.
3. Suspicious tolerance detection targets threshold comparisons, limit/grace
   expressions, and broad alphabet exemptions rather than ordinary plotting
   coordinate offsets (such as `y - 0.02`).
4. Child-auditor strength check skips only when the script inspects itself
   (`is_self`); no line-pattern exemptions or negative threshold graces exist.
"""

from __future__ import annotations

import argparse
import ast
import pathlib
import re
import sys
from typing import List, Set, Tuple

YEAR_EXEMPT_NAMES = {
    "validation-record.md",
    "sample-registry.md",
    "observation-notes.md",
    "LICENSE",
}

TEMPLATE_EXTS = {".tex", ".cls", ".sty", ".typ", ".bst", ".csl", ".yaml", ".yml"}

# Curated Chinese coined-jargon, colloquial, and AI-cliche terms (kept in script,
# never dumped into Markdown skill prose to avoid context pollution).
ZH_BANNED_TERMS = (
    "眯眼测试", "逻辑真值", "设计语法", "视觉名词", "设计规格表",
    "减法精修", "隐形网格", "视觉重量", "视觉轻重", "负样本反测",
    "功能块普查", "默认禁设", "零泄题", "工具互锁", "报绿灯",
    "落账", "台账", "托底", "收口", "用词卫生",
    "赋能", "抓手", "闭环", "反哺", "底层逻辑", "顶层设计",
    "颗粒度", "破局", "痛点", "组合拳", "护城河", "降维打击",
    "硬核", "天花板", "图译文", "算术保真", "压轴", "画风",
    "硬伤", "断链", "发虚", "发飘", "微斜线", "呈选", "风格联动",
    "透明散件", "比选", "顺编", "宽严分层", "选型板", "拍板",
    "自判", "自批自过", "宣而不检", "挑刺", "废话",
    "低耗时", "双边原句", "不报喜不报忧", "报喜隐忧", "露怯",
    "清障", "白名单", "硬上限", "定锚", "剥词看骨", "决策考古",
    "视觉产线", "信息设计源", "开后门", "硬塞", "硬套", "写串",
    "写死", "锁死", "过死", "卡死", "限死", "定死",
    "伪 3D", "硬拼", "硬画", "硬配", "硬凑", "强贴", "放水",
    "钻空子", "堵漏", "动线", "抹字", "喧宾夺主", "防作弊",
    "高严重度", "背靠背贴图", "门禁",
    "环境肌理", "背景形态", "主题配色", "语义化容器", "文体克制",
    "套壳模板", "套壳图", "落盘", "防假机制", "口袋必问",
    "留证", "反审", "缺件", "元级", "图型", "建档", "归口",
    "反测", "盲视", "真隔离", "纯度强度", "留痕", "单归", "扫读标识",
    "兜底", "底座", "基座", "护栏", "打造", "落地",
)

RE_YEAR = re.compile(r"(?<!\d)20[1-3]\d(?!\d)")
RE_PRIVATE_PATH = re.compile(
    r"(?:[A-Za-z]:\\Users\\|/Users/[A-Za-z0-9_.-]+/|/home/[A-Za-z0-9_.-]+/|\.agents[/\\]skills[/\\])",
    re.I,
)
RE_CJK = re.compile(r"[\u4e00-\u9fff]")
RE_CJK_SLASH = re.compile(r"[\u4e00-\u9fff]\s*/\s*[\u4e00-\u9fff]")
RE_CORNER_BRACKET = re.compile(r"[「」『』]")
RE_CJK_MIDDOT = re.compile(r"[\u4e00-\u9fff]·[\u4e00-\u9fff]")
RE_HALF_PUNCT = re.compile(r"[\u4e00-\u9fff][,;!?]|[;,!?][\u4e00-\u9fff]")
RE_HALF_PAREN = re.compile(r"[\u4e00-\u9fff]\(|\)[\u4e00-\u9fff]")
RE_REL_LINK = re.compile(r"\[[^\]]*\]\((\.{1,2}/[^)#\s]+)")
RE_SCRIPT_REF = re.compile(r"`?(?:scripts/)?([a-zA-Z0-9_]+\.py)`?")
RE_FUNC_CALL = re.compile(r"`([a-z][a-z0-9_]{2,})\([^`]*\)`")
RE_SUSPICIOUS_TOL = re.compile(
    r"(?:[<>]=?[^#\n]*?(?:-\s*0\.0\d+|\+\s*0\.0\d+)|"
    r"(?:min_|max_|floor|ceil|limit|threshold|grace|tol)[a-zA-Z0-9_]*\s*[-+]\s*0\.0\d+|"
    r"\b(?:ascii_" r"lowercase|ascii_" r"letters|abcdefghij" r"klmnopqrstuvwxyz)\b)"
)


def _iter_skill_files(root: pathlib.Path) -> List[pathlib.Path]:
    files: List[pathlib.Path] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if any(part in {".git", "__pycache__", ".venv", "venv"} for part in p.parts):
            continue
        files.append(p)
    return files


def _collect_defined_python_symbols(scripts_dir: pathlib.Path) -> Tuple[Set[str], Set[str], List[str]]:
    py_names: Set[str] = set()
    func_names: Set[str] = set()
    errors: List[str] = []
    if not scripts_dir.exists():
        return py_names, func_names, errors
    for py_file in sorted(scripts_dir.glob("*.py")):
        py_names.add(py_file.name)
        try:
            tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        except SyntaxError as exc:
            errors.append(f"[PY_SYNTAX] {py_file.name}:{exc.lineno} -> {exc.msg}")
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                func_names.add(node.name)
    return py_names, func_names, errors


def _detect_lang(md_files: List[pathlib.Path], explicit: str) -> str:
    if explicit in {"zh", "en"}:
        return explicit
    cjk_count = 0
    latin_count = 0
    for f in md_files:
        txt = f.read_text(encoding="utf-8", errors="ignore")
        cjk_count += len(RE_CJK.findall(txt))
        latin_count += len(re.findall(r"[A-Za-z]", txt))
    return "zh" if cjk_count >= latin_count * 0.15 else "en"


def _strip_frontmatter_end(rel: str, lines: List[str]) -> int:
    if rel == "SKILL.md" and lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                return idx + 1
    return 0


def audit_skill(root: pathlib.Path, lang: str = "auto") -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    all_files = _iter_skill_files(root)
    md_files = [p for p in all_files if p.suffix.lower() == ".md"]
    tpl_files = [p for p in all_files if p.suffix.lower() in TEMPLATE_EXTS]
    py_files = [p for p in all_files if p.suffix.lower() == ".py"]

    effective_lang = _detect_lang(md_files, lang)
    scripts_dir = root / "scripts"
    defined_py, defined_funcs, syntax_errs = _collect_defined_python_symbols(scripts_dir)
    errors.extend(syntax_errs)

    # 1. Audit all Markdown documents
    for md in md_files:
        rel = str(md.relative_to(root))
        lines = md.read_text(encoding="utf-8").splitlines()
        fm_end = _strip_frontmatter_end(rel, lines)
        year_exempt = md.name in YEAR_EXEMPT_NAMES
        in_code = False

        for idx, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code = not in_code
                continue

            if not year_exempt and RE_YEAR.search(line):
                errors.append(f"[YEAR] {rel}:{idx} -> {stripped}")
            if RE_PRIVATE_PATH.search(line):
                errors.append(f"[PRIVATE_PATH] {rel}:{idx} -> {stripped}")

            if in_code or idx <= fm_end:
                continue

            # Relative links must resolve
            for m in RE_REL_LINK.finditer(line):
                target = (md.parent / m.group(1)).resolve()
                if not target.exists():
                    errors.append(f"[BROKEN_LINK] {rel}:{idx} -> {m.group(1)}")

            # Script & function references (only when the skill ships scripts/)
            if defined_py:
                for m in RE_SCRIPT_REF.finditer(line):
                    ref_py = m.group(1)
                    if "scripts/" in m.group(0) and ref_py not in defined_py:
                        errors.append(f"[MISSING_SCRIPT] {rel}:{idx} -> {ref_py}")
                for m in RE_FUNC_CALL.finditer(line):
                    fn = m.group(1)
                    if fn not in defined_funcs and fn not in {"main", "print", "len", "str"}:
                        warnings.append(f"[UNVERIFIED_FUNC] {rel}:{idx} -> {fn}() not found in scripts/*.py")

            # Strip inline code, links, and URLs before prose punctuation checks
            prose = re.sub(r"`[^`]*`", "", line)
            prose = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", prose)
            prose = re.sub(r"https?://\S+", "", prose)

            if effective_lang == "zh":
                for term in ZH_BANNED_TERMS:
                    if term in prose:
                        errors.append(f"[BANNED_TERM] {rel}:{idx} '{term}' -> {stripped}")
                if RE_CJK_SLASH.search(prose):
                    errors.append(f"[CJK_SLASH] {rel}:{idx} -> {stripped}")
                if RE_CORNER_BRACKET.search(prose):
                    errors.append(f"[CORNER_BRACKET] {rel}:{idx} -> {stripped}")
                if RE_CJK_MIDDOT.search(prose):
                    errors.append(f"[CJK_MIDDOT] {rel}:{idx} -> {stripped}")
                if RE_HALF_PUNCT.search(prose):
                    errors.append(f"[HALF_PUNCT] {rel}:{idx} -> {stripped}")
                if RE_HALF_PAREN.search(prose):
                    errors.append(f"[HALF_PAREN] {rel}:{idx} -> {stripped}")
                if (
                    not year_exempt
                    and not stripped.startswith("|")
                    and len(prose.strip()) > 450
                ):
                    warnings.append(
                        f"[LONG_BULLET] {rel}:{idx} ({len(prose.strip())} chars > 450) -> consider splitting for clarity"
                    )

    # 2. Audit ALL template/style files (never skipped)
    for tpl in tpl_files:
        rel = str(tpl.relative_to(root))
        lines = tpl.read_text(encoding="utf-8", errors="ignore").splitlines()
        for idx, line in enumerate(lines, 1):
            if RE_YEAR.search(line):
                errors.append(f"[TEMPLATE_YEAR] {rel}:{idx} -> {line.strip()}")
            if RE_PRIVATE_PATH.search(line):
                errors.append(f"[TEMPLATE_PRIVATE_PATH] {rel}:{idx} -> {line.strip()}")

    # 3. Audit ALL Python scripts (years, private paths, suspicious tolerances/exemptions)
    self_resolved = pathlib.Path(__file__).resolve()
    for py in py_files:
        rel = str(py.relative_to(root))
        is_self = py.resolve() == self_resolved
        text = py.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        for idx, line in enumerate(lines, 1):
            if RE_YEAR.search(line):
                errors.append(f"[SCRIPT_YEAR] {rel}:{idx} -> {line.strip()}")
            if RE_PRIVATE_PATH.search(line):
                errors.append(f"[SCRIPT_PRIVATE_PATH] {rel}:{idx} -> {line.strip()}")
            if RE_SUSPICIOUS_TOL.search(line):
                warnings.append(
                    f"[EXEMPTION_REVIEW] {rel}:{idx} suspicious tolerance/alphabet exemption -> {line.strip()}"
                )
        # Child skill's own audit_skill_purity.py must not weaken parent checks
        if not is_self and py.name == "audit_skill_purity.py":
            has_tpl_scan = any(tok in text for tok in (".tex", ".cls", ".sty", "TEMPLATE_EXTS"))
            has_py_text_scan = (
                (".py" in text)
                and any(tok in text for tok in ("SCRIPT_YEAR", "RE_YEAR", "20[1-3]", "PRIVATE_PATH", "Users"))
                and any(tok in text for tok in ("read_text", "splitlines"))
            )
            has_tol_scan = any(
                tok in text for tok in ("EXEMPTION_REVIEW", "SUSPICIOUS_TOL", "ascii_" "lowercase", "0.0")
            )
            if not has_tpl_scan:
                errors.append(
                    f"[WEAK_CHILD_AUDITOR] {rel} does not scan template files (.tex/.cls/.sty) like parent auditor"
                )
            if not has_py_text_scan:
                errors.append(
                    f"[WEAK_CHILD_AUDITOR] {rel} does not scan scripts/*.py source text for years/private paths"
                )
            if not has_tol_scan:
                errors.append(
                    f"[WEAK_CHILD_AUDITOR] {rel} does not check scripts/*.py for suspicious tolerances/exemptions"
                )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit a writing Agent Skill for purity, template coverage, links, and script consistency."
    )
    parser.add_argument(
        "skill_dir",
        nargs="?",
        default=str(pathlib.Path(__file__).resolve().parent.parent),
        help="Path to the skill directory (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--lang",
        choices=["auto", "zh", "en"],
        default="auto",
        help="Language mode for prose punctuation checks (default: auto).",
    )
    args = parser.parse_args()

    root = pathlib.Path(args.skill_dir).resolve()
    if not (root / "SKILL.md").exists():
        print(f"ERROR: SKILL.md not found in {root}", file=sys.stderr)
        return 2

    errors, warnings = audit_skill(root, lang=args.lang)
    print(f"Audited skill: {root}")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for err in errors:
        print("  ERROR:", err)
    for warn in warnings:
        print("  WARN: ", warn)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
