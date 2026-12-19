---
type: Definition
title: "Двухбитный регистр основания и октеты Румера на Z_4 / Z_16"
description: "Кодирование оснований ДНК/РНК b = 2*b_ring + b_keto в Z_4 и разбиение 16 динуклеотидных стеблей инволюцией Румера R(s) = s xor 15 на Октет I и Октет II."
status: stable
tags: [definition, genetics, rumer, z4, z16, dqm]
domain: genetics
sort: M
osn_kind: Definition
wikidata: "Q180618"
depends_on:
  - claims/04a-z512-phase-ring.md
book_ref: "book/sources/chapters/06-stage6-biology.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# Двухбитный регистр основания и октеты Румера ($\mathbb{Z}_4 / \mathbb{Z}_{16}$)

1. Нуклеотидное основание ДНК/РНК задаётся парой битов в $\mathbb{Z}_4$ (число колец $b_{\mathrm{ring}}$ и кето/амино-признак $b_{\mathrm{keto}}$):

    $$
    b = 2 b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4, \qquad \mathrm{comp}(b) = b \oplus 2 \pmod 4.
    $$

2. При кодировании $U=0\,(00),\ C=1\,(01),\ G=2\,(10),\ A=3\,(11)$ $16$ динуклеотидных стеблей $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ разбиваются инволюцией Румера $R(s) = s \oplus 15$ на два октета:
    - **Октет I (4-кратно вырожденный):** `AC*`, `UC*`, `CU*`, `GG*`, `GU*`, `GC*`, `CC*`, `CG*`;
    - **Октет II (расщепляемый по 3-й позиции $b_{\mathrm{keto}}$):** `UG*` ($s=2 \leftrightarrow 13$ `AC*`), `AG*` ($s=14 \leftrightarrow 1$ `UC*`), `GA*` ($s=11 \leftrightarrow 4$ `CU*`), `AU*` ($s=12 \leftrightarrow 3$ `UA*`), `UU*`, `CA*`, `AA*`, `UA*`.
