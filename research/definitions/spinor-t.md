---
type: Definition
title: "Спинор (сорт T)"
description: "Элемент пространства неприводимого двузначного представления группы Spin(3) ≅ SU(2) — двухкомпонентный комплексный спинор Паули, образ пары полярных дорожек при проекции M -> T."
status: stable
tags: [definition, spinor, su2, pauli, sort-t, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Definition
entity: "entities/spinor.md"
wikidata: "Q604907"
depends_on:
  - definitions/spinor-m.md
  - definitions/two-sorted-maltsev-model.md
  - operators/measurement-operator-bn.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T19:15:00Z"
---

# Спинор (сорт $\mathcal{T}$)

**Спинор в сорте $\mathcal{T}$** — элемент пространства фундаментального двузначного представления группы $\mathrm{Spin}(3) \cong \mathrm{SU}(2)$, дважды накрывающей $\mathrm{SO}(3)$ (меняющий знак при повороте на $2\pi$ и возвращающийся к исходному при $4\pi$).

При проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ пара полярных дорожек $\psi_{\mathcal{M}}$ отображается в двухкомпонентный комплексный спинор Паули:

$$
\psi_{\mathcal{T}} = \begin{pmatrix} \psi_0 \\ \psi_1 \end{pmatrix} \in \mathbb{C}^2, \qquad \psi_c = \mu_c \exp\!\left(i\,\frac{2\pi \varphi_c}{512}\right),
$$

с сохранением квадратичной нормы $\|\psi_{\mathcal{T}}\|_2^2 = \mu_0^2 + \mu_1^2$ и относительной фазы.

Прообраз в дискретном сорте $\mathcal{M}$: [Спинор (сорт $\mathcal{M}$)](spinor-m.md).
