---
type: Claim
title: "15a. Теорема M_hat = 97: полное число каналов кулоновской силы"
description: "Полное число независимых каналов распределения силового импульса в однотактовом кластере O_2(3) x Z_512 равно M_hat = 1 + 12 * 8 = 97, что задаёт ведущее приближение alpha_0^-1 = 97*sqrt(2) ≈ 137.179."
status: stable
tags: [claim, theorem, m-hat-97, coulomb, alpha, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - definitions/cuboctahedron-o2-3.md
  - definitions/fine-structure-constant-m.md
lean_ref: "lean/MtCarrier/ContinuumPhysics.lean"
book_ref: "book/sources/chapters/07-alpha.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:00:00Z"
---

# 15a. Теорема $\hat M = 97$: полное число каналов кулоновской силы

## Утверждение

Полное число независимых каналов распределения силового импульса в однотактовом кластере решётки $\Lambda_{\mathrm{FCC}}$ определяется координационным числом кубооктаэдра $z = |O_2(3)|$ и отношением сфер $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}}$ ($\kappa^{-6} = |\triangle| = \mathrm{mod\_bits} - 1$):

$$
\hat M = 1 + z\,(\mathrm{mod\_bits} - 1) = 1 + z\,|\triangle| = 1 + \frac{z}{\kappa^6}.
$$

В $d = 3$ ($z = 12$, $\kappa = 1/\sqrt{2}$, $|\triangle| = 8$) это даёт $\hat M = 1 + 12 \times 8 = 97$.

## Доказательство (`TextProof`)

1. В $9$-битном фазовом регистре $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) один старший бит занят индикатором топологического ядра ($b = 1$), что даёт $1$ центральное место удержания импульса.
2. На каждом из оставшихся $\mathrm{mod\_bits} - 1 = 8$ иерархических битов передача потока в пространство осуществляется по $z = 12$ рёбрам кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)), что даёт $12 \times 8 = 96$ периферийных каналов.
3. Суммарно $\hat M = 1 + 96 = 97$. При сферическом разведении потока на шаге $N \in \mathbb{N}$ сила между единичными зарядами равна $F = F_{\mathrm{prim}} / (\hat M\,N^2)$, а учёт отношения сфер кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$ даёт ведущее сферическое приближение $\alpha_0 = \kappa/\hat M$, откуда $\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$.
