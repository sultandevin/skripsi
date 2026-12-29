#!/usr/bin/env python3
"""Report-only style, spelling, terminology, and structure audit for the thesis.

Always exits 0 (report-only). Audits ``content/skripsi/main.tex`` and
``content/skripsi/chapters/*.tex`` for:
  1. Unresolved placeholders (TODO, TBD, FIXME, menyusul, XXX)
  2. Common Indonesian academic translationese and non-standard spellings
  3. Unitalicized English technical terms outside LaTeX commands/math/code
  4. Double spaces (outside leading indentation) and trailing whitespace
  5. Heading capitalization and section/subsection structure summary
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THESIS_DIR = ROOT / "content" / "skripsi"


def discover_files() -> list[Path]:
    files: list[Path] = []
    main_tex = THESIS_DIR / "main.tex"
    if main_tex.exists():
        files.append(main_tex)
    chapters_dir = THESIS_DIR / "chapters"
    if chapters_dir.is_dir():
        files.extend(sorted(chapters_dir.glob("*.tex")))
    return files


PLACEHOLDERS: list[tuple[str, re.Pattern[str]]] = [
    ("TODO", re.compile(r"\bTODO\b")),
    ("TBD", re.compile(r"\bTBD\b")),
    ("FIXME", re.compile(r"\bFIXME\b")),
    ("XXX", re.compile(r"\bXXX\b")),
    ("menyusul", re.compile(r"\bmenyusul\b", re.IGNORECASE)),
]

TRANSLATIONESE_AND_SPELLING: list[tuple[str, re.Pattern[str]]] = [
    ("dimana / di mana (hindari sebagai kata hubung)", re.compile(r"\bdi\s*mana\b", re.IGNORECASE)),
    ("yang mana", re.compile(r"\byang\s+mana\b", re.IGNORECASE)),
    ("analisa -> analisis", re.compile(r"\banalisa\b", re.IGNORECASE)),
    ("resiko -> risiko", re.compile(r"\bresiko\b", re.IGNORECASE)),
    ("sistim -> sistem", re.compile(r"\bsistim\b", re.IGNORECASE)),
    ("aktifitas -> aktivitas", re.compile(r"\baktifitas\b", re.IGNORECASE)),
    ("praktek/prakteck -> praktik", re.compile(r"\bprakte[ck]\b", re.IGNORECASE)),
    ("metoda -> metode", re.compile(r"\bmetoda\b", re.IGNORECASE)),
    ("dikarenakan -> karena", re.compile(r"\bdikarenakan\b", re.IGNORECASE)),
    ("sehingga di awal kalimat", re.compile(r"(?:^|[.!?]\s+)Sehingga\b")),
    ("dapat dilihat bahwa", re.compile(r"\bdapat\s+dilihat\s+bahwa\b", re.IGNORECASE)),
    ("memiliki kemampuan", re.compile(r"\bmemiliki\s+kemampuan\b", re.IGNORECASE)),
    (
        "melakukan pengujian/pengukuran/pengecekan",
        re.compile(r"\bmelakukan\s+(?:pengujian|pengukuran|pengecekan)\b", re.IGNORECASE),
    ),
    ("singkatan Latin (e.g./i.e./etc.)", re.compile(r"\b(?:e\.g\.|i\.e\.|etc\.)")),
    ("em-dash (—) dalam prosa", re.compile(r"—")),
]

ENGLISH_TERMS: list[str] = [
    "trace",
    "span",
    "timestamp",
    "offline",
    "runtime",
    "multitrace",
    "oracle",
    "seed",
    "benchmark",
    "overhead",
]
ENGLISH_TERM_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (term, re.compile(rf"(?<![A-Za-z0-9-]){re.escape(term)}s?(?![A-Za-z0-9-])", re.IGNORECASE))
    for term in ENGLISH_TERMS
]

SKIP_ENVIRONMENTS = ("lstlisting", "verbatim", "tikzpicture", "equation", "align", "tabular")
SKIP_COMMANDS_WITH_ARG = re.compile(
    r"\\(?:ist|textit|emph|kode|texttt|url|path|seqsplit|cite[a-z]*|label|ref|eqref|"
    r"autoref|pageref|input|include|includegraphics|bibliography|bibliographystyle|"
    r"titleeng|hypersetup|lstset|lstdefinelanguage|usepackage|documentclass|"
    r"graphicspath|newcommand|renewcommand|patchcmd|addcontentsline|pgfplotsset)"
    r"(?:\[[^\]]*\])?"
)
INLINE_MATH = re.compile(r"\$[^$]*\$")
DOUBLE_SPACE = re.compile(r"(?<=\S) {2,}(?=\S)")
HEADING_RE = re.compile(r"\\(chapter|section|subsection|subsubsection)\*?(?:\[[^\]]*\])?\{")


def strip_comment(line: str) -> str:
    """Remove unescaped LaTeX comments starting with %."""
    i = 0
    while i < len(line):
        if line[i] == "%":
            backslashes = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                backslashes += 1
                j -= 1
            if backslashes % 2 == 0:
                return line[:i]
        i += 1
    return line


def extract_braced(text: str, open_brace_idx: int) -> tuple[str, int]:
    """Return (inner_text, close_brace_idx) for balanced braces starting at open_brace_idx."""
    depth = 0
    for idx in range(open_brace_idx, len(text)):
        ch = text[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[open_brace_idx + 1 : idx], idx
    return text[open_brace_idx + 1 :], len(text) - 1


def strip_commands_and_math(line: str) -> str:
    """Strip inline math and LaTeX commands whose arguments are italicized, code, or metadata."""
    cleaned = INLINE_MATH.sub(" ", line)
    changed = True
    while changed:
        changed = False
        match = SKIP_COMMANDS_WITH_ARG.search(cleaned)
        if not match:
            break
        end = match.end()
        # Consume one or more braced arguments following the command.
        while end < len(cleaned) and cleaned[end] == "{":
            _, close_idx = extract_braced(cleaned, end)
            end = close_idx + 1
        cleaned = cleaned[: match.start()] + " " + cleaned[end:]
        changed = True
    # Strip remaining bare control sequences (e.g. \textbf, \item) while keeping their prose arguments.
    cleaned = re.sub(r"\\[A-Za-z@]+\*?", " ", cleaned)
    return cleaned


def iter_active_lines(path: Path) -> Iterator[tuple[int, str, bool]]:
    """Yield (line_number, raw_line, in_english_block) skipping code/diagram/math environments."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as err:
        print(f"WARN: cannot read {path}: {err}", file=sys.stderr)
        return

    skip_env_stack: list[str] = []
    in_english = False

    for lineno, raw_line in enumerate(text.splitlines(), 1):
        code_line = strip_comment(raw_line)

        if r"\abstracteng" in code_line:
            in_english = True
        if r"\endabstracteng" in code_line:
            in_english = False
            continue

        entered_skip = False
        for env in SKIP_ENVIRONMENTS:
            if f"\\begin{{{env}}}" in code_line:
                skip_env_stack.append(env)
                entered_skip = True
        if entered_skip:
            continue

        if skip_env_stack:
            for env in list(skip_env_stack):
                if f"\\end{{{env}}}" in code_line:
                    skip_env_stack.remove(env)
            continue

        yield lineno, raw_line, in_english


def audit_file(path: Path) -> dict[str, list[tuple[int, str, str]]]:
    findings: dict[str, list[tuple[int, str, str]]] = defaultdict(list)

    for lineno, raw_line, in_english in iter_active_lines(path):
        # Whitespace checks on raw line (before stripping comments/trailing spaces)
        if raw_line.endswith(" ") or raw_line.endswith("\t"):
            findings["trailing_whitespace"].append((lineno, "trailing whitespace", raw_line.rstrip()))

        code_line = strip_comment(raw_line)
        if DOUBLE_SPACE.search(code_line):
            findings["double_space"].append((lineno, "double space", code_line.strip()))

        # Placeholders (checked in active TeX content, including English abstract)
        for label, pattern in PLACEHOLDERS:
            if pattern.search(code_line):
                findings["placeholders"].append((lineno, label, code_line.strip()))

        if in_english:
            continue

        prose = strip_commands_and_math(code_line)
        if not prose.strip():
            continue

        # Translationese and Indonesian spelling checks
        for label, pattern in TRANSLATIONESE_AND_SPELLING:
            if pattern.search(prose):
                findings["translationese"].append((lineno, label, code_line.strip()))

        # Unitalicized English technical terms in Indonesian prose
        for term, pattern in ENGLISH_TERM_PATTERNS:
            if pattern.search(prose):
                findings["unitalicized_terms"].append((lineno, term, code_line.strip()))

    return findings


def analyze_headings(files: list[Path]) -> tuple[list[tuple[str, int, str, str]], list[str], list[str]]:
    headings: list[tuple[str, int, str, str]] = []
    cap_warnings: list[str] = []
    orphan_warnings: list[str] = []

    current_section: tuple[str, int, str] | None = None
    subsection_count = 0

    def flush_section() -> None:
        if current_section is not None and subsection_count == 1:
            rel, ln, title = current_section
            orphan_warnings.append(f"{rel}:{ln}: section '{title}' has only 1 subsection")

    for path in files:
        rel = str(path.relative_to(ROOT))
        for lineno, raw_line, _ in iter_active_lines(path):
            code_line = strip_comment(raw_line)
            for match in HEADING_RE.finditer(code_line):
                level = match.group(1)
                title_raw, _ = extract_braced(code_line, match.end() - 1)
                title_plain = re.sub(r"\\[A-Za-z@]+\*?\{([^{}]*)\}", r"\1", title_raw).strip()
                headings.append((rel, lineno, level, title_plain))

                if level == "chapter":
                    flush_section()
                    current_section = None
                    subsection_count = 0
                elif level == "section":
                    flush_section()
                    current_section = (rel, lineno, title_plain)
                    subsection_count = 0
                elif level == "subsection":
                    subsection_count += 1

                # Heading capitalization checks
                letters = re.findall(r"[A-Za-z]+", title_plain)
                if level == "chapter" and title_plain != title_plain.upper():
                    cap_warnings.append(f"{rel}:{lineno}: chapter heading not ALL CAPS: '{title_plain}'")
                elif level != "chapter" and letters:
                    if title_plain[0].islower():
                        cap_warnings.append(f"{rel}:{lineno}: {level} starts lowercase: '{title_plain}'")
                    elif len(letters) > 1 and title_plain == title_plain.upper():
                        cap_warnings.append(f"{rel}:{lineno}: {level} is ALL CAPS: '{title_plain}'")

    flush_section()
    return headings, cap_warnings, orphan_warnings


def print_section(title: str, items: list[tuple[str, int, str, str]], max_items: int = 40) -> None:
    print(f"\n=== {title} ({len(items)}) ===")
    if not items:
        print("  (none)")
        return
    for rel, lineno, label, snippet in items[:max_items]:
        short = snippet if len(snippet) <= 95 else snippet[:92] + "..."
        print(f"  {rel}:{lineno} [{label}] {short}")
    if len(items) > max_items:
        print(f"  ... and {len(items) - max_items} more")


def main() -> int:
    files = discover_files()
    if not files:
        print(f"No thesis files found under {THESIS_DIR}")
        return 0

    all_findings: dict[str, list[tuple[str, int, str, str]]] = defaultdict(list)
    for path in files:
        rel = str(path.relative_to(ROOT))
        per_file = audit_file(path)
        for category, entries in per_file.items():
            for lineno, label, snippet in entries:
                all_findings[category].append((rel, lineno, label, snippet))

    headings, cap_warnings, orphan_warnings = analyze_headings(files)

    print(f"Thesis Style Audit (report-only) — {len(files)} file(s) scanned")
    print("Files: " + ", ".join(str(p.relative_to(ROOT)) for p in files))

    print_section("Unresolved Placeholders", all_findings["placeholders"])
    print_section("Translationese & Non-Standard Indonesian Spelling", all_findings["translationese"])
    print_section("Unitalicized English Technical Terms", all_findings["unitalicized_terms"])
    print_section("Double Spaces", all_findings["double_space"])
    print_section("Trailing Whitespace", all_findings["trailing_whitespace"])

    counts = defaultdict(int)
    for _, _, level, _ in headings:
        counts[level] += 1
    print(
        f"\n=== Heading & Section Structure Summary "
        f"(chapters={counts['chapter']}, sections={counts['section']}, "
        f"subsections={counts['subsection']}, subsubsections={counts['subsubsection']}) ==="
    )
    for warning in cap_warnings:
        print(f"  [capitalization] {warning}")
    for warning in orphan_warnings:
        print(f"  [orphan-subsection] {warning}")
    if not cap_warnings and not orphan_warnings:
        print("  (no capitalization or orphan-subsection warnings)")

    print("\nSummary counts:")
    print(f"  placeholders       : {len(all_findings['placeholders'])}")
    print(f"  translationese     : {len(all_findings['translationese'])}")
    print(f"  unitalicized_terms : {len(all_findings['unitalicized_terms'])}")
    print(f"  double_space       : {len(all_findings['double_space'])}")
    print(f"  trailing_whitespace: {len(all_findings['trailing_whitespace'])}")
    print(f"  heading_warnings   : {len(cap_warnings) + len(orphan_warnings)}")

    # Report-only: always exit 0.
    return 0


if __name__ == "__main__":
    sys.exit(main())
