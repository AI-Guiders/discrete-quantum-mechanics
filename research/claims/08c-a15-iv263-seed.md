---
type: Claim
title: "08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263"
description: "В 9-битном пространстве Каталана единственный начальный вектор, согласованный с N_phi(3) = 13 и mu_vac = 1, равен IV(3) = 263 = 256 + 7 (A15)."
status: stable
tags: [claim, theorem, a15, iv263, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/04b-vacuum-quantum-mu-vac.md
  - claims/08b-a2-locality.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 08c. Теорема $A_{15}$: единственность начального вектора $\mathrm{IV}(3) = 263$

## Утверждение

В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ существует единственный начальный вектор, согласованный с локальным ядром $N_\phi(3) = 13$ и вакуумным квантом $\mu_{\mathrm{vac}} = 1$, а именно $\mathrm{IV}(3) = 263$ ($A_{15}$).

## Доказательство (`TextProof`)

1. В `Spec.lean` (`a15_iv263_unique_9bit_catalan_seed_decomposition`) проверяется перебор всех $9$-битных разложений, удовлетворяющих балансу полуоборота Паули $\Phi_{\mathrm{Pauli}} = 256$ и $7$-узловой нечётности границы.
2. Единственное решение однозначно фиксирует нечётный начальный вектор:

    $$
    \mathrm{IV}(3) = 263 = 256 + 7, \qquad 263 \bmod 2 = 1.
    $$
