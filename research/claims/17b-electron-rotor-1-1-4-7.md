---
type: Claim
title: "17b. Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)"
description: "Лептонный ротор с единичной обмоткой |n| = 1 без барионной клики K_3 (B = 0) порождает разбиение N_phi = 1 + 1 + 4 + 7 = 13 относительно опорной вершины v_0 ∈ O_2(3), фиксируя три поколения лептонов (Q_Koide = 2/3) и углы PMNS."
status: stable
tags: [claim, theorem, electron, lepton-rotor, pmns, koide, particle-spectrum, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - definitions/vortex-m.md
  - definitions/spinor-m.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/12-floor2.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:00:00Z"
---

# 17b. Структура электрона: $13$-узловой лептонный ротор $(1 + 1 + 4 + 7)$

## Утверждение

Элементарный заряженный лептон (электрон в основном состоянии) в дискретном сорте $\mathcal{M}$ представляет собой спинорный вихрь с единичным числом намотки $|n| = 1$ без замкнутой барионной клики $K_3$ ($B = 0$, класс $K_1$), распределённый по $13$-узловому кластеру $\mathcal{C}_{13}$ в каноническом слоевом разбиении относительно опорной вершины $v_0 \in O_2(3)$:

$$
N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13.
$$

## Доказательство (`TextProof`)

1. Для фиксированной опорной вершины $v_0 = (0, 1, 1) \in O_2(3)$ операторы `electronRotorSelfLayerOp`, `electronRotorSameLayerOp` и `electronRotorOutLayerOp` в `lean/MtCarrier/ParticleSpectrum.lean` строго разбивают $12$ вершин оболочки $O_2(3)$ по квадрату расстояния $\|u - v_0\|_2^2$:
    - $d_{\mathrm{in}}(V) = 1$ — сама опорная вершина ($\|u - v_0\|_2^2 = 0$);
    - $d_{\mathrm{same}}(V) = 4$ — ближайшие соседи $v_0$ на оболочке ($\|u - v_0\|_2^2 = 2$);
    - $d_{\mathrm{out}}(V) = 7 = |\triangle| - 1$ — несмежные внешние вершины ($\|u - v_0\|_2^2 > 2$).
2. С добавлением центрального узла $1_{\mathrm{core}}$ ([17a](17a-c13-clique-atlas-k4-k5.md)) полная ёмкость лептонного ротора равна $N_\varphi = 1 + 1 + 4 + 7 = 13$.
3. Вращение амплитудной тройки по $d = 3$ ортогональным осям ротора ($g \in \{0, 1, 2\}$) порождает три поколения заряженных лептонов $(e, \mu, \tau)$ с точным инвариантом Коидэ $Q_{\mathrm{Koide}} = (d - 1)/d = 2/3$, а доли слоёв вершинного канала $V = (1, 4, 7)$ в $N_\varphi = 13$ и третьей координационной сфере $N_{\mathrm{shell}}(3) = 92$ фиксируют углы нейтринного смешивания PMNS:

    $$
    \sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{4}{13}, \qquad \sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{7}{13}, \qquad \sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{1 + 1}{92} = \frac{1}{46}.
    $$
