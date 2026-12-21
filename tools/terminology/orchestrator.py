"""
Terminology Linter Orchestrator (`tools/terminology/orchestrator.py`).

Composes `extractors`, `WikidataAuthorityResolver`, and `rules` to audit book chapters.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .extractors import extract_candidates
from .models import LintIssue
from .resolvers import AuthoritySourceUnavailable, WikidataAuthorityResolver
from .rules import TerminologyRule, default_rules


class TerminologyOrchestrator:
    """Coordinates candidate extraction, authority resolution, and rule evaluation."""

    def __init__(
        self,
        resolver: WikidataAuthorityResolver,
        rules: list[TerminologyRule] | None = None,
    ) -> None:
        self.resolver = resolver
        self.rules = rules if rules is not None else default_rules()

    def check_file(self, path: Path) -> list[LintIssue]:
        issues: list[LintIssue] = []
        candidates = extract_candidates(path)
        for cand in candidates:
            for rule in self.rules:
                issues.extend(rule.evaluate(cand, self.resolver))
        return issues

    def check_paths(self, paths: list[Path]) -> tuple[list[Path], list[LintIssue]]:
        files: list[Path] = []
        for p in paths:
            if p.is_dir():
                for f in sorted(p.rglob("*.tex")):
                    # Skip glossary/preamble files, per-volume wrappers, and `work/` draft folders:
                    # drafts are pre-review material and do not gate the published text.
                    if "glossary" in f.parts or "preamble" in f.name or "work" in f.parts or (f.name == "main.tex" and "books" in f.parts):
                        continue
                    files.append(f)
            elif p.is_file():
                files.append(p)

        all_issues: list[LintIssue] = []
        try:
            for f in files:
                all_issues.extend(self.check_file(f))
        finally:
            self.resolver.save_cache()

        return files, all_issues


def run_cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Scientific terminology & prose hygiene orchestrator (Wikidata + Wikipedia)."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        default=["books", "papers"],
        help="LaTeX files or directories to audit (defaults to 'books' and 'papers')",
    )
    parser.add_argument(
        "--cache",
        default=str(Path(__file__).resolve().parent / "wikidata_terms.json"),
        help="Path to local Wikidata/Wikipedia authority cache JSON",
    )
    args = parser.parse_args(argv)

    resolver = WikidataAuthorityResolver(Path(args.cache))
    orchestrator = TerminologyOrchestrator(resolver=resolver)
    try:
        files, issues = orchestrator.check_paths([Path(p) for p in args.paths])
    except AuthoritySourceUnavailable as exc:
        # No verdict: an unreachable authority source must not pass for "term not found".
        print(f"\n[TERMINOLOGY & PROSE GATE ERROR] {exc}. No verdict issued; check network access and rerun.")
        return 2

    if issues:
        for issue in issues:
            print(issue.format())
        print(
            f"\n[TERMINOLOGY & PROSE GATE FAILED] {len(issues)} issue(s) found across {len(files)} file(s)."
        )
        return 1

    print(f"[TERMINOLOGY & PROSE GATE PASSED] 0 issues across {len(files)} file(s).")
    return 0
