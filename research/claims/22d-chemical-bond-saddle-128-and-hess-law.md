---
type: Claim
title: "22d. Химическая связь, седло переходного состояния |A^‡| = 128 и закон Гесса"
description: "Энергия связи и реакционный ток удовлетворяют L1-закону сохранения 128 b mu_x mu_y с седловой точкой |A^‡| = 128, а сумма энтальпии по полному циклу равна нулю."
status: stable
tags: [claim, theorem, chemistry, chemical-bond, transition-state, hess-law, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/04c-square-face-l1-identity.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T16:00:00Z"
---

# 22d. Химическая связь, седло $|A^\ddagger| = 128$ и закон Гесса

## Утверждение

Для ковалентной связи кратности $b \in \mathbb{N}$ между узлами с амплитудами $\mu_x, \mu_y$ и фазовой разностью $A \in \mathbb{Z}$ определим энергию связывания $\mathcal{E}_{\mathrm{bond}}(A) := b\,\mu_x\mu_y\,C(A)$ и реакционный ток $\mathcal{J}_{\mathrm{rxn}}(A) := b\,\mu_x\mu_y\,S(A)$. Тогда:

1. во всём фазовом кольце $\mathbb{Z}_{512}$ выполняется точный $\ell_1$-закон сохранения:

    $$
    \bigl|\mathcal{E}_{\mathrm{bond}}(A)\bigr| + \bigl|\mathcal{J}_{\mathrm{rxn}}(A)\bigr| = 128\,b\,\mu_x\mu_y,
    $$

    причём $|A| < 128$ отвечает области связывания ($C(A) > 0$), $|A^\ddagger| = Q_\square = 128$ — седловой точке переходного состояния ($C(128) = 0$, $S(128) = 128$), а $|A| > 128$ — разрыву связи ($C(A) < 0$);
2. суммарная энтальпия $\sum_{\varphi = 0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr)$ вдоль любого замкнутого каталитического цикла тождественно равна нулю (дискретный закон Гесса).
