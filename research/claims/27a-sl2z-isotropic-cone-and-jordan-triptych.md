---
type: Claim
title: "27a. Изотропный дискриминантный конус и жордановы образующие в SL_2(Z)"
description: "Условие det(P~) = 1 в SL_2(Z) эквивалентно уравнению изотропного конуса в координатах (Tr/2, X, Y, T), а вдоль параболической образующей лежит семейство нильпотентных жордановых матриц."
status: stable
tags: [claim, theorem, sl2z, isotropic-cone, jordan, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/26a-constant-wronskian-and-newton-leibniz.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для унимодулярной матрицы межступенчатого перехода $\widetilde{P} \in \mathrm{SL}_2(\mathbb{Z})$ в полусуммах и полуразностях $X = \frac{\widetilde{P}_{11} - \widetilde{P}_{22}}{2}$, $Y = \frac{\widetilde{P}_{12} + \widetilde{P}_{21}}{2}$, $T = \frac{\widetilde{P}_{12} - \widetilde{P}_{21}}{2}$ условие $\det\widetilde{P} = 1$ тождественно эквивалентно уравнению изотропного конуса:

$$
\frac{1}{4}\Bigl((\operatorname{Tr}\widetilde{P})^2 - 4\Bigr) = X^2 + Y^2 - T^2,
$$

а параболическое семейство жордановых матриц с нильпотентной образующей $N_0$ второго порядка принадлежит $\mathrm{SL}_2(\mathbb{Z})$ при всех $k \in \mathbb{Z}$:

$$
\widetilde{P}_k = \mp I_2 + k\,N_0 \in \mathrm{SL}_2(\mathbb{Z}), \qquad
N_0 = \begin{pmatrix} -1 & -1 \\ 1 & 1 \end{pmatrix}, \qquad N_0^2 = 0.
$$
