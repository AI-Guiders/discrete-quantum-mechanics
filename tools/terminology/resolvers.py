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

import requests

from .models import AuthorityMatch

USER_AGENT = "GuidersOpenScience/1.0 (https://github.com/AI-Guiders/discrete-quantum-mechanics)"

# Normalize inflected Russian headwords to nominative for Wikidata/Wikipedia lookup
HEADWORD_NOMINATIVE: list[tuple[str, str]] = [
    ("теорем", "теорема"),
    ("лемм", "лемма"),
    ("закон", "закон"),
    ("уравнени", "уравнение"),
    ("тождеств", "тождество"),
    ("неравенств", "неравенство"),
    ("парадокс", "парадокс"),
    ("бритв", "бритва"),
    ("подъём", "подъём"),
    ("одеял", "одеяло"),
    ("принцип", "принцип"),
    ("услови", "условия"),
    ("формул", "формула"),
    ("матриц", "матрица"),
    ("определител", "определитель"),
    ("вронскиан", "вронскиан"),
    ("проектор", "проектор"),
    ("алгебр", "алгебра"),
]


def normalize_headword(head: str) -> str:
    low = head.lower()
    for prefix, nom in HEADWORD_NOMINATIVE:
        if low.startswith(prefix):
            return nom
    return low


class WikidataAuthorityResolver:
    """Multi-source scientific concept resolver backed by Wikidata and Wikipedia APIs."""

    def __init__(self, cache_path: Path) -> None:
        self.cache_path = cache_path
        self.cache: dict[str, AuthorityMatch] = {}
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        self._load_cache()

    def _load_cache(self) -> None:
        if self.cache_path.exists():
            try:
                raw = json.loads(self.cache_path.read_text(encoding="utf-8"))
                for k, v in raw.items():
                    if isinstance(v, dict) and "query" in v:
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
        for attempt in range(3):
            try:
                resp = self.session.get(url, params=params, timeout=8)
                if resp.status_code == 429:
                    time.sleep(1.5 * (attempt + 1))
                    continue
                resp.raise_for_status()
                return resp.json()
            except Exception:
                time.sleep(0.5 * (attempt + 1))
        return {}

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

    def _wikipedia_exact_search(self, query: str, lang: str = "ru") -> list[str]:
        data = self._get_json(
            f"https://{lang}.wikipedia.org/w/api.php",
            {
                "action": "query",
                "list": "search",
                "srsearch": f'"{query}"',
                "srlimit": 4,
                "format": "json",
            },
        )
        if isinstance(data, dict):
            return [item["title"] for item in data.get("query", {}).get("search", [])]
        return []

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

        lang = "en" if re.match(r"^[A-Za-z]", key) else "ru"

        # 1. Try Wikidata Concept Graph first (only for full named constructs or non-hyphenated terms;
        #    for hyphenated multi-surnames, verify exact phrase so partial single-surname matches don't false-pass)
        is_multi_surname = "--" in raw_term or " — " in key
        wd_hits = self._wikidata_search(key, lang=lang)
        if not wd_hits and is_multi_surname:
            wd_hits = self._wikidata_search(key.replace(" — ", "-"), lang=lang)

        for hit in wd_hits:
            qid = hit["id"]
            ent = self._wikidata_entity_details(qid)
            labels = {k: v["value"] for k, v in ent.get("labels", {}).items()}
            aliases_ru = [x["value"] for x in ent.get("aliases", {}).get("ru", [])]
            aliases_en = [x["value"] for x in ent.get("aliases", {}).get("en", [])]
            all_names = " | ".join([labels.get("ru", ""), labels.get("en", "")] + aliases_ru + aliases_en).lower()

            # Ensure all surname tokens of an eponym actually appear in the matched Wikidata entity
            surname_tokens = [
                t.lower()
                for t in re.split(r"--|—|-|\s+", eponym or raw_term)
                if len(t) > 2 and t.lower() != "де"
            ]
            if all(tok[:4] in all_names for tok in surname_tokens):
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

        # 2. Try Wikipedia exact phrase search (both " — " and "-")
        wiki_titles = self._wikipedia_exact_search(key, lang=lang)
        if not wiki_titles and " — " in key:
            wiki_titles = self._wikipedia_exact_search(key.replace(" — ", "-"), lang=lang)
        if not wiki_titles and not is_multi_surname:
            # For single-surname constructs ("формуле Ньютона" -> "формула Ньютона"), also try opensearch
            wiki_titles = self._wikipedia_opensearch(key, lang=lang)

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
        self.cache[key] = match
        return match
