---
type: Claim
title: "L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128"
description: "Энергия связывания и реакционный ток удовлетворяют L1-тождеству |E_bond(A)| + |J_rxn(A)| = 128 b mu_x mu_y с седловой точкой при |A^‡| = 128."
status: stable
tags: [claim, theorem, chemistry, chemical-bond, transition-state, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/04c-square-face-l1-identity.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:35:00Z"
---

Для ковалентной связи кратности $b \in \mathbb{N}$ между узлами с амплитудами $\mu_x, \mu_y$, энергией связывания $\mathcal{E}_{\mathrm{bond}}(A) := b\,\mu_x\mu_y\,C(A)$ и реакционным током $\mathcal{J}_{\mathrm{rxn}}(A) := b\,\mu_x\mu_y\,S(A)$ на кольце $\mathbb{Z}/512\mathbb{Z}$ выполняется точный $\ell_1$-закон сохранения:

$$
\bigl|\mathcal{E}_{\mathrm{bond}}(A)\bigr| + \bigl|\mathcal{J}_{\mathrm{rxn}}(A)\bigr| = 128\,b\,\mu_x\mu_y,
$$

где $|A| < 128$ отвечает связыванию ($C(A) > 0$), $|A^\ddagger| = Q_\square = 128$ — седловой точке переходного состояния ($C(128) = 0, S(128) = 128$), а $|A| > 128$ — разрыву связи ($C(A) < 0$).
