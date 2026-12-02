"""
Domain models for the Terminology & Prose Hygiene Linter (`tools/terminology/models.py`).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class TermCandidate:
    """A candidate term, eponym, theorem header, or code identifier extracted from a document."""

    file: Path
    line: int
    kind: str  # "hyphen_eponym" | "named_construct" | "theorem_header" | "inline_code"
    text: str
    headword: str = ""
    eponym: str = ""


@dataclass
class AuthorityMatch:
    """Resolved scientific concept metadata from Wikidata / Wikipedia cascade."""

    query: str
    ok: bool
    source: str = ""  # "wikidata" | "wikipedia_ru" | "wikipedia_en" | "none"
    qid: str = ""
    label_ru: str = ""
    label_en: str = ""
    aliases_ru: list[str] = field(default_factory=list)
    aliases_en: list[str] = field(default_factory=list)
    mathworld_id: str = ""
    eom_id: str = ""
    proofwiki_id: str = ""
    nlab_id: str = ""
    bre_id: str = ""
    qudt_dimension: str = ""
    did_you_mean: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "query": self.query,
            "ok": self.ok,
            "source": self.source,
            "qid": self.qid,
            "label_ru": self.label_ru,
            "label_en": self.label_en,
            "aliases_ru": self.aliases_ru,
            "aliases_en": self.aliases_en,
            "mathworld_id": self.mathworld_id,
            "eom_id": self.eom_id,
            "proofwiki_id": self.proofwiki_id,
            "nlab_id": self.nlab_id,
            "bre_id": self.bre_id,
            "qudt_dimension": self.qudt_dimension,
            "did_you_mean": self.did_you_mean,
        }

    @classmethod
    def from_dict(cls, data: dict) -> AuthorityMatch:
        return cls(**data)


@dataclass(frozen=True)
class LintIssue:
    """A single terminology or prose hygiene violation."""

    file: Path
    line: int
    code: str
    message: str
    did_you_mean: tuple[str, ...] = ()

    def format(self) -> str:
        dym = f" Did you mean: {', '.join(self.did_you_mean)}?" if self.did_you_mean else ""
        return f"{self.file}:{self.line}: [{self.code}] {self.message}{dym}"
