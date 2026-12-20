---
type: Claim
title: "Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512"
description: Массовое число 197 и заряд 79 единственного стабильного изотопа золота являются коэффициентами тождеств Безу для N_phi = 13 и M_hat = 97 по модулю 512.
tags:
  - claim
  - hypothesis
  - chemistry
  - nuclear-physics
  - gold-197
  - bezout
  - z512
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T16:00:00Z"
status: draft
domain: chemistry
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/15a-coulomb-force-channels-m97.md
  - claims/17a-c13-clique-atlas-k4-k5.md
language: ru-RU
---

# Следствие: фиксация изотопа золота $^{197}_{79}\mathrm{Au}_{118}$ тождествами Безу на $\mathbb{Z}_{512}$

## Утверждение

Параметры $(A, Z, N) = (197, 79, 118)$ единственного стабильного изотопа золота $^{197}_{79}\mathrm{Au}_{118}$ задаются тождествами Безу на фазовом кольце $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) относительно $N_\varphi = 13$ и $\hat M = 97$:

$$
197 \cdot 13 - 5 \cdot 512 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 1, \qquad
N = A - Z = 197 - 79 = 118 = Q_\square - Z(\mathrm{Ne}).
$$

*Открытый шаг:* проверена взаимная простота $(197, 512)$ и $(79, 512)$, но не выведено из динамики ядра, почему именно $(79, 197)$ является единственным стабильным изотопом.
