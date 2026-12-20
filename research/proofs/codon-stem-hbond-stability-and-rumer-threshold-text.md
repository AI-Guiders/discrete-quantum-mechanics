---
type: Proof
title: "Вывод инвариантов H_stem(s) + H_stem(R(s)) = 10, J(s) + J(R(s)) = 3 и линейного порога J(s) >= 2 для Октета I"
description: "Побитовая инверсия b_keto -> 1 - b_keto, b_ring -> 1 - b_ring под действием R(s) = s xor 15 и прямая проверка неравенства J(s) >= 2 на всех 16 стеблях Z_16."
tags:
  - proof
  - text-proof
  - genetics
  - rumer-octet
  - watson-crick
  - dqm
status: stable
domain: genetics
sort: M
osn_kind: Proof
kind: Text
proves: claims/codon-stem-hbond-stability-and-rumer-threshold.md
file: docs/ru/making-of/vol6-biology/ch02.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T19:55:00Z"
---

1. Поскольку $\mathcal{R}(b) = b \oplus 3$ инвертирует оба бита $b_{\mathrm{ring}} \mapsto 1 - b_{\mathrm{ring}}$ и $b_{\mathrm{keto}} \mapsto 1 - b_{\mathrm{keto}}$, для любого стебля $s = (b_1, b_2) \in \mathbb{Z}_{16}$ имеем:

$$
H_{\mathrm{stem}}(s) + H_{\mathrm{stem}}(\mathcal{R}(s)) = (4 + b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}}) + (4 + 1 - b_{1,\mathrm{keto}} + 1 - b_{2,\mathrm{keto}}) \equiv 10,
$$

$$
J(s) + J(\mathcal{R}(s)) = \bigl(b_{1,\mathrm{keto}} + b_{2,\mathrm{keto}} + 1 - b_{2,\mathrm{ring}}\bigr) + \bigl(1 - b_{1,\mathrm{keto}} + 1 - b_{2,\mathrm{keto}} + b_{2,\mathrm{ring}}\bigr) \equiv 3.
$$

2. Так как сумма $J(s) + J(\mathcal{R}(s)) = 3$ нечётна, условие $J(s) \ge 2$ выбирает ровно по одному представителю из каждой из $8$ пар Румера. Прямая таблица по $s \in \{0,\dots,15\}$ даёт $J = 3$ на `CC, GC`, $J = 2$ на `UC, CU, CG, AC, GU, GG` (все $8$ стеблей Октета I), $J = 1$ на `UU, UG, CA, AU, AG, GA` и $J = 0$ на `UA, AA` (все $8$ стеблей Октета II).
3. Неравенства $3 \cdot 41 = 123 < 128$ ($\mathcal{C}_3(123) = 128 - 123 = +5 > 0$) и $4 \cdot 41 = 164 > 128$ ($\mathcal{C}_3(164) = 128 - 164 = -36 < 0$) следуют из определения кусочно-линейного ротатора на $\mathbb{Z}_{512}$.
