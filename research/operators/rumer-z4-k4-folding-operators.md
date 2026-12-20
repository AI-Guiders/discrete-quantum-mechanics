---
type: Operator
title: "Биомолекулярные операторы инволюции Румера на Z_4 / Z_16 и укладки в пазы K_4"
description: "Побитовая инволюция Румера R(s) = s xor 15 на 4-битных динуклеотидных стеблях Z_16 и детерминированный O(1)-оператор шага ко-трансляционной укладки полипептидной цепи Z_21^L в тетраэдрические пазы K_4 решётки ГЦК."
status: stable
tags: [operator, rumer-involution, z4, z16, protein-folding, k4, genetics, dqm]
domain: genetics
sort: M
osn_kind: Operator
signature: "Z_16 -> Z_16; (Lambda_FCC x Z_21) -> Lambda_FCC"
depends_on:
  - definitions/z4-base-register-and-rumer-octets.md
  - claims/17a-c13-clique-atlas-k4-k5.md
file:
  - "lean/MtCarrier/OntogenyMutagenesis.lean"
  - "book/sources/chapters/06-stage6-biology.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Операторы инволюции Румера и ко-трансляционной укладки в пазы $K_4$

На биомолекулярном этаже сорта $\mathcal{M}$ перенос генетической информации и пространственная сборка полипептидной цепи управляются конечными комбинаторными операторами без стохастического перебора и свободных весов.

## 1. Побитовые операторы на регистрах $\mathbb{Z}_4$ и $\mathbb{Z}_{16}$

Для $2$-битного регистра основания $b = 2 b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4$ и $4$-битного динуклеотидного стебля $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ ([определение регистра $\mathbb{Z}_4 / \mathbb{Z}_{16}$](../definitions/z4-base-register-and-rumer-octets.md)):

$$
\operatorname{comp}(b) := b \oplus 2, \qquad
\mathcal{R}(s) := s \oplus 15 = 15 - s, \qquad
\mathcal{R}\bigl(\mathcal{R}(s)\bigr) \equiv s,
$$

где инволюция Румера $\mathcal{R}$ переставляет кето/амино- и пурин/пиримидиновые биты обеих позиций стебля и переводит $8$ четырёхкратно вырожденных стеблей Октета I в $8$ расщепляемых стеблей Октета II.

## 2. Локальный $O(1)$-оператор ко-трансляционной укладки на кликах $K_4$

На каждом шаге рибосомного выхода $i \mapsto i + 1$ ($1 \le i \le L$) локальный оператор укладки выбирает для очередного класса $a_i \in \mathbb{Z}_{21}$ свободный узел $x_{i+1} \in (x_i + O_2(3)) \setminus V_{\mathrm{occ}}$ по четырём тетраэдрическим пазам $K_4 \subset \mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)), максимизирующий локальный прирост целых водородных квантов $\Delta Q(x_{i+1}) \in \mathbb{Z}_{\ge 0}$, что строит самоизбегающую трёхмерную траекторию на $\Lambda_{\mathrm{FCC}}$ за линейное время $O(L)$.
