"""
Automatic MkDocs navigation and i18n translation generator (`tools/book_builder/mkdocs_sync.py`).

Scans `docs/ru/` and `docs/en/` (including standalone validation cards, 5 Core Books,
11 Scientific Papers, and 8 Making-Of volumes), extracts H1 titles (`# Title {#anchor}`),
and writes `mkdocs.yml` automatically without manual editing.
"""

from __future__ import annotations

import re
from pathlib import Path

from book_builder.catalog import DOCS_ROOT, REPO_ROOT

CORE_BOOK_SPECS: tuple[tuple[str, str, str, bool], ...] = (
    (
        "books/book1-monograph",
        "Book I. Discrete Quantum Mechanics in a Nutshell: Fields not included (Monograph)",
        "Книга I. Монография",
        False,
    ),
    (
        "books/book2-laboratory",
        "Book II. Laboratory & Simulation Manual",
        "Книга II. Практикум",
        True,
    ),
    (
        "books/book3-engineering",
        "Book III. Engineering & Applied Design Handbook",
        "Книга III. Инженерия",
        True,
    ),
    (
        "books/book4-course",
        "Book IV. Unified Natural Sciences Course",
        "Книга IV. Курс",
        True,
    ),
    (
        "books/book5-mathematics",
        "Book V. Projective Manifold Mathematics",
        "Книга V. Математика",
        True,
    ),
)

MAKING_OF_SPECS: tuple[tuple[str, str, str], ...] = (
    (
        "making-of/vol1-construction",
        "Vol 1. Construction (Quantum Ladder, Law g & SI Closure)",
        "Том 1. Построение (лестница квантов, закон g и SI-замыкание)",
    ),
    (
        "making-of/vol2-floors",
        "Vol 2. Floors Upward (Floors 0–2 & Critical Experiments)",
        "Том 2. Этажи вверх (этажи 0–2 и критические эксперименты)",
    ),
    (
        "making-of/vol3-cosmology",
        "Vol 3. Cosmology & Observable Macro-World (IV=263)",
        "Том 3. Космология и наблюдаемый макромир (IV=263)",
    ),
    (
        "making-of/vol4-observer",
        "Vol 4. Observer & Living Scales of Perception",
        "Том 4. Наблюдатель и живые масштабы восприятия",
    ),
    (
        "making-of/vol5-chemistry",
        "Vol 5. Chemistry, Periodic Table & Catalysis",
        "Том 5. Химия, периодическая система и катализ",
    ),
    (
        "making-of/vol6-biology",
        "Vol 6. Biology, DNA Genetic Code & Ontogenesis",
        "Том 6. Биология, генетический код ДНК и онтогенез",
    ),
    (
        "making-of/vol7-compute",
        "Vol 7. Computational Architecture & Reversible Registers",
        "Том 7. Вычислительная архитектура и обратимые регистры",
    ),
    (
        "making-of/vol8-applied",
        "Vol 8. Applied Cuboctahedral Mechanics & Phase Technologies",
        "Том 8. Прикладная механика кубооктаэдра и фазовые технологии",
    ),
)

PAPER_SPECS: tuple[tuple[str, str, str], ...] = (
    (
        "papers/p01-foundations-maxwell-fine-structure.md",
        "1. Foundations of DQM: Dimension d=3, Verlet on Z_512, Born Rule & Fine-Structure Constant",
        "1. Основания ДКМ: Единственность d=3, динамика Верле на Z_512, правило Борна и α⁻¹",
    ),
    (
        "papers/p02-gravity-halo-nuclear-collapse.md",
        "2. Refractive Gravity, Vacuum Holonomy Halo (16/3), Nuclear Shells & 587x Barrier Collapse",
        "2. Рефракционная гравитация, гало вакуумной голономии (16/3), ядерные оболочки и 587-кратный коллапс барьера",
    ),
    (
        "papers/p03-model-theoretic-limit-godel-arbitration.md",
        "3. Malcev Two-Sorted Model-Theoretic Limit (M ≃ T) & Gödel–Lawvere Laboratory Arbitration",
        "3. Двусортный модельно-теоретический предел Мальцева (M ≃ T) и гёделевский лабораторный арбитраж",
    ),
    (
        "papers/p04-rotator-calculus-omnibus.md",
        "4. Projective Rotator Calculus over Q(i, √(d-1)): Division-Free C^∞ Tower & Stieltjes–Padé Resolvents",
        "4. Проективное исчисление ротатора над Q(i, √(d-1)): башня C^∞ без делений и резольвенты Стилтьеса–Паде",
    ),
    (
        "papers/p05-rotator-quadrature.md",
        "5. Exact Discrete Quadratures (Fresnel, Jacobi, Dirichlet, Parseval, Bessel) & O_2(d) Cubature",
        "5. Точные дискретные квадратуры (Френель, Якоби, Дирихле, Парсеваль, Бессель) и кубатура на O_2(d)",
    ),
    (
        "papers/p06-pillai-exponential-diophantine.md",
        "6. Pillai–Catalan Exponential Diophantine Equations & Isotropic Cone in SL_2(Z)",
        "6. Экспоненциальные диофантовы уравнения Пиллаи–Каталана и изотропный конус в SL_2(Z)",
    ),
    (
        "papers/p07-abc-planetary-differential-wronskian.md",
        "7. Three-Shaft Planetary Differentials A + B = C, Mason–Stothers Wronskian & Vandermonde Projectors",
        "7. Трёхшахтные планетарные дифференциалы A + B = C, вронскиан Мейсона–Стотерса и проекторы Вандермонда",
    ),
    (
        "papers/p08-collatz-natural-ring-wronskian.md",
        "8. Multi-Screw Planetary Cascades & Counter-Propagating Wave Superposition on P^1",
        "8. Алгебра многовинтовых планетарных каскадов и суперпозиция встречных волн на сфере Римана P^1",
    ),
    (
        "papers/p09-logic-cohomology-barriers.md",
        "9. Post Boolean Completeness, 3-SAT Reduction, Constructive de Rham Cohomology & Internal Solver Barriers",
        "9. Булева полнота Поста, редукция 3-SAT, конструктивные когомологии де Рама и барьеры решателей",
    ),
    (
        "papers/p10-electrical-engineering-and-silicon-hardware.md",
        "10. Phase-Relay Electrical Engineering on FCC Cuboctahedra & Landauer-Free Silicon ALU Architecture",
        "10. Теоретическая электротехника фазовой эстафеты на кубооктаэдрах и кремниевая архитектура без тепла Ландауэра",
    ),
    (
        "papers/p11-phonon-free-silicon-photovoltaics.md",
        "11. Phonon-Free Silicon Photovoltaics (441 nm → 2×882 nm < 1107 nm): Cleanroom Protocol & Diagnostic Matrix",
        "11. Бесфононная кремниевая фотовольтаика (441 нм → 2×882 нм < 1107 нм): протокол чистой комнаты и матрица диагностики",
    ),
)

FIXED_ROOT_PAGES: frozenset[str] = frozenset(
    {"index.md", "engineering.md", "mathematics.md", "physics.md"}
)


def _extract_h1(md_path: Path) -> str:
    if not md_path.exists():
        return md_path.stem
    for line in md_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^#\s+(.+?)(?:\s+\{#[^}]+\})?\s*$", line.strip())
        if m:
            title = m.group(1).strip()
            title = title.replace("\u00a0", " ")
            return title
    return md_path.stem


def _yaml_quote(s: str) -> str:
    escaped = s.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def _format_book1_chapter_label(ch_num: int, h1: str) -> str:
    if ch_num == 0:
        return h1
    if ch_num == 1:
        return f"Предисловие. {h1}" if not h1.startswith("Предисловие") else h1
    return f"Глава {ch_num - 1}. {h1}"


def _scan_volume_chapters(rel_dir: str, numbered: bool) -> list[tuple[str, str, str]]:
    """Return list of (rel_md_path, nav_key_en, nav_val_ru) for a volume."""
    ru_dir = DOCS_ROOT / "ru" / rel_dir
    en_dir = DOCS_ROOT / "en" / rel_dir
    items: list[tuple[str, str, str]] = []
    for ch_md in sorted(ru_dir.glob("ch*.md")):
        m = re.match(r"^ch(\d+)\.md$", ch_md.name)
        if not m:
            continue
        ch_idx = int(m.group(1))
        h1_ru = _extract_h1(ch_md)
        en_md = en_dir / ch_md.name
        h1_en = _extract_h1(en_md) if en_md.exists() else h1_ru
        if not numbered:
            label_ru = _format_book1_chapter_label(ch_idx, h1_ru)
            label_en = _format_book1_chapter_label(ch_idx, h1_en) if h1_en != h1_ru else label_ru
        else:
            label_ru = f"{ch_idx}. {h1_ru}"
            label_en = f"{ch_idx}. {h1_en}" if h1_en != h1_ru else label_ru
        items.append((f"{rel_dir}/{ch_md.name}", label_en, label_ru))
    if (ru_dir / "formulas.md").exists():
        items.append((f"{rel_dir}/formulas.md", "Formula Index", "Указатель формул"))
    return items


def _scan_validation_cards() -> list[tuple[str, str, str]]:
    """Auto-discover standalone `.md` validation cards in `docs/ru/` (excluding fixed root pages)."""
    ru_root = DOCS_ROOT / "ru"
    en_root = DOCS_ROOT / "en"
    cards: list[tuple[str, str, str]] = []
    for md_path in sorted(ru_root.glob("*.md")):
        if md_path.name in FIXED_ROOT_PAGES:
            continue
        en_path = en_root / md_path.name
        if not en_path.exists():
            en_path.write_text(md_path.read_text(encoding="utf-8"), encoding="utf-8")
        h1_ru = _extract_h1(md_path)
        h1_en = _extract_h1(en_path)
        nav_key = h1_en if h1_en != h1_ru else f"{h1_ru} ({md_path.stem})"
        cards.append((md_path.name, nav_key, h1_ru))
    return cards


def sync_mkdocs_yml(mkdocs_path: Path | None = None) -> None:
    """Regenerate `mkdocs.yml` navigation and `nav_translations` from `docs/`."""
    target = mkdocs_path or (REPO_ROOT / "mkdocs.yml")
    translations: dict[str, str] = {
        "Formula Index": "Указатель формул",
        "Overview & 5 Books": "Обзор и книги",
        "For Engineers, Shipbuilders & CAD": "Инженерам и САПР",
        "For Mathematicians & Lean 4": "Математикам и Lean 4",
        "For Physicists & Natural Science": "Физикам",
        "Validation Cards (5-Min Checks)": "Карточки проверки (5 мин)",
        "Scientific Papers (11 Papers)": "Статьи (11)",
        "Making-Of (8 Historical Volumes)": "Making-Of (8 томов)",
    }

    cards = _scan_validation_cards()
    for _, key_en, val_ru in cards:
        translations[key_en] = val_ru

    book_chapters: dict[str, list[tuple[str, str, str]]] = {}
    for rel_dir, title_en, title_ru, numbered in CORE_BOOK_SPECS:
        translations[title_en] = title_ru
        chapters = _scan_volume_chapters(rel_dir, numbered=numbered)
        book_chapters[rel_dir] = chapters
        for _, ch_en, ch_ru in chapters:
            translations[ch_en] = ch_ru

    making_chapters: dict[str, list[tuple[str, str, str]]] = {}
    for rel_dir, title_en, title_ru in MAKING_OF_SPECS:
        translations[title_en] = title_ru
        chapters = _scan_volume_chapters(rel_dir, numbered=True)
        making_chapters[rel_dir] = chapters
        for _, ch_en, ch_ru in chapters:
            translations[ch_en] = ch_ru

    for _, p_en, p_ru in PAPER_SPECS:
        translations[p_en] = p_ru

    lines: list[str] = [
        "site_name: Discrete Quantum Mechanics & Projective Manifold Mathematics",
        "site_url: https://ai-guiders.github.io/discrete-quantum-mechanics/",
        "site_description: Constructive 12-Ray Cuboctahedral Lattice Physics, Engineering CAD, and Lean 4 Verified Projective Manifold Mathematics",
        "repo_url: https://github.com/AI-Guiders/discrete-quantum-mechanics",
        "repo_name: AI-Guiders/discrete-quantum-mechanics",
        "",
        "theme:",
        "  name: material",
        "  features:",
        "    - navigation.tabs",
        "    - navigation.sections",
        "    - navigation.top",
        "    - search.suggest",
        "    - search.highlight",
        "    - content.code.copy",
        "  palette:",
        "    - scheme: slate",
        "      primary: indigo",
        "      accent: cyan",
        "      toggle:",
        "        icon: material/brightness-4",
        "        name: Switch to light mode",
        "    - scheme: default",
        "      primary: indigo",
        "      accent: cyan",
        "      toggle:",
        "        icon: material/brightness-7",
        "        name: Switch to dark mode",
        "",
        "plugins:",
        "  - search",
        "  - i18n:",
        "      docs_structure: folder",
        "      languages:",
        "        - locale: en",
        "          default: true",
        "          name: English",
        "          build: true",
        "        - locale: ru",
        "          name: Русский",
        "          build: true",
        "          site_name: Дискретная квантовая механика и проективная математика",
        "          nav_translations:",
    ]

    for k, v in translations.items():
        lines.append(f"            {_yaml_quote(k)}: {_yaml_quote(v)}")

    lines.extend(
        [
            "",
            "markdown_extensions:",
            "  - admonition",
            "  - attr_list",
            "  - pymdownx.details",
            "  - pymdownx.superfences",
            "  - pymdownx.arithmatex:",
            "      generic: true",
            "  - tables",
            "  - toc:",
            "      permalink: true",
            "",
            "extra_css:",
            "  - stylesheets/extra.css",
            "",
            "extra_javascript:",
            "  - javascripts/mathjax.js",
            "  - https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js",
            "",
            "nav:",
            "  - Overview & 5 Books: index.md",
            "  - For Engineers, Shipbuilders & CAD: engineering.md",
            "  - For Mathematicians & Lean 4: mathematics.md",
            "  - For Physicists & Natural Science: physics.md",
        ]
    )

    if cards:
        lines.append('  - "Validation Cards (5-Min Checks)":')
        for fname, key_en, _ in cards:
            lines.append(f"      - {_yaml_quote(key_en)}: {fname}")

    for rel_dir, title_en, _, _ in CORE_BOOK_SPECS:
        lines.append(f"  - {_yaml_quote(title_en)}:")
        for rel_md, ch_en, _ in book_chapters[rel_dir]:
            lines.append(f"      - {_yaml_quote(ch_en)}: {rel_md}")

    lines.append('  - "Scientific Papers (11 Papers)":')
    for rel_md, p_en, _ in PAPER_SPECS:
        lines.append(f"      - {_yaml_quote(p_en)}: {rel_md}")

    lines.append('  - "Making-Of (8 Historical Volumes)":')
    for rel_dir, title_en, _ in MAKING_OF_SPECS:
        lines.append(f"      - {_yaml_quote(title_en)}:")
        for rel_md, ch_en, _ in making_chapters[rel_dir]:
            lines.append(f"          - {_yaml_quote(ch_en)}: {rel_md}")

    lines.append("")
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"Synced mkdocs.yml: {len(cards)} validation card(s), {len(CORE_BOOK_SPECS)} core books, {len(MAKING_OF_SPECS)} making-of volumes.")
