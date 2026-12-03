"""
Incremental XeLaTeX PDF compiler (`tools/book_builder/pdf_compiler.py`).
"""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess

from .catalog import BOOKS_ROOT, REPO_ROOT, BookVolume


def build_volume_pdf(book: BookVolume, env: dict[str, str], force: bool = False) -> None:
    """Compile the volume PDF via XeLaTeX (2 passes) if sources are newer than `book/out/pdf/<pdf>`."""
    xelatex_bin = shutil.which("xelatex", path=env.get("PATH"))
    if not xelatex_bin:
        print(f"Skipping PDF build for {book.pdf_name} (xelatex not found on PATH).")
        return

    src_dir = REPO_ROOT / "book" / "sources"
    work_dir = REPO_ROOT / "book" / "out" / "work"
    pdf_dir = REPO_ROOT / "book" / "out" / "pdf"
    work_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir.mkdir(parents=True, exist_ok=True)

    out_pdf = pdf_dir / book.pdf_name
    chapter_dir = BOOKS_ROOT / book.chapter_dir
    preamble_file = BOOKS_ROOT / "shared" / "preamble.tex"
    main_tex_file = src_dir / book.main_tex

    latest_src_mtime = max(
        [p.stat().st_mtime for p in chapter_dir.rglob("*.tex")]
        + [preamble_file.stat().st_mtime, main_tex_file.stat().st_mtime]
    )
    if (
        not force
        and out_pdf.exists()
        and out_pdf.stat().st_size > 10_000
        and out_pdf.stat().st_mtime >= latest_src_mtime
    ):
        print(f"PDF up-to-date: {out_pdf} ({out_pdf.stat().st_size} bytes)")
        return

    job_name = Path(book.pdf_name).stem + "__build"
    biber_bin = shutil.which("biber", path=env.get("PATH"))
    for pass_num in (1, 2):
        subprocess.run(
            [
                xelatex_bin,
                "-interaction=nonstopmode",
                "-halt-on-error",
                "-file-line-error",
                f"-jobname={job_name}",
                f"-output-directory={work_dir}",
                book.main_tex,
            ],
            cwd=str(src_dir),
            env=env,
            check=True,
            stdout=subprocess.DEVNULL,
        )
        if pass_num == 1 and biber_bin:
            subprocess.run(
                [biber_bin, f"--input-directory={work_dir}", f"--output-directory={work_dir}", job_name],
                cwd=str(src_dir),
                env=env,
                check=False,
                stdout=subprocess.DEVNULL,
            )
    built_pdf = work_dir / f"{job_name}.pdf"
    shutil.copy2(built_pdf, out_pdf)
    print(f"Built PDF: {out_pdf} ({out_pdf.stat().st_size} bytes)")
