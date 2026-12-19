---
type: Definition
title: "Двусортная алгебраическая система по А. И. Мальцеву (M -> T)"
description: "Природа едина и не делится на «носители»; на два сорта <M, T> делится исключительно математическая модель, связывающая дискретные регистры M с гладкой макропроекцией T."
status: stable
tags: [definition, model-theory, maltsev, two-sorted, dqm]
domain: model-theory
osn_kind: Definition
depends_on:
  - claims/01-no-external-observer.md
  - claims/02b-finite-cell-register.md
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# Двусортная алгебраическая система по А. И. Мальцеву ($\mathcal{M} \to \mathcal{T}$)

Физическая природа $\mathfrak{U}$ едина и не делится на разные «носители» или субстанции. Вслед за А. И. Мальцевым на два сорта делится исключительно **математическая модель**:

$$
\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle,
$$

где:

- $\mathcal{M}$ — **сорт дискретных конечных регистров** (фундаментальная динамика на решётке, [02b](../claims/02b-finite-cell-register.md));
- $\mathcal{T}$ — **сорт гладких макропоказаний прибора**, образованного конечным числом $N_{\mathrm{scale}}$ ячеек (удобное непрерывное усреднение без выхода за пределы $\mathbb{Q}$);
- $\pi_{\mathcal{M}\to\mathcal{T}} : \mathcal{M} \to \mathcal{T}$ и $\iota_{\mathcal{T}\to\mathcal{M}} : \mathcal{T} \to \mathcal{M}$ — рациональная параметризация Вейерштрасса с общим знаменателем и линейная ретракция:

$$
\iota_{\mathcal{T}\to\mathcal{M}} \circ \pi_{\mathcal{M}\to\mathcal{T}} = \mathrm{id}_{\mathcal{M}},
$$

полностью выражаемые в целочисленной арифметике регистров $\mathcal{M}$ без обращения к $\mathbb{R}$.
