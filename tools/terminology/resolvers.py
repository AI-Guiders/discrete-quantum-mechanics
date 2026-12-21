"""
Scientific Authority Resolver (`tools/terminology/resolvers.py`).

Pure authority lookup responsibility: queries the Wikidata Scientific Concept Graph (`wikidata.org` API:
Q-id, bilingual labels/aliases, Wolfram MathWorld P2812, Encyclopedia of Mathematics P7554, ProofWiki P6781,
nLab P4215, Great Russian Encyclopedia P11514, QUDT dimension P13625) and falls back to bilingual Wikipedia
(`ru.wikipedia.org` / `en.wikipedia.org`) with persistent JSON caching.
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path

import pymorphy3
import requests

from .models import AuthorityMatch

USER_AGENT = "GuidersOpenScience/1.0 (https://github.com/AI-Guiders/discrete-quantum-mechanics)"

_MORPH = pymorphy3.MorphAnalyzer()


class AuthoritySourceUnavailable(RuntimeError):
    """Wikidata/Wikipedia could not be reached after retries.

    An infrastructure failure is never a terminology verdict: the gate must report it as an
    error (exit code 2) instead of recording "construct not found" for terms it could not check.
    """


def normalize_phonetic_ru(text: str) -> str:
    """Normalize standard Russian transliteration variants (ё->е, э->е, фф->ф, лл->л, тт->т, сс->с)."""
    return (
        text.lower()
        .replace("ё", "е")
        .replace("э", "е")
        .replace("фф", "ф")
        .replace("лл", "л")
        .replace("тт", "т")
        .replace("сс", "с")
    )
def normalize_headword(head: str) -> str:
    """Normalize any Russian headword to its dictionary nominative lemma (`normal_form`) via `pymorphy3`."""
    low = head.lower().strip()
    if not low:
        return low
    parses = _MORPH.parse(low)
    for p in parses:
        if "NOUN" in p.tag or "ADJF" in p.tag or "PRTF" in p.tag:
            return p.normal_form.replace("ё", "е") if "ё" not in low else p.normal_form
    return parses[0].normal_form


class WikidataAuthorityResolver:
    """Multi-source scientific concept resolver backed by Wikidata and Wikipedia APIs."""

    def __init__(self, cache_path: Path, registry_path: Path | None = None) -> None:
        self.cache_path = cache_path
        # Persistent cache holds CONFIRMED matches only (written to disk).
        self.cache: dict[str, AuthorityMatch] = {}
        # Rejections live in memory for the duration of one run and are never persisted:
        # a persisted rejection would freeze a transient miss (offline run, non-canonical spelling
        # fixed later) into the tracked cache forever.
        self.rejected: dict[str, AuthorityMatch] = {}
        # Explicit allowlist (tools/terminology/registered_constructs.json): named constructs the
        # search cannot confirm on its own, each with a kind and an evidence pointer. Registry hits
        # are answered from the registry and never written to the lookup cache.
        self.registry_path = (
            registry_path
            if registry_path is not None
            else Path(__file__).resolve().parent / "registered_constructs.json"
        )
        self.registered: dict[str, AuthorityMatch] = {}
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        self._load_cache()
        self._load_registry()

    def _load_registry(self) -> None:
        if not self.registry_path.exists():
            return
        raw = json.loads(self.registry_path.read_text(encoding="utf-8"))
        for key, entry in raw.items():
            if key.startswith("_"):
                continue
            if not isinstance(entry, dict) or not entry.get("evidence"):
                raise ValueError(
                    f"Registered construct '{key}' in {self.registry_path} needs an object with an 'evidence' pointer."
                )
            kind = entry.get("kind", "external")
            if kind not in ("external", "dqm"):
                raise ValueError(
                    f"Registered construct '{key}' has unknown kind '{kind}' (expected 'external' or 'dqm')."
                )
            self.registered[key] = AuthorityMatch(
                query=key,
                ok=True,
                source=f"registered_{kind}",
                qid=str(entry.get("qid", "")),
                label_ru=str(entry.get("name", "")),
            )

    def _load_cache(self) -> None:
        if self.cache_path.exists():
            try:
                raw = json.loads(self.cache_path.read_text(encoding="utf-8"))
                for k, v in raw.items():
                    # Legacy files may still carry rejections (ok=false); drop them so they are
                    # re-checked against the live sources instead of being trusted forever.
                    if isinstance(v, dict) and "query" in v and v.get("ok", True):
                        self.cache[k] = AuthorityMatch.from_dict(v)
            except Exception:
                self.cache = {}

    def save_cache(self) -> None:
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        serializable = {k: v.to_dict() for k, v in self.cache.items()}
        self.cache_path.write_text(
            json.dumps(serializable, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def _get_json(self, url: str, params: dict) -> dict | list:
        last_error: Exception | None = None
        for attempt in range(3):
            try:
                resp = self.session.get(url, params=params, timeout=8)
                if resp.status_code == 429:
                    last_error = RuntimeError("rate-limited (HTTP 429)")
                    time.sleep(1.5 * (attempt + 1))
                    continue
                resp.raise_for_status()
                return resp.json()
            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                time.sleep(0.5 * (attempt + 1))
        raise AuthoritySourceUnavailable(
            f"authority source unreachable after 3 attempts: {url} ({last_error})"
        )

    def _wikidata_search(self, query: str, lang: str = "ru") -> list[dict]:
        data = self._get_json(
            "https://www.wikidata.org/w/api.php",
            {
                "action": "wbsearchentities",
                "search": query,
                "language": lang,
                "limit": 3,
                "format": "json",
            },
        )
        return data.get("search", []) if isinstance(data, dict) else []

    def _wikidata_entity_details(self, qid: str) -> dict:
        data = self._get_json(
            "https://www.wikidata.org/w/api.php",
            {
                "action": "wbgetentities",
                "ids": qid,
                "props": "labels|aliases|claims",
                "languages": "ru|en",
                "format": "json",
            },
        )
        if isinstance(data, dict):
            return data.get("entities", {}).get(qid, {})
        return {}

    @staticmethod
    def _claim_first_str(claims: dict, prop: str) -> str:
        items = claims.get(prop, [])
        if not items:
            return ""
        val = items[0].get("mainsnak", {}).get("datavalue", {}).get("value")
        return str(val) if isinstance(val, str) else ""

    def _wikipedia_exact_search(self, query: str, lang: str = "ru", require_exact_snippet: bool = True) -> list[str]:
        data = self._get_json(
            f"https://{lang}.wikipedia.org/w/api.php",
            {
                "action": "query",
                "list": "search",
                "srsearch": f'"{query}"',
                "srprop": "snippet",
                "srlimit": 5,
                "format": "json",
            },
        )
        if not isinstance(data, dict):
            return []
        items = data.get("query", {}).get("search", [])
        if not require_exact_snippet:
            return [item["title"] for item in items]

        # Normalize query words for exact adjacency check inside title or snippet
        q_norm = re.sub(r"\s*(?:—|--|-)\s*", " ", normalize_phonetic_ru(query)).strip()
        q_words = [w for w in q_norm.split() if w]
        matched_titles: list[str] = []
        for item in items:
            title = item.get("title", "")
            raw_snippet = re.sub(r"<[^>]+>", "", item.get("snippet", ""))
            combined = re.sub(r"\s*(?:—|--|-)\s*", " ", normalize_phonetic_ru(f"{title} {raw_snippet}"))
            # Require the exact consecutive word sequence (or inflected stem prefix of the headword + exact eponyms)
            if len(q_words) >= 2:
                head_stem = q_words[0][: max(4, len(q_words[0]) - 2)]
                tail_pat = r"\s+".join(re.escape(w) for w in q_words[1:])
                if re.search(rf"\b{re.escape(head_stem)}[а-яёa-z]*\s+{tail_pat}\b", combined):
                    matched_titles.append(title)
            elif q_norm in combined:
                matched_titles.append(title)
        return matched_titles

    def _wikipedia_opensearch(self, query: str, lang: str = "ru") -> list[str]:
        data = self._get_json(
            f"https://{lang}.wikipedia.org/w/api.php",
            {
                "action": "opensearch",
                "search": query,
                "limit": 3,
                "format": "json",
            },
        )
        if isinstance(data, list) and len(data) > 1:
            return list(data[1])
        return []

    def resolve(self, raw_term: str, headword: str = "", eponym: str = "") -> AuthorityMatch:
        """Resolve a candidate scientific term or hyphenated eponym through Wikidata -> Wikipedia."""
        if headword and eponym:
            norm_head = normalize_headword(headword)
            norm_eponym = eponym.replace("--", " — ")
            key = f"{norm_head} {norm_eponym}"
        else:
            key = raw_term.replace("--", " — ")

        if key in self.cache:
            return self.cache[key]
        if key in self.registered:
            return self.registered[key]
        if key in self.rejected:
            return self.rejected[key]

        lang = "en" if re.match(r"^[A-Za-z]", key) else "ru"

        # 1. Try Wikidata Concept Graph first (only for full named constructs or non-hyphenated terms;
        #    for hyphenated multi-surnames, verify exact phrase so partial single-surname matches don't false-pass)
        is_multi_surname = "--" in raw_term or " — " in key
        wd_hits = self._wikidata_search(key, lang=lang)
        if not wd_hits and is_multi_surname:
            wd_hits = self._wikidata_search(key.replace(" — ", "-"), lang=lang)
        if not wd_hits:
            degem = key.replace("фф", "ф").replace("лл", "л").replace("тт", "т").replace("сс", "с")
            if degem != key:
                wd_hits = self._wikidata_search(degem, lang=lang)
        if not wd_hits and headword and eponym:
            # Russian encyclopedias (БРЭ / Математическая энциклопедия) and Wikidata aliases often use
            # inverted encyclopedia word order: "<Фамилия> <головное слово>" (e.g. "Вудворда – Хофмана правила", "Шрёдингера уравнение")
            ep_clean = eponym.replace("--", " — ")
            for ep_var in {ep_clean, ep_clean.replace("фф", "ф").replace("лл", "л").replace("тт", "т").replace("сс", "с")}:
                wd_hits.extend(self._wikidata_search(f"{ep_var} {normalize_headword(headword)}", lang=lang))
                if not wd_hits:
                    wd_hits.extend(self._wikidata_search(ep_var, lang=lang))

        for hit in wd_hits:
            qid = hit["id"]
            ent = self._wikidata_entity_details(qid)
            labels = {k: v["value"] for k, v in ent.get("labels", {}).items()}
            aliases_ru = [x["value"] for x in ent.get("aliases", {}).get("ru", [])]
            aliases_en = [x["value"] for x in ent.get("aliases", {}).get("en", [])]
            all_names = " | ".join([labels.get("ru", ""), labels.get("en", "")] + aliases_ru + aliases_en).lower()

            # Ensure the headword stem (if present) and all surname tokens of an eponym appear in the matched Wikidata entity
            all_names_norm = all_names.replace("фф", "ф").replace("лл", "л").replace("тт", "т").replace("сс", "с")
            surname_tokens = [
                t.lower().replace("фф", "ф").replace("лл", "л").replace("тт", "т").replace("сс", "с")
                for t in re.split(r"--|—|-|\s+", eponym or raw_term)
                if len(t) > 2 and t.lower() != "де"
            ]
            head_ok = True
            if headword:
                nh = normalize_headword(headword)
                h_stem = nh[: max(4, len(nh) - 2)]
                head_ok = h_stem in all_names_norm
            if head_ok and all(tok[:4] in all_names_norm for tok in surname_tokens):
                claims = ent.get("claims", {})
                match = AuthorityMatch(
                    query=key,
                    ok=True,
                    source="wikidata",
                    qid=qid,
                    label_ru=labels.get("ru", ""),
                    label_en=labels.get("en", ""),
                    aliases_ru=aliases_ru[:5],
                    aliases_en=aliases_en[:5],
                    mathworld_id=self._claim_first_str(claims, "P2812"),
                    eom_id=self._claim_first_str(claims, "P7554"),
                    proofwiki_id=self._claim_first_str(claims, "P6781"),
                    nlab_id=self._claim_first_str(claims, "P4215"),
                    bre_id=self._claim_first_str(claims, "P11514"),
                    qudt_dimension=self._claim_first_str(claims, "P13625"),
                )
                self.cache[key] = match
                return match

        # 2. Try Wikipedia exact phrase search (both " — " and "-"), verifying exact phrase adjacency in title/snippet
        wiki_titles = self._wikipedia_exact_search(key, lang=lang, require_exact_snippet=True)
        if not wiki_titles and " — " in key:
            wiki_titles = self._wikipedia_exact_search(key.replace(" — ", "-"), lang=lang, require_exact_snippet=True)
        if not wiki_titles and headword and eponym:
            # Also try the un-normalized inflected phrase from the text (e.g. "соотношения Коши — Римана", "функционала Эйнштейна — Гильберта")
            raw_phrase = f"{headword.lower()} {eponym.replace('--', ' — ')}"
            if raw_phrase != key.lower():
                wiki_titles = self._wikipedia_exact_search(raw_phrase, lang=lang, require_exact_snippet=True)

        if wiki_titles:
            match = AuthorityMatch(
                query=key,
                ok=True,
                source=f"wikipedia_{lang}",
                label_ru=wiki_titles[0] if lang == "ru" else "",
                label_en=wiki_titles[0] if lang == "en" else "",
                aliases_ru=wiki_titles[:3] if lang == "ru" else [],
                aliases_en=wiki_titles[:3] if lang == "en" else [],
            )
            self.cache[key] = match
            return match

        # 3. Not found in Wikidata or Wikipedia -> build `Did you mean` suggestions from individual parts
        did_you_mean: list[str] = []
        parts = [p.strip() for p in re.split(r"--|—|\s+", key) if len(p.strip()) > 2 and p.strip().lower() != "де"]
        for p in parts:
            for wd in self._wikidata_search(p, lang=lang)[:2]:
                lbl = wd.get("label", "")
                qid = wd.get("id", "")
                entry = f"{lbl} ({qid})" if lbl and qid else lbl
                if entry and entry not in did_you_mean:
                    did_you_mean.append(entry)
            for s in self._wikipedia_opensearch(p, lang=lang)[:2]:
                if s not in did_you_mean:
                    did_you_mean.append(s)

        match = AuthorityMatch(
            query=key,
            ok=False,
            source="none",
            did_you_mean=did_you_mean[:5],
        )
        # In-memory only: see `self.rejected` in __init__.
        self.rejected[key] = match
        return match
