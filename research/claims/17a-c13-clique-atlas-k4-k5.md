---
type: Claim
title: "17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)"
description: "В 13-узловом кластере C_13 = {0} ∪ O_2(3) поверхность O_2(3) не содержит 4-клик, каждая тетраэдрическая клика K_4 включает центр, а вектор клик (K_1, K_2, K_3, K_4) = (13, 36, 32, 8) даёт эйлерову характеристику chi(C_13) = 1."
status: stable
tags: [claim, theorem, c13, clique-atlas, cuboctahedron, particle-spectrum, dqm]
domain: lattice-geometry
sort: M
osn_kind: Theorem
depends_on:
  - definitions/cuboctahedron-o2-3.md
  - claims/08b-a2-locality.md
  - claims/16b-floor1-dressing-radius-and-cloud.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:00:00Z"
---

# 17a. Кликовый атлас $13$-узлового ядра $\mathcal{C}_{13}$ и отсутствие $5$-клик

## Утверждение

В $13$-узловом одетом кластере кубооктаэдра $\mathcal{C}_{13} = \{0\} \cup O_2(3)$:

1. на самой $12$-вершинной оболочке $O_2(3)$ полностью отсутствуют поверхностные $4$-клики (`countOrderedSurface4CliquesOp = 0`);
2. всякая тетраэдрическая $4$-клика $K_4$ в $\mathcal{C}_{13}$ обязана содержать центральный узел $\{0\}$, поэтому клики размерности $\ge 5$ не существуют ($K_{\ge 5}(\mathcal{C}_{13}) = 0$);
3. полная перепись клик равна $(K_1, K_2, K_3, K_4) = (13, 36, 32, 8)$ с симплициальной характеристикой Эйлера $\chi(\mathcal{C}_{13}) = K_1 - K_2 + K_3 - K_4 = 1$.
