---
type: Proof
title: "Текстовое доказательство числа каналов силы M_hat = 97"
description: "Совпадение геометрической формулы 1 + z/kappa^6 = 97 (из леммы 07b) с битовым подсчётом 1 + 12*8 = 97 и ведущее приближение alpha_0 = kappa / M_hat."
status: stable
tags: [proof, text-proof, m-hat-97, alpha, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/15a-coulomb-force-channels-m97.md"
file: "book/sources/chapters/07-alpha.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T10:20:00Z"
---

1. **Геометрический подсчёт $\hat M = 97$:** на однотактовом кубооктаэдре $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) число лучей звезды равно $z = |O_2(3)| = 12$, а по лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md) отношение вписанной и описанной сфер равно $\kappa = 1/\sqrt{2}$, откуда объёмный фактор равен $\kappa^{-6} = (\sqrt{2})^6 = 8$. Тогда геометрическое число каналов силы равно:

    $$
    \hat M = 1 + \frac{z}{\kappa^6} = 1 + 12 \cdot 8 = 97.
    $$

2. **Битовая интерпретация ($1 + 96 = 97$):** в $9$-битном регистре фазы $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) один старший бит занят индикатором топологического ядра ($b = 1$, [определение занятости](../definitions/binary-occupancy.md)), что даёт $1$ центральное место удержания импульса, а оставшиеся $\mathrm{mod\_bits} - 1 = 8$ иерархических битов передают поток по $z = 12$ рёбрам $O_2(3)$, давая $12 \times 8 = 96$ периферийных каналов.
3. **Закон $1/N^2$ и нулевое приближение $\alpha_0$:** при изотропном сферическом разведении потока от точечного заряда на шаге $N \in \mathbb{N}$ полная сила распределяется по $\hat M$ каналам пропорционально площади сферы, давая $F = F_{\mathrm{prim}} / (\hat M\,N^2)$, а отношение вписанной и описанной сфер $\kappa = 1/\sqrt{2}$ фиксирует сферическое приближение $\alpha_0 = \kappa / \hat M = 1 / (97\sqrt{2})$, откуда $\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$.
