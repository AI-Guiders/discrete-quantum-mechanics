---
type: Definition
title: "Спинор (сорт M)"
description: "Пара полярных дорожек ((mu_0, phi_0), (mu_1, phi_1)) на 9-битном фазовом кольце Z_512 с полуоборотом Паули Phi_Pauli = 256 и кольцевым квадратом q(z)."
status: stable
tags: [definition, spinor, su2, sort-m, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Definition
entity: "entities/spinor.md"
depends_on:
  - claims/04a-z512-phase-ring.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Спинор (сорт $\mathcal{M}$)

**Спинор в сорте $\mathcal{M}$** — элемент локального состояния ячейки на $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)), задаваемый парой полярных дорожек:

$$
\psi_{\mathcal{M}} = \bigl((\mu_0, \varphi_0),\; (\mu_1, \varphi_1)\bigr), \qquad \mu_0, \mu_1 \in \mathbb{Z}_{\ge 1}, \quad \varphi_0, \varphi_1 \in \mathbb{Z}_{512},
$$

где полуоборот $\Phi_{\mathrm{Pauli}} = 256$ тиков соответствует инволюции знака ($-1$), а в кольцевых декартовых дорожках $u, v \in \mathbb{Z}_{2^b}$ инвариантом поворота служит кольцевой квадрат $q(z) := (u^2 + v^2) \bmod 2^b$.

Проекция в сорт макроприбора: [Спинор (сорт $\mathcal{T}$)](spinor-t.md).
