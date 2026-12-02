"""
Modular Anti-Frankenstein Scientific Terminology & Prose Hygiene Package (`tools/terminology/`).
"""

from .models import AuthorityMatch, LintIssue, TermCandidate
from .orchestrator import TerminologyOrchestrator, run_cli
from .resolvers import WikidataAuthorityResolver

__all__ = [
    "AuthorityMatch",
    "LintIssue",
    "TermCandidate",
    "TerminologyOrchestrator",
    "WikidataAuthorityResolver",
    "run_cli",
]
