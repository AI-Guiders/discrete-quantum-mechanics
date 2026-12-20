---
type: Operator
title: "Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)"
description: "Сдвинутое деление с остатком на 512, расщепляющее рёберную кограницу (d_0 phi)_e = 512 k_e + A_e на дискретный корпускулярный перенос ветви k_e и интерферирующий волновой остаток A_e."
status: stable
tags: [operator, holonomy, branch-quotient, wave-particle-duality, z512, dqm]
domain: electrodynamics
sort: M
osn_kind: Operator
signature: "Z -> Z x (-256, 256]"
depends_on:
  - claims/04a-z512-phase-ring.md
  - definitions/cuboctahedron-o2-3.md
  - operators/coboundary-operators.md
file:
  - "lean/MtCarrier/HolonomyMaxwell.lean"
  - "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-argon
  at: "2026-12-20T13:00:00Z"
---

# Оператор евклидова расщепления голономии

**Оператор евклидова расщепления голономии** $\mathcal{Q}_{512} : \mathbb{Z} \to \mathbb{Z} \times (-256, +256]$ сопоставляет целочисленной когранице фазы $\delta_e = (d_0 \varphi)_e = \varphi(y) - \varphi(x)$ ([оператор $d_0$](coboundary-operators.md)) на ориентированном ребре $e = (x \to y)$ единственную пару $(k_e, A_e)$ сдвинутого деления на период кольца $N_{\mathrm{ring}} = 512$ ([04a](../claims/04a-z512-phase-ring.md)):

$$
\delta_e = 512\,k_e + A_e, \qquad
k_e = \left\lfloor \frac{\delta_e + 255}{512} \right\rfloor \in \mathbb{Z}, \qquad
A_e = \delta_e - 512\,k_e \in (-256, +256].
$$

## Два сопряжённых физических канала

1. **Волновой остаток $A_e$ (`edgeConnection`):** кратчайшая ориентированная дуга на циферблате $\mathbb{Z}/512\mathbb{Z}$, инвариантная относительно калибровочного сдвига $\varphi \mapsto \varphi + c$ и антисимметричная при обращении ребра ($A_{-e} = -A_e$ при $|A_e| < 256$).
2. **Частное переноса ветви $k_e$ (`branchQuotient`):** целочисленный счётчик пересечений полуоборота Паули $|A_e| = 256$ ($k_e \in \{-1, 0, +1\}$ для однооборотных разностей $\delta_e \in (-512, 512)$), кограница которого на плакете $(d_1 A)_f = -512\,(d_1 k)_f = 512\,n_f$ задаёт неделимые топологические кванты магнитного потока и заряда.
