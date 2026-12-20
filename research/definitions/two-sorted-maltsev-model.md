---
type: Definition
title: "Двусортная алгебраическая система по А. И. Мальцеву (M -> T)"
description: "Математическая модель A = <M, T; pi, iota>, связывающая сорт дискретных конечных регистров M и сорт гладких макропоказаний T через рациональную проекцию и линейную ретракцию."
status: stable
tags: [definition, model-theory, maltsev, two-sorted, dqm]
domain: model-theory
sort: M|T
osn_kind: Definition
wikidata: "Q205464"
depends_on:
  - claims/01-no-external-observer.md
  - claims/02b-finite-cell-register.md
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T17:05:00Z"
---

# Двусортная алгебраическая система по А. И. Мальцеву ($\mathcal{M} \to \mathcal{T}$)

**Двусортная алгебраическая система (модель) $\mathfrak{A}$** в смысле А. И. Мальцева — алгебраическая структура с двумя носителями-сортами и парой структурно-согласованных отображений:

$$
\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle,
$$

где:

- $\mathcal{M}$ — **сорт дискретных конечных регистров** элементарных ячеек ([02b](../claims/02b-finite-cell-register.md));
- $\mathcal{T}$ — **сорт макропоказаний прибора**, усредняющего $N_{\mathrm{scale}}$ дискретных тактов и ячеек без выхода за пределы $\mathbb{Q}$;
- $\pi_{\mathcal{M}\to\mathcal{T}} : \mathcal{M} \to \mathcal{T}$ — рациональная параметризация Вейерштрасса с общим знаменателем (проекция микросостояний в гладкую шкалу);
- $\iota_{\mathcal{T}\to\mathcal{M}} : \mathcal{T} \to \mathcal{M}$ — линейная ретракция, удовлетворяющая тождеству:

$$
\iota_{\mathcal{T}\to\mathcal{M}} \circ \pi_{\mathcal{M}\to\mathcal{T}} = \mathrm{id}_{\mathcal{M}},
$$

полностью выражаемая в целочисленной арифметике регистров $\mathcal{M}$ без обращения к $\mathbb{R}$.

> **Замечание о границах модели:** на два сорта $\mathcal{M}$ и $\mathcal{T}$ делится исключительно математическое описание $\mathfrak{A}$, тогда как сама физическая природа $\mathfrak{U}$ едина ([01](../claims/01-no-external-observer.md)).
