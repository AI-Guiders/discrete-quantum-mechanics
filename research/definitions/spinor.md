---
type: Definition
title: "Спинор"
description: "Элемент пространства неприводимого двузначного представления группы вращений (Spin(3) ≅ SU(2)), представленный в сорте M парой полярных дорожек на Z_512, а в сорте T — двухкомпонентным спинором Паули."
status: stable
tags: [definition, spinor, su2, pauli, maltsev-model, dqm]
domain: quantum-dynamics
sort: M|T
osn_kind: Definition
wikidata: "Q604907"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - claims/04a-z512-phase-ring.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T17:45:00Z"
---

# Спинор

**Спинор** (в трёхмерном евклидовом пространстве) — элемент пространства фундаментального представления спинорной группы $\mathrm{Spin}(3) \cong \mathrm{SU}(2)$, дважды накрывающей группу вращений $\mathrm{SO}(3)$: при полном пространственном повороте на угол $2\pi$ спинор меняет знак ($\psi \mapsto -\psi$) и возвращается в исходное состояние лишь при повороте на $4\pi$.

В двусортной математической модели $\mathfrak{A} = \langle \mathcal{M}, \mathcal{T}; \pi_{\mathcal{M}\to\mathcal{T}}, \iota_{\mathcal{T}\to\mathcal{M}} \rangle$ ([определение](two-sorted-maltsev-model.md)) спинор представляется в обоих сортах:

## 1. В дискретном сорте $\mathcal{M}$

В ячейке с $9$-битным фазовым кольцом $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) спинор задаётся парой полярных дорожек:

$$
\psi_{\mathcal{M}} = \bigl((\mu_0, \varphi_0),\; (\mu_1, \varphi_1)\bigr), \qquad \mu_0, \mu_1 \in \mathbb{Z}_{\ge 1}, \quad \varphi_0, \varphi_1 \in \mathbb{Z}_{512},
$$

где полуоборот $\Phi_{\mathrm{Pauli}} = 256$ тиков соответствует фазовому множителю $-1$ ($e^{i\pi} = -1$), а в кольцевых декартовых дорожках $u, v \in \mathbb{Z}_{2^b}$ инвариантом поворота служит кольцевой квадрат $q(z) := (u^2 + v^2) \bmod 2^b$.

## 2. В сорте макроприбора $\mathcal{T}$

При рациональной проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ на шкалу макроприбора пара дорожек отображается в двухкомпонентный комплексный спинор Паули:

$$
\psi_{\mathcal{T}} = \begin{pmatrix} \psi_0 \\ \psi_1 \end{pmatrix} \in \mathbb{C}^2, \qquad \psi_c = \mu_c \exp\!\left(i\,\frac{2\pi \varphi_c}{512}\right),
$$

с сохранением квадратичной нормы $\|\psi_{\mathcal{T}}\|_2^2 = \mu_0^2 + \mu_1^2$ и относительной фазы.
