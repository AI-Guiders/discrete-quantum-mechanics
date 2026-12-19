"""Generate MkDocs portal pages under docs/{ru,en}/research/ from the OKF bundle in research/.

Single source of truth:
- Reads YAML frontmatter (depends_on, osn_kind, lean_ref, book_ref, hoare_pre/post, language)
- Validates DAG (checks missing links and cycles)
- Generates Prerequisites ("Предпосылки"), Dependents ("Следствия"), and Prev/Next navigation.
"""

from __future__ import annotations

import pathlib
import re
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
RESEARCH_ROOT = REPO_ROOT / "research"
DOCS_RU_RESEARCH = REPO_ROOT / "docs" / "ru" / "research"
DOCS_EN_RESEARCH = REPO_ROOT / "docs" / "en" / "research"

LEAN_GITHUB_BASE = "https://github.com/AI-Guiders/dqm-lean/blob/main/"
BOOK_GITHUB_BASE = "https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/"


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    meta = yaml.safe_load(text[4:end]) or {}
    body = text[end + 5 :].lstrip("\n")
    return meta, body


def strip_leading_h1(body: str) -> str:
    lines = body.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        while lines and not lines[0].strip():
            lines = lines[1:]
    return "\n".join(lines).strip()


def rel_link(from_rel: str, to_rel: str) -> str:
    from_dir = pathlib.PurePosixPath(from_rel).parent
    to_path = pathlib.PurePosixPath(to_rel)
    up = [".."] * (len(from_dir.parts) if str(from_dir) != "." else 0)
    return "/".join(up + list(to_path.parts))


def topo_sort_claims(claims: dict[str, dict]) -> list[str]:
    visited: set[str] = set()
    stack: set[str] = set()
    order: list[str] = []

    def dfs(node: str) -> None:
        if node in stack:
            raise ValueError(f"Cycle detected in depends_on at {node}")
        if node in visited:
            return
        stack.add(node)
        for dep in claims[node]["meta"].get("depends_on") or []:
            if dep in claims:
                dfs(dep)
        stack.remove(node)
        visited.add(node)
        order.append(node)

    for key in sorted(claims):
        dfs(key)
    return order


def build() -> None:
    concepts: dict[str, dict] = {}
    for md_path in sorted(RESEARCH_ROOT.rglob("*.md")):
        rel = md_path.relative_to(RESEARCH_ROOT).as_posix()
        if rel == "log.md":
            continue
        meta, body = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        concepts[rel] = {"meta": meta, "body": body}

    claims = {k: v for k, v in concepts.items() if k.startswith("claims/")}
    for rel, data in concepts.items():
        for dep in data["meta"].get("depends_on") or []:
            if dep not in concepts:
                raise FileNotFoundError(f"Missing depends_on target '{dep}' referenced by '{rel}'")

    topo_claims = topo_sort_claims(claims)

    # Reverse adjacency for "Следствия"
    dependents: dict[str, list[str]] = {k: [] for k in concepts}
    for rel, data in concepts.items():
        for dep in data["meta"].get("depends_on") or []:
            if dep in dependents:
                dependents[dep].append(rel)

    # Clean & recreate output folders
    for out_dir in (DOCS_RU_RESEARCH, DOCS_EN_RESEARCH):
        if out_dir.exists():
            for old in out_dir.rglob("*.md"):
                old.unlink()
        out_dir.mkdir(parents=True, exist_ok=True)

    # Generate RU and EN pages (EN shares bodies until translated, keeping i18n strict build clean)
    for out_root, lang_code in ((DOCS_RU_RESEARCH, "ru"), (DOCS_EN_RESEARCH, "en")):
        for idx_pos, rel in enumerate(topo_claims):
            render_concept_page(out_root, lang_code, rel, concepts, dependents, topo_claims, idx_pos)

        for rel in sorted(concepts):
            if rel in claims or rel == "index.md":
                continue
            render_concept_page(out_root, lang_code, rel, concepts, dependents, topo_claims, None)

        write_index(out_root, lang_code, concepts, dependents, topo_claims)

    print(f"Generated {len(concepts)} concept pages into docs/ru/research/ and docs/en/research/ (DAG: {len(topo_claims)} claims)")


def write_index(
    out_root: pathlib.Path,
    lang_code: str,
    concepts: dict[str, dict],
    dependents: dict[str, list[str]],
    topo_claims: list[str],
) -> None:
    theory = concepts["theories/dqm.md"]["meta"]
    if lang_code == "en":
        lines = [
            "# DQM Research Bundle (OKF / OSN)",
            "",
            "Generated automatically from the single-source OKF bundle in `research/` (`tools/build_research_docs.py`). Proofs are currently authored in Russian (`ru-RU`).",
            "",
            "## Unified Theory",
            "",
            f"- **[{theory['title']}](theories/dqm.md)** (`carrier: {theory.get('carrier')}`)",
            f"  - **Precondition `{{P}}`:** {theory.get('hoare_pre')}",
            f"  - **Postcondition `{{Q}}`:** {theory.get('hoare_post')}",
            "",
            "## Topological Claim Chain (`Claim Graph`)",
            "",
            "| # | Domain | Kind | Claim | Prerequisites (`depends_on`) | Dependents |",
            "| :---: | :--- | :--- | :--- | :--- | :--- |",
        ]
    else:
        lines = [
            "# Исследовательский граф DQM (OKF / OSN)",
            "",
            "Страницы этого раздела **автоматически сгенерированы** скриптом `tools/build_research_docs.py` из единого источника — OKF-бандла `research/`.",
            "",
            "## Единая теория",
            "",
            f"- **[{theory['title']}](theories/dqm.md)** (`carrier: {theory.get('carrier')}`)",
            f"  - **Предусловие `{{P}}`:** {theory.get('hoare_pre')}",
            f"  - **Постусловие `{{Q}}`:** {theory.get('hoare_post')}",
            "",
            "## Топологическая цепь утверждений (`Claim Graph`)",
            "",
            "| № | Домен | Вид | Утверждение | Предпосылки (`depends_on`) | Следствия |",
            "| :---: | :--- | :--- | :--- | :--- | :--- |",
        ]

    for i, rel in enumerate(topo_claims, 1):
        m = concepts[rel]["meta"]
        dom = m.get("domain", "—")
        deps = m.get("depends_on") or []
        dep_links = ", ".join(f"[{pathlib.PurePosixPath(d).stem.split('-')[0]}]({d})" for d in deps) or "—"
        rev = [r for r in dependents[rel] if r.startswith("claims/")]
        rev_links = ", ".join(f"[{pathlib.PurePosixPath(r).stem.split('-')[0]}]({r})" for r in rev) or "—"
        lines.append(f"| {i} | `{dom}` | `{m.get('osn_kind', m.get('type'))}` | [{m['title']}]({rel}) | {dep_links} | {rev_links} |")

    diary_files = sorted(k for k in concepts if k.startswith("diary/"))
    if diary_files:
        lines.extend(["", "## Research Diary" if lang_code == "en" else "## Записи исследовательского дневника", ""])
        for d in diary_files:
            lines.append(f"- [{concepts[d]['meta']['title']}]({d})")

    next_files = sorted(k for k in concepts if k.startswith("next-steps/"))
    if next_files:
        lines.extend(["", "## Open Hypotheses & Next Steps (`next-steps/`)" if lang_code == "en" else "## Открытые гипотезы и следующие шаги (`next-steps/`)", ""])
        for n in next_files:
            m = concepts[n]["meta"]
            lines.append(f"- `{m.get('osn_kind', m.get('type'))}` — [{m['title']}]({n})")

    (out_root / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def render_concept_page(
    out_root: pathlib.Path,
    lang_code: str,
    rel: str,
    concepts: dict[str, dict],
    dependents: dict[str, list[str]],
    topo_claims: list[str],
    topo_index: int | None,
) -> None:
    data = concepts[rel]
    meta = data["meta"]
    body = strip_leading_h1(data["body"])

    lines = [f"# {meta['title']}", ""]

    # Metadata admonition
    kind = meta.get("osn_kind") or meta.get("type", "Note")
    status = meta.get("status", "draft")
    lang = meta.get("language", "ru-RU")
    dom = meta.get("domain")
    dom_str = f" · **Домен:** `{dom}`" if dom else ""
    lines.append('!!! info "Паспорт OKF / OSN"')
    lines.append(f"    - **Тип:** `{meta.get('type')}` (`{kind}`){dom_str} · **Статус:** `{status}` · **Язык:** `{lang}`")
    if meta.get("lean_ref"):
        lean_rel = meta["lean_ref"].removeprefix("lean/")
        lines.append(f"    - **Lean 4:** [`{meta['lean_ref']}`]({LEAN_GITHUB_BASE}{lean_rel})")
    if meta.get("book_ref"):
        lines.append(f"    - **Источник в монографии:** [`{meta['book_ref']}`]({BOOK_GITHUB_BASE}{meta['book_ref']})")
    if meta.get("hoare_pre"):
        lines.append(f"    - **Предусловие `{{P}}`:** {meta['hoare_pre']}")
    if meta.get("hoare_post"):
        lines.append(f"    - **Постусловие `{{Q}}`:** {meta['hoare_post']}")
    lines.append("")

    # Generated Prerequisites
    deps = meta.get("depends_on") or []
    if deps:
        lines.extend(["## Предпосылки (сгенерировано из `depends_on`)", ""])
        for dep in deps:
            dep_title = concepts[dep]["meta"]["title"]
            lines.append(f"- [{dep_title}]({rel_link(rel, dep)})")
        lines.append("")

    # Body
    lines.append(body)
    lines.append("")

    # Generated Dependents
    revs = sorted(dependents.get(rel) or [])
    if revs:
        lines.extend(["## Следствия (где используется)", ""])
        for r in revs:
            r_title = concepts[r]["meta"]["title"]
            lines.append(f"- [{r_title}]({rel_link(rel, r)})")
        lines.append("")

    # Prev / Next navigation in topological order
    if topo_index is not None:
        nav_parts = []
        if topo_index > 0:
            prev_rel = topo_claims[topo_index - 1]
            nav_parts.append(f"← [{concepts[prev_rel]['meta']['title']}]({rel_link(rel, prev_rel)})")
        if topo_index + 1 < len(topo_claims):
            next_rel = topo_claims[topo_index + 1]
            nav_parts.append(f"[{concepts[next_rel]['meta']['title']}]({rel_link(rel, next_rel)}) →")
        if nav_parts:
            lines.extend(["---", "", " | ".join(nav_parts), ""])

    out_path = out_root / rel
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    build()
