#!/usr/bin/env python3
"""
CLI entrypoint for the modular Book & Lean 4 Blueprint Builder (`tools/book_builder/`).

Compiles PDF volumes (via XeLaTeX) and interactive Lean 4 Blueprints (via plasTeX + leanblueprint + Graphviz)
for Books I-V.
"""

from __future__ import annotations

import argparse
import os

from book_builder.blueprint_compiler import build_volume_blueprint
from book_builder.catalog import BOOKS, LEAN_ROOT
from book_builder.latex_normalizer import load_gls_map
from book_builder.lean_index import build_lean_decl_index, write_lean_links_tex
from book_builder.mkdocs_sync import sync_mkdocs_yml
from book_builder.pdf_compiler import build_volume_pdf


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build DQM PDF volumes and interactive Lean 4 Blueprints (Books I-V)."
    )
    parser.add_argument("--skip-pdf", action="store_true", help="Skip XeLaTeX PDF compilation")
    parser.add_argument("--skip-blueprint", action="store_true", help="Skip plasTeX Blueprint compilation")
    parser.add_argument("--force-pdf", action="store_true", help="Force PDF rebuild even if up-to-date")
    args = parser.parse_args(argv)

    env = os.environ.copy()
    extra_paths = [
        r"C:\Users\dkara\AppData\Local\Programs\MiKTeX\miktex\bin\x64",
        r"C:\Program Files (x86)\Graphviz\bin",
        r"C:\Users\dkara\AppData\Roaming\Python\Python312\Scripts",
    ]
    env["PATH"] = os.pathsep.join(extra_paths + [env.get("PATH", "")])

    lean_index = build_lean_decl_index()
    write_lean_links_tex(lean_index)
    gls_map = load_gls_map()
    print(
        f"Indexed {len(lean_index)} Lean 4 declarations & modules from {LEAN_ROOT} and {len(gls_map)} glossary symbols."
    )

    for book in BOOKS:
        if not args.skip_pdf:
            build_volume_pdf(book, env, force=args.force_pdf)
        if not args.skip_blueprint:
            build_volume_blueprint(book, lean_index, gls_map, env)

    sync_mkdocs_yml()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
