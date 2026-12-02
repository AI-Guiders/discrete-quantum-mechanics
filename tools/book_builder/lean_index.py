"""
Lean 4 declaration indexer and HTML URL patcher (`tools/book_builder/lean_index.py`).
"""

from __future__ import annotations

import re
from pathlib import Path

from .catalog import LEAN_ROOT

GITHUB_LEAN_BASE = "https://github.com/AI-Guiders/dqm-lean/blob/main"


def build_lean_decl_index() -> dict[str, str]:
    """Map every theorem/def/abbrev/structure name and module filename in `lean/` to its exact GitHub URL."""
    index: dict[str, str] = {}
    if not LEAN_ROOT.exists():
        return index

    decl_pat = re.compile(r"^(?:theorem|def|abbrev|structure)\s+([a-zA-Z0-9_']+)")
    for p in sorted(LEAN_ROOT.rglob("*.lean")):
        if ".lake" in p.parts:
            continue
        rel = p.relative_to(LEAN_ROOT).as_posix()
        index[p.name] = f"{GITHUB_LEAN_BASE}/{rel}"
        index[p.stem] = f"{GITHUB_LEAN_BASE}/{rel}"
        for lineno, line in enumerate(p.read_text(encoding="utf-8").splitlines(), start=1):
            m = decl_pat.match(line.strip())
            if m:
                name = m.group(1)
                index[name] = f"{GITHUB_LEAN_BASE}/{rel}#L{lineno}"
    return index


def patch_lean_urls_in_html(out_dir: Path, lean_index: dict[str, str]) -> None:
    """
    Replace leanblueprint's default `<dochome>/find/#doc/<decl>` links in generated HTML
    with the exact GitHub source file and line number.
    """
    pat = re.compile(r"https://github\.com/AI-Guiders/dqm-lean/blob/main/find/#doc/([a-zA-Z0-9_'.]+)")

    def repl(m: re.Match) -> str:
        decl = m.group(1)
        if decl in lean_index:
            return lean_index[decl]
        short = decl.split(".")[-1]
        if short in lean_index:
            return lean_index[short]
        return GITHUB_LEAN_BASE

    for html_file in out_dir.rglob("*.html"):
        txt = html_file.read_text(encoding="utf-8")
        new_txt = pat.sub(repl, txt)
        if new_txt != txt:
            html_file.write_text(new_txt, encoding="utf-8", newline="\n")
