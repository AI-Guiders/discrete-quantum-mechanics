"""
Document extractors (`tools/terminology/extractors.py`).

Pure parsing responsibility: extracts eponyms, named scientific constructs, theorem headers,
and inline code identifiers from LaTeX (`.tex`) files without any network or policy logic.
"""

from __future__ import annotations

import re
from pathlib import Path

import pymorphy3

from .models import TermCandidate

_MORPH = pymorphy3.MorphAnalyzer()

# 1. Hyphenated multi-surname eponyms in LaTeX (e.g. Коши--Римана, Оккама--Мальцева)
HYPHEN_EPONYM_RE = re.compile(r"\b([А-ЯЁA-Z][а-яёa-z]{2,}(?:--[А-ЯЁA-Z][а-яёa-z]{2,})+)\b")


def is_russian_noun_headword(word: str) -> bool:
    """Return True if `word` parses as a Russian common noun (NOUN) via `pymorphy3` (not a preposition/conjunction/pronoun)."""
    low = word.lower().strip()
    if len(low) < 3:
        return False
    parses = _MORPH.parse(low)
    if not parses:
        return False
    top = parses[0]
    if top.tag.POS in {"PREP", "CONJ", "PRCL", "NPRO", "VERB", "INFN", "GRND", "ADVB", "PRED"}:
        return False
    return any("NOUN" in p.tag and "Name" not in p.tag and "Surn" not in p.tag and "Geox" not in p.tag for p in parses[:2])

# 2. Named scientific constructs: "<Headword> <CapitalizedName(--CapitalizedName)*>"
NAMED_CONSTRUCT_RE = re.compile(
    r"\b("
    r"[Тт]еорем[аыуеой]|"
    r"[Лл]емм[аыуеой]|"
    r"[Зз]акон[ауеом]?|"
    r"[Уу]равнени[еяюемй]|"
    r"[Тт]ождеств[оауом]|"
    r"[Нн]еравенств[оауом]|"
    r"[Пп]арадокс[ауеом]?|"
    r"[Бб]ритв[аыуеой]|"
    r"[Пп]одъём[ауеом]?|"
    r"[Оо]деял[оауом]|"
    r"[Пп]ринцип[ауеом]?|"
    r"[Уу]слови[еяюемй]|"
    r"[Фф]ормул[аыуеой]|"
    r"[Мм]атриц[аыуеой]|"
    r"[Оо]пределител[ьяюем]?|"
    r"[Вв]ронскиан[ауеом]?|"
    r"[Пп]роектор[аыуом]?|"
    r"[Аа]лгебр[аыуеой]|"
    r"[Пп]редел[ауеом]?|"
    r"[Гг]раниц[аыуеой]|"
    r"[Ээ]ффект[ауеом]?|"
    r"[Пп]остоянн(?:ая|ой|ую)|"
    r"[Мм]ногообрази[еяюемй]|"
    r"[Пп]редставлени[еяюемй]|"
    r"[Пп]реобразовани[еяюемй]|"
    r"[Ии]нтеграл[ауеом]?|"
    r"[Оо]ператор[ауеом]?|"
    r"[Мм]ер[аыуеой]"
    r")\s+((?:де\s+)?[А-ЯЁ][а-яё]{2,}(?:--[А-ЯЁ][а-яё]{2,})*)"
)

# 3. Theorem / lemma / proposition / corollary optional title `[...]`
THEOREM_HEADER_RE = re.compile(r"\\begin\{(?:theorem|lemma|proposition|corollary)\}\[([^\]]+)\]")

# 4. Inline \texttt{...} identifiers and .lean file paths (including those split with \allowbreak)
INLINE_CODE_RE = re.compile(r"\\texttt\{([a-zA-Z0-9_\\/. \t]+)\}")

# 5. Inline math $...$ (single dollar, not $$...$$)
INLINE_MATH_RE = re.compile(r"(?<!\$)\$(?!\$)([^$\n]+)\$(?!\$)")

# 6. Glossary symbol reference \gls{...}
GLS_SYMBOL_RE = re.compile(r"\\gls\{([^}]+)\}")

# 7. Inline communal-apartment numbered lists in prose: `(1)~... (2)~...` or lines starting with `(1)~`
INLINE_LIST_RE = re.compile(r"(?:\(1\)\s*~.*?\(2\)\s*~)|(?:\(i\)\s*~.*?\(ii\)\s*~)|^\s*\([1-9ivx]+\)\s*~")

SKIP_MATH_ENVS = {
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "tabular",
    "longtable",
    "tikzpicture",
    "lstlisting",
    "verbatim",
}


def extract_candidates(path: Path) -> list[TermCandidate]:
    """Extract all terminology and prose candidates from a LaTeX file."""
    candidates: list[TermCandidate] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    env_stack: list[str] = []
    in_display_bracket = False

    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("%"):
            continue

        for m_env in re.finditer(r"\\(begin|end)\{([^}]+)\}", stripped):
            kind, ename = m_env.group(1), m_env.group(2)
            if ename in SKIP_MATH_ENVS:
                if kind == "begin":
                    env_stack.append(ename)
                elif env_stack and env_stack[-1] == ename:
                    env_stack.pop()
        if re.search(r"(?<!\\)\\\[", stripped):
            in_display_bracket = True
        if re.search(r"(?<!\\)\\\]", stripped):
            in_display_bracket = False
            continue

        for m in HYPHEN_EPONYM_RE.finditer(line):
            eponym = m.group(1)
            candidates.append(
                TermCandidate(
                    file=path,
                    line=lineno,
                    kind="hyphen_eponym",
                    text=eponym,
                    eponym=eponym,
                )
            )
            # Also extract any preceding Russian common noun headword (<noun> <Surname1--Surname2>) via pymorphy3
            prefix = line[: m.start()].rstrip()
            m_head = re.search(r"([А-ЯЁа-яё]{3,})$", prefix)
            if m_head:
                hw = m_head.group(1)
                if is_russian_noun_headword(hw):
                    candidates.append(
                        TermCandidate(
                            file=path,
                            line=lineno,
                            kind="named_construct",
                            text=f"{hw} {eponym}",
                            headword=hw,
                            eponym=eponym,
                        )
                    )

        for m in NAMED_CONSTRUCT_RE.finditer(line):
            headword, eponym = m.group(1), m.group(2)
            candidates.append(
                TermCandidate(
                    file=path,
                    line=lineno,
                    kind="named_construct",
                    text=f"{headword} {eponym}",
                    headword=headword,
                    eponym=eponym,
                )
            )

        for m in THEOREM_HEADER_RE.finditer(line):
            candidates.append(
                TermCandidate(
                    file=path,
                    line=lineno,
                    kind="theorem_header",
                    text=m.group(1),
                )
            )

        if not stripped.startswith("\\lean{"):
            for m in INLINE_CODE_RE.finditer(line):
                ident = m.group(1).replace("\\allowbreak", "").replace("\\_", "_").strip()
                candidates.append(
                    TermCandidate(
                        file=path,
                        line=lineno,
                        kind="inline_code",
                        text=ident,
                    )
                )

            for m in GLS_SYMBOL_RE.finditer(line):
                candidates.append(
                    TermCandidate(
                        file=path,
                        line=lineno,
                        kind="gls_symbol",
                        text=m.group(1).strip(),
                    )
                )

            if not env_stack and not in_display_bracket and "&" not in line and not stripped.startswith("\\whereitem{"):
                for m in INLINE_MATH_RE.finditer(line):
                    math_expr = m.group(1).strip()
                    candidates.append(
                        TermCandidate(
                            file=path,
                            line=lineno,
                            kind="inline_math",
                            text=math_expr,
                        )
                    )
                m_list = INLINE_LIST_RE.search(line)
                if m_list:
                    candidates.append(
                        TermCandidate(
                            file=path,
                            line=lineno,
                            kind="inline_list",
                            text=m_list.group(0)[:60].strip(),
                        )
                    )

    return candidates
