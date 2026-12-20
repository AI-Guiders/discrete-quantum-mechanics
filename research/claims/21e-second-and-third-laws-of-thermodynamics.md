---
type: Claim
title: "21e. Второе и третье начала термодинамики при обратимой микродинамике"
description: "Неубывание макроэнтропии Delta S_T >= 0 от огрубления B_N и перемешивания A_6 при биективности g в M, и конечный предел энтропии при T -> 0 из порога 41 и вакуумного пола mu_vac = 1."
status: stable
tags: [claim, theorem, thermodynamics, entropy, second-law, third-law, nernst, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/04b-vacuum-quantum-mu-vac.md
  - claims/09a-a5-vacuum-floor.md
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/13-bijection-and-poincare-recurrence.md
  - claims/14-measurement-commutativity-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:00:00Z"
---

# 21e. Второе и третье начала термодинамики при обратимой микродинамике

## Утверждение

1. **Второе начало термодинамики:** несмотря на строгую обратимость биективного шага $g$ в сорте $\mathcal{M}$ ([13](13-bijection-and-poincare-recurrence.md)) без потери микроинформации, фазовое перемешивание $A_6$ ([11b](11b-a6-pauli-ceiling-mixing.md)) и неинъективность оператора макроизмерения $\mathcal{B}_N$ ([14](14-measurement-commutativity-bn.md)) переводят мелкомасштабные фазовые корреляции в ненаблюдаемые в $\mathcal{T}$ степени свободы, так что макроскопическая энтропия изолированной системы не убывает:

    $$
    \Delta S_{\mathcal{T}} \ge 0.
    $$

2. **Третье начало термодинамики (теорема Нернста–Планка):** при стремлении температуры к нулю ($T \to 0$) все надпороговые возбуждения вымерзают ниже затвора дискретности $|\Phi_0| < 41$ ([11c](11c-a8-heisenberg-deadband-41.md)), оставляя единственный осциллирующий вакуумный фон $\mu_{\mathrm{vac}} = 1$ ([04b](04b-vacuum-quantum-mu-vac.md), [09a](09a-a5-vacuum-floor.md)), так что равновесная макроэнтропия стремится к конечному пределу, не зависящему от внешних параметров (в нормировке Планка $S_{\mathcal{T}} \to 0$).
