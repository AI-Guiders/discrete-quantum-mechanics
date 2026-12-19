---
type: Claim
title: "02a. Двусортная алгебраическая система по А. И. Мальцеву (M -> T)"
description: "Природа едина и не делится на «носители»; на два сорта <M, T> делится исключительно математическая модель, связывающая дискретную решётку конечных регистров M с континуальной макропроекцией T через рациональное отображение Вейерштрасса и ретракцию."
status: stable
tags: [claim, theorem, model-theory, maltsev, m-to-t, weierstrass, dqm]
domain: model-theory
osn_kind: Theorem
depends_on:
  - claims/02-no-external-memory-and-finite-register.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:30:00Z"
---

# 02a. Двусортная алгебраическая система по А. И. Мальцеву

## Утверждение

Физическая природа $\mathfrak{U}$ едина и не содержит никаких отдельных «носителей»; разделение на два сорта в смысле теории моделей А. И. Мальцева относится исключительно к математическому описанию:

$$
\mathfrak{A} = \langle \mathcal{M},\ \mathcal{T};\ \pi_{\mathcal{M}\to\mathcal{T}},\ \iota_{\mathcal{T}\to\mathcal{M}} \rangle,
$$

где $\mathcal{M}$ — сорт дискретных конечных регистров, $\mathcal{T}$ — сорт гладких макроскопических показаний прибора, а $\pi_{\mathcal{M}\to\mathcal{T}}$ и $\iota_{\mathcal{T}\to\mathcal{M}}$ — взаимно согласованные рациональная проекция Вейерштрасса и линейная ретракция.

## Доказательство (`TextProof`)

1. По [01](01-no-external-observer.md) и [02](02-no-external-memory-and-finite-register.md) всякая физическая система $\mathfrak{U}$ состоит из неделимых ячеек с конечными регистрами, включая любой макроскопический измерительный прибор, который сам образован конечным числом $N_{\mathrm{scale}}$ ячеек.
2. Показания макроприбора, усредняющего большое число $N_{\mathrm{scale}}$ дискретных тактов и ячеек, удобно записывать в гладких непрерывных полях $\mathcal{T}$, но сами эти поля не являются самостоятельной субстанцией и не требуют хранения бесконечных двоичных хвостов в $\mathbb{R}$.
3. Переход из дискретного сорта $\mathcal{M}$ в континуальную проекцию $\mathcal{T}$ и обратно осуществляется рациональной параметризацией Вейерштрасса со строго положительным знаменателем и линейной ретракцией:

    $$
    \pi_{\mathcal{M}\to\mathcal{T}} : \mathcal{M} \to \mathcal{T}, \qquad \iota_{\mathcal{T}\to\mathcal{M}} : \mathcal{T} \to \mathcal{M}, \qquad \iota_{\mathcal{T}\to\mathcal{M}} \circ \pi_{\mathcal{M}\to\mathcal{T}} = \mathrm{id}_{\mathcal{M}},
    $$

    полностью выражаемыми в целочисленной арифметике регистров $\mathcal{M}$ без выхода в $\mathbb{R}$.
