"""
Book metadata and repository paths (`tools/book_builder/catalog.py`).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
BOOKS_ROOT = REPO_ROOT / "books"
LEAN_ROOT = REPO_ROOT / "lean"
DOCS_ROOT = REPO_ROOT / "docs"


@dataclass(frozen=True)
class BookVolume:
    blueprint_id: str
    chapter_dir: str
    main_tex: str
    pdf_name: str
    title_ru: str
    title_en: str


BOOKS: tuple[BookVolume, ...] = (
    BookVolume(
        blueprint_id="blueprint-book1",
        chapter_dir="book1-monograph/ru",
        main_tex="main-monograph.tex",
        pdf_name="formal-foundations-monograph.pdf",
        title_ru="Книга I. Формальные основания ДКМ (Lean 4 Blueprint)",
        title_en="Book I. Formal Foundations Monograph (Lean 4 Blueprint)",
    ),
    BookVolume(
        blueprint_id="blueprint-book2",
        chapter_dir="book2-laboratory/ru",
        main_tex="main-laboratory.tex",
        pdf_name="dqm-laboratory-manual.pdf",
        title_ru="Книга II. Лабораторный практикум (Lean 4 Blueprint)",
        title_en="Book II. Laboratory Manual (Lean 4 Blueprint)",
    ),
    BookVolume(
        blueprint_id="blueprint-book3",
        chapter_dir="book3-engineering/ru",
        main_tex="main-engineering.tex",
        pdf_name="dqm-engineering-handbook.pdf",
        title_ru="Книга III. Инженерный справочник (Lean 4 Blueprint)",
        title_en="Book III. Engineering Handbook (Lean 4 Blueprint)",
    ),
    BookVolume(
        blueprint_id="blueprint-book4",
        chapter_dir="book4-course/ru",
        main_tex="main-course.tex",
        pdf_name="natural-sciences-course.pdf",
        title_ru="Книга IV. Курс единого естествознания (Lean 4 Blueprint)",
        title_en="Book IV. Unified Natural Sciences Course (Lean 4 Blueprint)",
    ),
    BookVolume(
        blueprint_id="blueprint-book5",
        chapter_dir="book5-mathematics/ru",
        main_tex="main-mathematics.tex",
        pdf_name="projective-manifold-mathematics.pdf",
        title_ru="Книга V. Математика проективного многообразия (Lean 4 Blueprint)",
        title_en="Book V. Projective Manifold Mathematics (Lean 4 Blueprint)",
    ),
)
