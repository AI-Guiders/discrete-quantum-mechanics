---
type: Proof
title: "Текстовое доказательство числа каналов силы M_hat = 97"
description: "1 центральный бит занятости (b = 1) и 8 иерархических бит по 12 рёбрам O_2(3)."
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
  at: "2026-12-20T04:00:00Z"
---

1. В $9$-битном фазовом регистре $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) один старший бит занят индикатором топологического ядра ($b = 1$), что даёт $1$ центральное место удержания импульса.
2. На каждом из оставшихся $\mathrm{mod\_bits} - 1 = 8$ иерархических битов передача потока в пространство осуществляется по $z = 12$ рёбрам кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)), что даёт $12 \times 8 = 96$ периферийных каналов.
3. Суммарно $\hat M = 1 + 96 = 97$. При сферическом разведении потока на шаге $N \in \mathbb{N}$ сила между единичными зарядами равна $F = F_{\mathrm{prim}} / (\hat M\,N^2)$, а учёт отношения сфер кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$ даёт ведущее сферическое приближение $\alpha_0 = \kappa/\hat M$, откуда $\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$.
