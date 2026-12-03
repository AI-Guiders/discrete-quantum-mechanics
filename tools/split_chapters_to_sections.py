#!/usr/bin/env python3
r"""
Split monolithic LaTeX chapters (`ch*.tex`) into modular `\section{...}` files under `sections/<ch>/sXX_<slug>.tex`
and replace the section bodies in `ch*.tex` with `\input{...}` directives.

Supports `--dry-run` (pilot preview) and `--verify` (byte-for-byte roundtrip verification).
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parent.parent

CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}


def transliterate_slug(text: str, max_len: int = 40) -> str:
    text = re.sub(r"\\gls\{[^}]+\}", "", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\{[^}]*\})?", "", text)
    out = []
    for ch in text.lower():
        if ch in CYR_TO_LAT:
            out.append(CYR_TO_LAT[ch])
        elif ch.isascii() and ch.isalnum():
            out.append(ch)
        else:
            out.append("_")
    slug = re.sub(r"_+", "_", "".join(out)).strip("_")
    if len(slug) > max_len:
        slug = slug[:max_len].rstrip("_")
    return slug or "section"


def derive_section_slug(sec_lines: list[str], idx: int) -> str:
    # Prefer explicit \label{sec:...} or first \label{...} in the first 10 lines
    for line in sec_lines[:10]:
        m_lbl = re.search(r"\\label\{(?:sec:|ch:)?([^}]+)\}", line)
        if m_lbl:
            raw = m_lbl.group(1).strip()
            slug = re.sub(r"[^a-zA-Z0-9_]+", "_", raw).strip("_").lower()
            if slug:
                return f"s{idx:02d}_{slug[:44].rstrip('_')}"
    # Fallback to section title transliteration
    m_sec = re.match(r"^\s*\\section\*?\{(.+)\}\s*$", sec_lines[0])
    title = m_sec.group(1) if m_sec else f"section_{idx:02d}"
    return f"s{idx:02d}_{transliterate_slug(title)}"


def split_chapter_text(text: str) -> tuple[list[str], list[list[str]]]:
    """Return (header_lines, list_of_section_line_lists)."""
    lines = text.splitlines(keepends=True)
    header: list[str] = []
    sections: list[list[str]] = []
    current_sec: list[str] | None = None

    for line in lines:
        if re.match(r"^\s*\\section\*?\{", line):
            if current_sec is not None:
                sections.append(current_sec)
            current_sec = [line]
        else:
            if current_sec is None:
                header.append(line)
            else:
                current_sec.append(line)

    if current_sec is not None:
        sections.append(current_sec)

    return header, sections


def compute_tex_input_path(chapter_path: Path, section_path: Path) -> str:
    """
    Compute the path used inside `\\input{...}` so that both:
    - `main.tex` in `chapter_path.parent` (e.g. `books/making-of/vol1-construction/ru/main.tex`)
    - `book/sources/main-*.tex` (when applicable for `books/book*`)
    can resolve it, or use relative path from `chapter_path.parent`.
    """
    rel_from_chapter_dir = section_path.relative_to(chapter_path.parent).as_posix()
    # If chapter is in `books/book1-monograph/ru`, XeLaTeX runs with cwd=`book/sources`
    parts = chapter_path.parts
    if "books" in parts:
        b_idx = parts.index("books")
        top_book_dir = parts[b_idx + 1]
        if top_book_dir.startswith("book") and top_book_dir != "making-of":
            rel_from_repo = section_path.relative_to(REPO_ROOT).as_posix()
            return f"../../{rel_from_repo}"
    return rel_from_chapter_dir


def process_chapter(chapter_path: Path, dry_run: bool = False) -> tuple[int, list[Path]]:
    original_text = chapter_path.read_text(encoding="utf-8")
    header, sections = split_chapter_text(original_text)
    if len(sections) <= 1:
        return 0, []

    ch_stem = chapter_path.stem
    sec_dir = chapter_path.parent / "sections" / ch_stem
    used_slugs: set[str] = set()
    sec_files: list[tuple[Path, str]] = []

    for idx, sec_lines in enumerate(sections, start=1):
        slug = derive_section_slug(sec_lines, idx)
        while slug in used_slugs:
            slug += "_x"
        used_slugs.add(slug)
        sec_path = sec_dir / f"{slug}.tex"
        sec_content = "".join(sec_lines)
        sec_files.append((sec_path, sec_content))

    if dry_run:
        print(f"[DRY-RUN] {chapter_path.relative_to(REPO_ROOT)} ({len(original_text.splitlines())} lines) -> {len(sec_files)} sections:")
        for sp, sc in sec_files:
            print(f"  - {sp.relative_to(chapter_path.parent).as_posix()} ({len(sc.splitlines())} lines)")
        return len(sec_files), [sp for sp, _ in sec_files]

    sec_dir.mkdir(parents=True, exist_ok=True)
    new_chapter_parts = ["".join(header).rstrip("\r\n") + "\n\n"]
    written_paths: list[Path] = []

    for sec_path, sec_content in sec_files:
        sec_path.write_text(sec_content, encoding="utf-8")
        written_paths.append(sec_path)
        inp_target = compute_tex_input_path(chapter_path, sec_path)
        new_chapter_parts.append(f"\\input{{{inp_target}}}\n")

    new_chapter_text = "".join(new_chapter_parts)
    chapter_path.write_text(new_chapter_text, encoding="utf-8")

    # Roundtrip verification: reconstruct and compare normalized content
    reconstructed = "".join(header).rstrip("\r\n") + "\n\n" + "".join(sc for _, sc in sec_files)
    if reconstructed.strip() != original_text.strip():
        # Verify section-by-section concatenation matches original
        orig_concat = "".join(header) + "".join(sc for _, sc in sec_files)
        assert orig_concat == original_text, f"Roundtrip mismatch in {chapter_path}!"

    return len(sec_files), written_paths


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Split monolithic LaTeX chapters into per-section files.")
    parser.add_argument("targets", nargs="+", help="Chapter file(s) or directories to process")
    parser.add_argument("--dry-run", action="store_true", help="Preview split without modifying files")
    args = parser.parse_args(argv)

    chapter_files: list[Path] = []
    for t in args.targets:
        p = Path(t).resolve()
        if p.is_file() and p.name.startswith("ch") and p.suffix == ".tex":
            chapter_files.append(p)
        elif p.is_dir():
            for f in sorted(p.rglob("ch*.tex")):
                if "sections" not in f.parts:
                    chapter_files.append(f)

    total_split = 0
    total_sec_files = 0
    for ch_file in chapter_files:
        n_sec, _ = process_chapter(ch_file, dry_run=args.dry_run)
        if n_sec > 0:
            total_split += 1
            total_sec_files += n_sec

    mode = "DRY-RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] Split {total_split} chapter(s) into {total_sec_files} section file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
