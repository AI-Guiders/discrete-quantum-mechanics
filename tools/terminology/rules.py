"""
Terminology & Prose Hygiene Rules (`tools/terminology/rules.py`).

Pure policy evaluation responsibility: each rule checks a specific kind of `TermCandidate`
using the `WikidataAuthorityResolver` and emits `LintIssue` records.
"""

from __future__ import annotations

from pathlib import Path
import re
from typing import Protocol

from .models import LintIssue, TermCandidate
from .resolvers import WikidataAuthorityResolver


class TerminologyRule(Protocol):
    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]: ...


class HyphenatedEponymRule:
    """Rejects fabricated multi-surname hyphenated eponyms ('Оккама--Мальцева', 'Ганкеля--Вронскиана')."""

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        if candidate.kind != "hyphen_eponym":
            return []
        match = resolver.resolve(candidate.text)
        if match.ok:
            return []
        return [
            LintIssue(
                file=candidate.file,
                line=candidate.line,
                code="UNVERIFIED-EPONYM",
                message=f"Hyphenated eponym '{candidate.text}' not found in Wikidata/Wikipedia.",
                did_you_mean=tuple(match.did_you_mean),
            )
        ]


class NamedConstructRule:
    """Rejects fabricated named scientific constructs ('бритва Оккама--Мальцева', 'одеяло Маркова')."""

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        if candidate.kind != "named_construct":
            return []
        match = resolver.resolve(
            candidate.text,
            headword=candidate.headword,
            eponym=candidate.eponym,
        )
        if match.ok:
            return []
        return [
            LintIssue(
                file=candidate.file,
                line=candidate.line,
                code="UNKNOWN-CONSTRUCT",
                message=f"Scientific construct '{candidate.text}' (normalized: '{match.query}') not found in Wikidata/Wikipedia.",
                did_you_mean=tuple(match.did_you_mean),
            )
        ]


class TheoremHeaderHygieneRule:
    """Enforces concise, single-concept theorem headers without inline code identifiers."""

    def __init__(self, max_len: int = 90) -> None:
        self.max_len = max_len

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        del resolver
        if candidate.kind != "theorem_header":
            return []
        issues: list[LintIssue] = []
        header = candidate.text
        visible_header = re.sub(r"\\gls\{[^}]+\}", "X", header)
        if len(visible_header) > self.max_len:
            issues.append(
                LintIssue(
                    file=candidate.file,
                    line=candidate.line,
                    code="LONG-THEOREM-TITLE",
                    message=f"Theorem title is {len(visible_header)} chars (> {self.max_len}): '{header[:75]}...'. Keep theorem titles concise.",
                )
            )
        if "\\texttt" in header:
            issues.append(
                LintIssue(
                    file=candidate.file,
                    line=candidate.line,
                    code="CODE-IN-THEOREM-TITLE",
                    message=f"Remove \\texttt{{...}} code identifiers from theorem title: '{header}'.",
                )
            )
        return issues


class ProseCodeLeakRule:
    """Forbids long snake_case code identifiers and .lean file appeals inside human book prose (belong in \\lean{...})."""

    def __init__(self, max_ident_len: int = 18) -> None:
        self.max_ident_len = max_ident_len

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        del resolver
        if candidate.kind != "inline_code":
            return []
        ident = candidate.text
        if ident.endswith(".lean"):
            return [
                LintIssue(
                    file=candidate.file,
                    line=candidate.line,
                    code="LEAN-FILE-IN-PROSE",
                    message=f"Lean file '{ident}' cited in prose/proof. Write mathematical argument instead and move Lean ref to \\lean{{...}}.",
                )
            ]
        if "." not in ident and "_" in ident and len(ident) > self.max_ident_len:
            return [
                LintIssue(
                    file=candidate.file,
                    line=candidate.line,
                    code="PROSE-CODE-LEAK",
                    message=f"Long code identifier '{ident}' leaked into prose. Move to \\lean{{...}} tag.",
                )
            ]
        return []


class InlineMathReadabilityRule:
    """Forbids inline math $...$ in prose: formulas belong in display equations and symbols belong in the glossary (\\gls{symb:...})."""

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        del resolver
        if candidate.kind != "inline_math":
            return []
        expr = candidate.text
        return [
            LintIssue(
                file=candidate.file,
                line=candidate.line,
                code="INLINE-MATH-FORBIDDEN",
                message=f"Inline math '${expr}$' is forbidden in prose. Move equations/conditions to structured display blocks or use glossary symbol \\gls{{symb:...}}.",
            )
        ]


class GlossarySymbolExistenceRule:
    """Ensures every \\gls{symb:...} reference in chapters is registered in books/shared/glossary/notation-entries*.tex."""

    def __init__(self, glossary_dir: Path | None = None) -> None:
        g_dir = glossary_dir or (Path(__file__).resolve().parents[2] / "books" / "shared" / "glossary")
        self.registered: set[str] = set()
        entry_re = re.compile(r"\\newnotationentry[MT]?\{([^}]+)\}")
        for gname in ("notation-entries.tex", "notation-entries-physics.tex", "notation-entries-autogen.tex"):
            p = g_dir / gname
            if p.exists():
                for m in entry_re.finditer(p.read_text(encoding="utf-8")):
                    self.registered.add(m.group(1).strip())

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        del resolver
        if candidate.kind != "gls_symbol":
            return []
        sid = candidate.text
        if sid not in self.registered:
            return [
                LintIssue(
                    file=candidate.file,
                    line=candidate.line,
                    code="UNKNOWN-GLS-SYMBOL",
                    message=f"Glossary symbol '\\gls{{{sid}}}' is not registered in books/shared/glossary/notation-entries*.tex.",
                )
            ]
        return []


class InlineListReadabilityRule:
    """Forbids inline numbered lists `(1)~..., (2)~...` packed into a paragraph instead of `\\begin{enumerate}`."""

    def evaluate(
        self,
        candidate: TermCandidate,
        resolver: WikidataAuthorityResolver,
    ) -> list[LintIssue]:
        del resolver
        if candidate.kind != "inline_list":
            return []
        return [
            LintIssue(
                file=candidate.file,
                line=candidate.line,
                code="INLINE-LIST-FORBIDDEN",
                message=f"Inline numbered list '{candidate.text}...' is forbidden in prose. Use a structured \\begin{{enumerate}}...\\end{{enumerate}} block.",
            )
        ]


def default_rules() -> list[TerminologyRule]:
    return [
        HyphenatedEponymRule(),
        NamedConstructRule(),
        TheoremHeaderHygieneRule(),
        ProseCodeLeakRule(),
        InlineMathReadabilityRule(),
        InlineListReadabilityRule(),
        GlossarySymbolExistenceRule(),
    ]
