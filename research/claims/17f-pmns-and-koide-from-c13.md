---
type: Claim
title: "17f. Углы смешивания PMNS и инвариант Коидэ из слоёв C_13"
description: "Разбиение 13-узлового кластера (1 + 1 + 4 + 7) и третьей координационной сферы N_shell(3) = 92 фиксируют углы нейтринного смешивания PMNS (4/13, 7/13, 1/46), а 3 оси ротора дают Q_Koide = (d - 1)/d = 2/3."
status: stable
tags: [claim, theorem, pmns, neutrino, koide, standard-model, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/17b-electron-rotor-1-1-4-7.md
lean_ref: "lean/MtCarrier/ParticleSpectrum.lean"
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:15:00Z"
---

# 17f. Углы смешивания PMNS и инвариант Коидэ из слоёв $\mathcal{C}_{13}$

## Утверждение

Слоевое разбиение $N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13$ ([17b](17b-electron-rotor-1-1-4-7.md)) и третья координационная сфера ГЦК-решётки ($N_{\mathrm{shell}}(3) = 92$) фиксируют три угла смешивания нейтрино PMNS и инвариант Коидэ заряженных лептонов:

$$
\sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{4}{13} \approx 0{,}3077, \qquad
\sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{7}{13} \approx 0{,}5385, \qquad
\sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{1 + 1}{92} = \frac{1}{46} \approx 0{,}02174, \qquad
Q_{\mathrm{Koide}} = \frac{d - 1}{d} = \frac{2}{3}.
$$

## Вывод (`TextProof`, по `06-si-sm.tex`)

1. Отношения мощностей слоёв $d_{\mathrm{same}}(V) = 4$ и $d_{\mathrm{out}}(V) = 7$ из [17b](17b-electron-rotor-1-1-4-7.md) к полной ёмкости $N_\varphi = 13$ напрямую дают $\sin^2\theta_{12} = 4/13$ (PDG: $0{,}307 \pm 0{,}013$) и $\sin^2\theta_{23} = 7/13$ (PDG: $0{,}546 \pm 0{,}021$).
2. Реакторный угол смешивания $\sin^2\theta_{13}$ равен отношению центральной пары $(1_{\mathrm{core}} + d_{\mathrm{in}}(V) = 2)$ к полной ёмкости третьей координационной сферы $N_{\mathrm{shell}}(3) = 92$, что даёт $2/92 = 1/46 \approx 0{,}02174$ (PDG: $0{,}0220 \pm 0{,}0007$).
3. По $d = 3$ ортогональным осям ротора ($g \in \{0, 1, 2\}$) три поколения лептонов $(e, \mu, \tau)$ удовлетворяют соотношению Коидэ $Q_{\mathrm{Koide}} = (d - 1)/d = 2/3$.
