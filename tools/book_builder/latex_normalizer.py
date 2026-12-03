"""
SSOT glossary loader, chapter combiner, and plasTeX LaTeX normalizer (`tools/book_builder/latex_normalizer.py`).
"""

from __future__ import annotations

import re

from .catalog import BOOKS_ROOT

BRACE4 = r"(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*"


def _extract_balanced_braces(text: str, start_idx: int) -> tuple[str, int]:
    depth = 0
    i = start_idx
    n = len(text)
    while i < n:
        if text[i] == "{" and (i == 0 or text[i - 1] != "\\"):
            depth += 1
        elif text[i] == "}" and (i == 0 or text[i - 1] != "\\"):
            depth -= 1
            if depth == 0:
                return text[start_idx + 1 : i], i + 1
        i += 1
    return text[start_idx + 1 :], n


def load_formula_map() -> dict[str, tuple[str, str]]:
    """Load formula ID -> (equation_tex, where_tex) from `books/shared/glossary/formulas/*.tex`."""
    fmap: dict[str, tuple[str, str]] = {}
    fdir = BOOKS_ROOT / "shared" / "glossary" / "formulas"
    if not fdir.exists():
        return fmap
    for p in sorted(fdir.glob("*.tex")):
        txt = p.read_text(encoding="utf-8")
        pos = 0
        while True:
            idx = txt.find(r"\newformulaentry{", pos)
            if idx == -1:
                break
            b1 = txt.find("{", idx)
            fid, pos = _extract_balanced_braces(txt, b1)
            b2 = txt.find("{", pos)
            _, pos = _extract_balanced_braces(txt, b2)
            b3 = txt.find("{", pos)
            _, pos = _extract_balanced_braces(txt, b3)
            b4 = txt.find("{", pos)
            eq_tex, pos = _extract_balanced_braces(txt, b4)
            b5 = txt.find("{", pos)
            where_tex, pos = _extract_balanced_braces(txt, b5)
            fmap[fid.strip()] = (eq_tex.strip(), where_tex.strip())
    return fmap


def load_gls_map() -> dict[str, str]:
    """Load symbol ID -> LaTeX math string from `books/shared/glossary/notation-entries*.tex`."""
    gls_map: dict[str, str] = {}
    gdir = BOOKS_ROOT / "shared" / "glossary"
    for gname in ("notation-entries.tex", "notation-entries-physics.tex", "notation-entries-autogen.tex"):
        p = gdir / gname
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        for m in re.finditer(
            r"\\newnotationentry[MT]?\{([^}]+)\}\{[^}]+\}\{\\ensuremath\{(.+?)\}\}\{",
            txt,
        ):
            gls_map[m.group(1).strip()] = m.group(2).strip()
    return gls_map


def _read_tex_with_inputs(path: Path, base_dir: Path) -> str:
    """Read a `.tex` file, stripping comments and recursively expanding relative `\\input{...}`."""
    text = path.read_text(encoding="utf-8")
    out_lines: list[str] = []
    for line in text.splitlines():
        if line.lstrip().startswith("%"):
            continue
        clean = re.sub(r"(?<!\\)%.*$", "", line)
        m = re.match(r"^\s*\\input\{([^}]+)\}\s*$", clean)
        if m:
            rel_target = m.group(1).strip()
            if not rel_target.endswith(".tex"):
                rel_target += ".tex"
            cand_local = (path.parent / rel_target).resolve()
            cand_base = (base_dir / rel_target).resolve()
            target_path = cand_local if cand_local.exists() else cand_base
            if target_path.exists():
                out_lines.append(_read_tex_with_inputs(target_path, base_dir))
                continue
        out_lines.append(clean)
    return "\n".join(out_lines)


def expand_inputs(chapter_dir: str) -> str:
    """Concatenate all `ch*.tex` files in `books/<chapter_dir>`, recursively expanding section `\\input{...}`."""
    d = BOOKS_ROOT / chapter_dir
    if not d.exists():
        return ""
    chapters = [_read_tex_with_inputs(p, d) for p in sorted(d.glob("ch*.tex"))]
    return "\n\n".join(chapters)


def unwrap_texorpdfstring(text: str) -> str:
    pattern = re.compile(r"\\texorpdfstring\{(" + BRACE4 + r")\}\{(" + BRACE4 + r")\}")
    prev = None
    while prev != text:
        prev = text
        text = pattern.sub(r"\1", text)
    return text


def prepare_blueprint_latex(raw_tex: str, lean_index: dict[str, str], gls_map: dict[str, str]) -> str:
    """Transform raw volume LaTeX into clean `leanblueprint` LaTeX for plasTeX + MathJax."""
    text = raw_tex
    formula_map = load_formula_map()

    def expand_useformula(m: re.Match) -> str:
        short = m.group(1) == "short"
        fid = m.group(2).strip()
        if fid not in formula_map:
            return ""
        eq_tex, where_tex = formula_map[fid]
        res = f"\\begin{{equation}}\\label{{eq:{fid}}}\n{eq_tex}\n\\end{{equation}}"
        if not short and where_tex:
            res += f"\n\\wherelegend{{{where_tex}}}"
        return res

    text = re.sub(r"\\useformula(short)?\{([^}]+)\}", expand_useformula, text)

    text = re.sub(r"\\section\{Как вести этот раздел\}[\s\S]*?(?=\\chapter|\\end\{document\}|$)", "", text)
    text = re.sub(r"\\allowbreak\s*", "", text)
    text = text.replace(r"\~{}", "~")
    text = unwrap_texorpdfstring(text)

    def expand_gls(m: re.Match) -> str:
        key = m.group(1).strip()
        expr = gls_map.get(key, key)
        return f"${expr}$"

    text = re.sub(r"\\gls\{([^}]+)\}", expand_gls, text)
    text = re.sub(
        r"\\whereitem\{(" + BRACE4 + r")\}\{(" + BRACE4 + r")\}\{(" + BRACE4 + r")\}",
        r"\\item $\1$ --- \2 (\3);",
        text,
    )
    text = re.sub(
        r"\\wherelegend\{(" + BRACE4 + r")\}",
        r"\n\\par\\noindent\\textbf{Где:}\\begin{itemize}\1\\end{itemize}\n",
        text,
    )
    text = text.replace(r"\caSignalSpeed", "c_0")
    text = text.replace(r"\speedC", "c")
    text = text.replace(r"\geomNeighborTwelve", "N_{12}")
    text = text.replace(r"\phaseRingCount", r"N_{\mathrm{ring}}")
    text = text.replace(r"\caPlanckCell", "V_P")
    text = text.replace(r"\PlanckCell", "V_P")
    text = text.replace(r"\caStepSpace", "a")
    text = text.replace(r"\caStepTime", r"\Delta t")
    text = text.replace(r"\caKappaGeom", r"\kappa")
    text = text.replace(r"\latGCKshort", "ГЦК")
    text = re.sub(r"\\Axref\{ax:A([^}]+)\}", r"$A_{\1}$", text)

    text = re.sub(r"\\subsubsection\*?\{(" + BRACE4 + r")\}", r"\n\n\\textbf{\1.}\n", text)
    text = re.sub(
        r"\\begin\{labseries\}\{(" + BRACE4 + r")\}\{([^}]*)\}",
        r"\\section{\1}\\label{\2}",
        text,
    )
    text = re.sub(r"\\end\{labseries\}", "", text)

    def labrecord_to_theorem(m: re.Match) -> str:
        title = m.group(1).replace("[", "(").replace("]", ")")
        lbl = m.group(2).strip()
        return f"\\begin{{theorem}}[{title}]\n\\label{{{lbl}}}\n\\leanok\n"

    text = re.sub(
        r"\\begin\{labrecord\}\{(" + BRACE4 + r")\}\{([^}]*)\}",
        labrecord_to_theorem,
        text,
    )
    text = re.sub(r"\\end\{labrecord\}", r"\n\\end{theorem}", text)

    texttt_inner_pat = r"(?:\\\{|\\\}|[^{}])*"

    def normalize_texttt_arg(m: re.Match) -> str:
        inner = m.group(1)
        inner = inner.replace(r"\_", "_").replace(r"\&", "&")
        inner = inner.replace(r"\{", "(").replace(r"\}", ")")
        inner = re.sub(r"\\textbackslash\s*", r"\\", inner)
        inner = inner.replace(r"\ {}", "~")
        inner = re.sub(r"\s+", " ", inner).strip()
        return r"\texttt{" + inner + "}"

    text = re.sub(r"\\texttt\{(" + texttt_inner_pat + r")\}", normalize_texttt_arg, text)

    thm_counter = 0
    prev_thm_label: str | None = None
    thm_env_pat = re.compile(
        r"\\begin\{(theorem|lemma|proposition|corollary|definition)\}(?:\[((?:[^\[\]]|\[[^\[\]]*\])*)\])?([\s\S]*?)\\end\{\1\}"
    )

    def upgrade_theorem_to_blueprint(m: re.Match) -> str:
        nonlocal thm_counter, prev_thm_label
        env = m.group(1)
        opt_title = (m.group(2) or "").strip()
        body = m.group(3)

        decls: list[str] = []
        for raw_tok in re.findall(r"\\texttt\{([^{}]*)\}", opt_title + "\n" + body):
            for part in re.split(r"[,;]", raw_tok):
                tok = part.strip().split()[0] if part.strip() else ""
                tok = tok.strip(".:")
                if not tok:
                    continue
                if tok in lean_index and tok not in decls:
                    decls.append(tok)
                elif tok.endswith(".lean"):
                    stem = tok.split("/")[-1]
                    if stem in lean_index and stem not in decls:
                        decls.append(stem)
                elif ("_" in tok and len(tok) >= 4) and tok not in decls:
                    decls.append(tok)

        for existing_lean in re.findall(r"\\lean\{([^}]*)\}", body):
            for d in existing_lean.split(","):
                d_clean = d.strip()
                if d_clean and d_clean not in decls:
                    decls.append(d_clean)

        body = re.sub(r"\\lean\{[^}]*\}\s*", "", body)
        body = re.sub(r"\\leanok\s*", "", body)
        existing_uses = re.findall(r"\\uses\{([^}]*)\}", body)
        body = re.sub(r"\\uses\{[^}]*\}\s*", "", body)

        m_lbl = re.search(r"\\label\{([^}]+)\}", body)
        if m_lbl:
            lbl = m_lbl.group(1).strip()
            body = re.sub(r"\\label\{[^}]+\}\s*", "", body, count=1)
        else:
            thm_counter += 1
            lbl = f"thm:auto-{thm_counter:03d}"

        clean_title = re.sub(r"\s*\((?:[^()]*?\\texttt\{[^{}]*\}[^()]*)\)", "", opt_title).strip()
        clean_title = re.sub(r"\\texttt\{[^{}]*\}", "", clean_title).strip()
        clean_title = clean_title.replace("[", "(").replace("]", ")")
        title_part = f"[{clean_title}]" if clean_title else ""

        uses_list: list[str] = []
        for u in existing_uses:
            for item in u.split(","):
                ic = item.strip()
                if ic and ic not in uses_list and ic != lbl:
                    uses_list.append(ic)
        if not uses_list and prev_thm_label and prev_thm_label != lbl:
            uses_list.append(prev_thm_label)

        prev_thm_label = lbl

        meta_lines = [f"\\label{{{lbl}}}"]
        if decls:
            meta_lines.append("\\lean{" + ", ".join(decls) + "}")
        if uses_list:
            meta_lines.append("\\uses{" + ", ".join(uses_list) + "}")
        meta_lines.append("\\leanok")

        meta_block = "\n".join(meta_lines)
        return f"\\begin{{{env}}}{title_part}\n{meta_block}\n{body.strip()}\n\\end{{{env}}}"

    text = thm_env_pat.sub(upgrade_theorem_to_blueprint, text)

    def upgrade_proof(m: re.Match) -> str:
        pbody = m.group(1)
        pbody = re.sub(r"\\leanok\s*", "", pbody)
        return "\\begin{proof}\n\\leanok\n" + pbody.strip() + "\n\\end{proof}"

    text = re.sub(r"\\begin\{proof\}([\s\S]*?)\\end\{proof\}", upgrade_proof, text)

    text = re.sub(r"\\emph\{Формальная верификация:\}[^\n]+\n?", "", text)
    for old_tok, new_math in {
        r"\texttt{signedOctants}": r"\mathcal{O}_{\mathrm{oct}}",
        r"\texttt{cellBranchingStates}": r"\mathcal{B}_{\mathrm{cell}}",
        r"\texttt{axisTransitionPairs}": r"\mathcal{A}_{\mathrm{axis}}",
    }.items():
        text = text.replace(old_tok, new_math)

    text = re.sub(r"\s*\((?:[^()]*?\\texttt\{[^{}]*\}[^()]*)\)", "", text)
    for old_tok, new_prose in {
        r"\texttt{Ring9/Bus36/VerletCell72}": "9/36/72-битного регистра Верле",
        r"\texttt{Ring9}": r"$\mathbb{Z}_{512}$",
        r"\texttt{Bus36}": "36-битной шины полушага",
        r"\texttt{VerletCell72}": "72-битной ячейки Верле",
        r"\texttt{Int.fdiv}": r"$\lfloor\cdot\rfloor$",
        r"\texttt{fdiv}": r"$\lfloor\cdot\rfloor$",
        r"\texttt{Int.tdiv}": r"$\operatorname{trunc}(\cdot)$",
        r"\texttt{tdiv}": r"$\operatorname{trunc}(\cdot)$",
        r"\texttt{isZeroNat}": r"$\delta_{k,0}$",
        r"\texttt{denomRaw.toNat}": r"$\max(D_{\mathrm{raw}}, 0)$",
    }.items():
        text = text.replace(old_tok, new_prose)

    def texttt_to_clean_prose(m: re.Match) -> str:
        val = m.group(1).strip()
        if ".lean" in val or ".pdf" in val or ".py" in val or val.count("_") >= 2:
            return ""
        return r"\textbf{" + val + "}" if val in ("NOT", "XOR", "OR", "AND", "ATG", "CpG") else val

    text = re.sub(r"\\texttt\{([^{}]*)\}", texttt_to_clean_prose, text)
    text = re.sub(r"\\begin\{(enumerate|itemize|description)\}\s*\[[^\]]*\]", r"\\begin{\1}", text)
    text = re.sub(r"\\resizebox\{[^}]*\}\{[^}]*\}\{([\s\S]*?\\end\{tabular\})\s*\}", r"\1", text)
    return text
