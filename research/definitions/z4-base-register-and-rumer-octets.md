---
type: Definition
title: Двухбитный регистр основания и октеты Румера на Z_4 / Z_16
description: "Кодирование оснований ДНК/РНК b = 2*b_ring + b_keto в Z_4 и разбиение 16 динуклеотидных стеблей инволюцией Румера R(s) = s xor 15 на Октет I и Октет II."
tags:
  - definition
  - genetics
  - rumer
  - z4
  - z16
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
status: stable
domain: genetics
sort: M
osn_kind: Definition
wikidata: Q180618
depends_on:
  - claims/04a-z512-phase-ring.md
file: book/sources/chapters/06-stage6-biology.tex
language: ru-RU
---

1. Нуклеотидное основание ДНК/РНК задаётся парой битов в $\mathbb{Z}_4$ — старшим битом числа колец $b_{\mathrm{ring}} \in \{0, 1\}$ ($0$ — пиримидин, $1$ — пурин) и младшим битом трёхдорожечной водородной вилки $b_{\mathrm{keto}} \in \{0, 1\}$ ($0$ — две связи, $1$ — три связи):

$$
b = 2\,b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4, \qquad
\operatorname{Ti}(b) = b \oplus 1, \qquad
\operatorname{comp}(b) = b \oplus 2, \qquad
\mathcal{R}(b) = b \oplus 3.
$$

2. При каноническом кодировании $U = 0\,(00)$, $C = 1\,(01)$, $A = 2\,(10)$, $G = 3\,(11)$ транзиция $\oplus 1$ действует внутри колец ($U \leftrightarrow C$, $A \leftrightarrow G$), комплементарность Уотсона–Крика $\oplus 2$ соединяет пары ($U \leftrightarrow A$, $C \leftrightarrow G$), а инволюция Румера $\mathcal{R}(s) = s \oplus 15 = 15 - s$ биективно отображает $16$ динуклеотидных стеблей $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ между двумя октетами:
   - **Октет I ($8$ четырёхкратно вырожденных стеблей):** `UC*` ($1$), `CU*` ($4$), `CC*` ($5$), `CG*` ($7$), `AC*` ($9$), `GU*` ($12$), `GC*` ($13$), `GG*` ($15$);
   - **Октет II ($8$ расщеплённых по 3-й позиции стеблей):** `UU*` ($0 \leftrightarrow 15$ `GG*`), `UA*` ($2 \leftrightarrow 13$ `GC*`), `UG*` ($3 \leftrightarrow 12$ `GU*`), `CA*` ($6 \leftrightarrow 9$ `AC*`), `AU*` ($8 \leftrightarrow 7$ `CG*`), `AA*` ($10 \leftrightarrow 5$ `CC*`), `AG*` ($11 \leftrightarrow 4$ `CU*`), `GA*` ($14 \leftrightarrow 1$ `UC*`).
