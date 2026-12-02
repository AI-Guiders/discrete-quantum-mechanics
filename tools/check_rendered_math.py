#!/usr/bin/env python3
r"""
Rendered HTML Math & Prose Hygiene Gate (`tools/check_rendered_math.py`).

Audits the compiled MkDocs `site/` directory to guarantee that:
1. `[UNPARSED-DISPLAY-MATH]`: Zero raw `$$` blocks remain unparsed by `pymdownx.arithmatex`.
2. `[CORRUPTED-MATH-HTML]`: Zero `<div class="arithmatex">` or `<span class="arithmatex">` blocks
   contain Markdown-corrupted HTML tags (`<em>`, `<strong>`), unresolved `\GLS{` / `symb:`, or raw `\boldsymbol`.
3. `[RENDERED-CODE-LEAK]`: Zero long `snake_case` Lean theorem identifiers (`> 18` chars) or `.lean`
   file citations leak into rendered book/paper prose (`<code>...</code>`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCRIPT_STYLE_PRE_RE = re.compile(r"<(script|style|pre|code)\b[^>]*>[\s\S]*?</\1>", re.IGNORECASE)
ARITHMATEX_BLOCK_RE = re.compile(r'<(?P<tag>div|span)\s+class="arithmatex"[^>]*>(?P<body>[\s\S]*?)</(?P=tag)>')
INLINE_CODE_TAG_RE = re.compile(r"<code>([^<]+)</code>")


def check_html_file(path: Path, is_book_or_paper: bool) -> list[str]:
    issues: list[str] = []
    raw_html = path.read_text(encoding="utf-8")

    # 1. Check all arithmatex blocks for corrupted HTML or unresolved macros
    for m in ARITHMATEX_BLOCK_RE.finditer(raw_html):
        body = m.group("body")
        lineno = raw_html.count("\n", 0, m.start()) + 1
        if "<em" in body or "</em>" in body or "<strong" in body:
            snippet = re.sub(r"\s+", " ", body).strip()[:100]
            issues.append(
                f"{path}:{lineno}: [CORRUPTED-MATH-HTML] HTML tag leaked inside arithmatex formula: '{snippet}'"
            )
        if "\\boldsymbol" in body:
            snippet = re.sub(r"\s+", " ", body).strip()[:100]
            issues.append(
                f"{path}:{lineno}: [UNSUPPORTED-MATH-MACRO] '\\boldsymbol' found in rendered formula (use \\mathbf): '{snippet}'"
            )
        if "\\GLS{" in body or "symb:" in body:
            snippet = re.sub(r"\s+", " ", body).strip()[:100]
            issues.append(
                f"{path}:{lineno}: [UNRESOLVED-GLS-SYMBOL] Unresolved glossary symbol in rendered formula: '{snippet}'"
            )

    # 2. Strip script/style/pre/code and arithmatex blocks, then check for any raw unparsed $$
    stripped_html = SCRIPT_STYLE_PRE_RE.sub("", raw_html)
    stripped_html = ARITHMATEX_BLOCK_RE.sub("", stripped_html)
    for m in re.finditer(r"\$\$", stripped_html):
        lineno = stripped_html.count("\n", 0, m.start()) + 1
        context_snip = re.sub(r"\s+", " ", stripped_html[max(0, m.start() - 40) : m.end() + 60]).strip()
        issues.append(
            f"{path}:{lineno}: [UNPARSED-DISPLAY-MATH] Raw '$$' was not parsed by pymdownx.arithmatex: '{context_snip}'"
        )

    # 3. In books, making-of, and scientific papers, forbid long snake_case Lean identifiers and .lean files in <code>
    if is_book_or_paper:
        for m in INLINE_CODE_TAG_RE.finditer(raw_html):
            code_txt = m.group(1).strip()
            lineno = raw_html.count("\n", 0, m.start()) + 1
            if code_txt.endswith(".lean"):
                issues.append(
                    f"{path}:{lineno}: [RENDERED-LEAN-FILE-LEAK] Lean file '{code_txt}' cited in rendered prose."
                )
            elif (
                " " not in code_txt
                and "." not in code_txt
                and "/" not in code_txt
                and "_" in code_txt
                and len(code_txt) > 18
                and not code_txt.isupper()
            ):
                issues.append(
                    f"{path}:{lineno}: [RENDERED-CODE-LEAK] Long code identifier '{code_txt}' leaked into rendered prose."
                )

    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit compiled MkDocs site/ HTML for math and prose hygiene.")
    parser.add_argument("site_dir", nargs="?", default="site", help="Path to compiled MkDocs site directory")
    args = parser.parse_args(argv)

    site_root = Path(args.site_dir)
    if not site_root.exists():
        print(f"Error: site directory '{site_root}' does not exist.", file=sys.stderr)
        return 1

    html_files = [
        p
        for p in sorted(site_root.rglob("*.html"))
        if "blueprint-book" not in p.parts
    ]

    all_issues: list[str] = []
    for p in html_files:
        parts = set(p.parts)
        is_book_or_paper = bool(parts & {"books", "making-of", "papers"})
        all_issues.extend(check_html_file(p, is_book_or_paper=is_book_or_paper))

    if all_issues:
        for iss in all_issues[:50]:
            print(iss)
        if len(all_issues) > 50:
            print(f"... and {len(all_issues) - 50} more issue(s).")
        print(f"\n[RENDERED MATH & PROSE GATE FAILED] {len(all_issues)} issue(s) across {len(html_files)} HTML file(s).")
        return 1

    print(f"[RENDERED MATH & PROSE GATE PASSED] 0 issues across {len(html_files)} HTML file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
