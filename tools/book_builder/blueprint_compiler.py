"""
plasTeX + leanblueprint + Graphviz HTML5 Blueprint compiler (`tools/book_builder/blueprint_compiler.py`).
"""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from .catalog import DOCS_ROOT, BookVolume
from .latex_normalizer import expand_inputs, prepare_blueprint_latex
from .lean_index import patch_lean_urls_in_html


def build_volume_blueprint(
    book: BookVolume,
    lean_index: dict[str, str],
    gls_map: dict[str, str],
    env: dict[str, str],
) -> None:
    """Compile interactive HTML5 Lean 4 Blueprint and Graphviz dependency graph for `book`."""
    out_dir = DOCS_ROOT / book.blueprint_id
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    raw_tex = expand_inputs(book.chapter_dir)
    blueprint_body = prepare_blueprint_latex(raw_tex, lean_index, gls_map)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        tmp_out = tmp / "out"
        cfg_text = (
            "[general]\n"
            "renderer=HTML5\n"
            "copy-theme-extras=yes\n"
            "plugins=plastexdepgraph plastexshowmore leanblueprint\n\n"
            "[document]\n"
            "toc-depth=2\n"
            "toc-non-files=True\n\n"
            "[files]\n"
            "directory=out\n"
            "split-level=1\n\n"
            "[html5]\n"
            "localtoc-level=2\n"
            "mathjax-dollars=False\n"
        )
        (tmp / "plastex.cfg").write_text(cfg_text, encoding="utf-8")

        web_tex = (
            "\\documentclass{book}\n"
            "\\usepackage{amssymb, amsthm, amsmath}\n"
            "\\usepackage{booktabs}\n"
            "\\usepackage{hyperref}\n"
            "\\usepackage{cleveref}\n"
            "\\usepackage[showmore, dep_graph]{blueprint}\n\n"
            "\\newtheorem{theorem}{Теорема}[chapter]\n"
            "\\newtheorem{lemma}[theorem]{Лемма}\n"
            "\\newtheorem{proposition}[theorem]{Предложение}\n"
            "\\newtheorem{corollary}[theorem]{Следствие}\n"
            "\\theoremstyle{definition}\n"
            "\\newtheorem{definition}[theorem]{Определение}\n"
            "\\newtheorem{remark}[theorem]{Замечание}\n\n"
            "\\providecommand{\\texorpdfstring}[2]{#1}\n"
            "\\providecommand{\\markboth}[2]{}\n\n"
            "\\home{https://ai-guiders.github.io/discrete-quantum-mechanics/ru/}\n"
            "\\github{https://github.com/AI-Guiders/dqm-lean}\n"
            "\\dochome{https://github.com/AI-Guiders/dqm-lean/blob/main}\n\n"
            f"\\title{{{book.title_ru}}}\n"
            "\\author{Д. А. Каратаев · AI-Guiders}\n\n"
            "\\begin{document}\n"
            "\\maketitle\n"
            + blueprint_body
            + "\n\\end{document}\n"
        )
        (tmp / "web.tex").write_text(web_tex, encoding="utf-8")

        subprocess.run(
            [
                sys.executable,
                "-c",
                "import sys; from plasTeX.client import main; main(sys.argv[1:])",
                "-c",
                "plastex.cfg",
                "web.tex",
            ],
            cwd=str(tmp),
            env=env,
            check=True,
        )
        if out_dir.exists():
            shutil.rmtree(out_dir)
        shutil.copytree(tmp_out, out_dir)

    patch_lean_urls_in_html(out_dir, lean_index)
    print(f"Built Lean 4 Blueprint: {book.blueprint_id} -> {out_dir}")
