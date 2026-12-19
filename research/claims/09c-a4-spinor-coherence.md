---
type: Claim
title: "09c. Теорема A4: спинорная когерентность U(1) x SU(2)"
description: "Единый 9-битный сдвиг Phi сохраняет спинорную пропорцию mu_0'*mu_1 = mu_1'*mu_0 и разность фаз (A4)."
status: stable
tags: [claim, theorem, a4, spinor, coherence, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/09b-a3-unitarity.md
  - definitions/spinor-m.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 09c. Теорема $A_4$: спинорная когерентность $U(1) \times SU(2)$

## Утверждение

Эволюция одним $9$-битным словом $\Phi \in \mathbb{Z}_{512}$ сохраняет пропорцию амплитуд и разность фаз между компонентами [спинора](../definitions/spinor-m.md) ($A_4$).

## Доказательство (`TextProof`)

1. В [09b](09b-a3-unitarity.md) обе компоненты полярного регистра сдвигаются одним и тем же элементом $\Phi \in \mathbb{Z}_{512}$ (`a3_a4_from_single_9bit_catalan_word_action`), что даёт:

    $$
    \mu_0' \mu_1 = \mu_1' \mu_0, \qquad \varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}.
    $$

2. Обратно, в $\mathbb{Z}^4$ при $\mu_c, \mu_c' \ge 1$ система из [09b](09b-a3-unitarity.md) и этих двух равенств однозначно фиксирует полярный шаг без амплитудного дрейфа ($\mu_0'=\mu_0,\ \mu_1'=\mu_1,\ \Delta\varphi_0 \equiv \Delta\varphi_1 \equiv \Phi \pmod{512}$).
