---
type: Definition
title: "Двухбитный регистр основания на Z_4"
description: "Кодирование нуклеотидных оснований ДНК/РНК b = 2*b_ring + b_keto в Z_4 и элементарные инволюции (транзиция, комплементарность, инверсия Румера). Октеты Румера вынесены в отдельную карточку."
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

2. При каноническом кодировании $U = 0\,(00)$, $C = 1\,(01)$, $A = 2\,(10)$, $G = 3\,(11)$ транзиция $\oplus 1$ действует внутри колец ($U \leftrightarrow C$, $A \leftrightarrow G$), комплементарность Уотсона–Крика $\oplus 2$ соединяет пары ($U \leftrightarrow A$, $C \leftrightarrow G$), а инволюция Румера $\oplus 3$ переставляет их диагонально. Разбиение $16$ динуклеотидных стеблей на Октет I и Октет II см. в [октеты Румера на $\mathbb{Z}_{16}$](rumer-octets-z16.md).
