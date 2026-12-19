---
type: Claim
title: "18c. Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T"
description: "Из вписанности изотропного фронта в однотактовый кубооктаэдр следует c_0 / c = 1 / kappa = sqrt(2), причём неравенство c_0 > c не допускает сверхсветовой сигнализации на макроуровне T."
status: stable
tags: [claim, theorem, two-speeds, c0-over-c, causality, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - definitions/speed-of-light-m.md
  - definitions/speed-of-light-t.md
  - claims/08a-a1-causality.md
  - claims/18b-planck-si-bridge.md
lean_ref: "lean/MtCarrier/UnifiedOperators.lean"
book_ref: "book/sources/chapters/01-carrier/sec-two-c.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T22:40:00Z"
---

# 18c. Отношение скоростей $c_0 / c = \sqrt{2}$ и запрет доступа к $c_0$ из $\mathcal{T}$

## Утверждение

В ГЦК-модели с отношением сфер кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$:

1. тактовая скорость звена $c_0$ в $\mathcal{M}$ ([определение](../definitions/speed-of-light-m.md)) и макроскопическая скорость света $c$ в $\mathcal{T}$ ([определение](../definitions/speed-of-light-t.md)) связаны жёстким геометрическим отношением

    $$
    \frac{c_0}{c} = \frac{1}{\kappa} = \sqrt{2},
    $$

    причём $\kappa$ определяется геометрией $O_2(3)$, а не является свободным параметром;
2. неравенство $c_0 > c$ **не** порождает в $\mathcal{T}$ состояний со сверхсветовой групповой скоростью $v > c$, так как наблюдатель в $\mathcal{T}$ не имеет прямого кинематического доступа к отдельному тактовому звену в $\mathcal{M}$.

## Доказательство (`TextProof`)

1. За один такт $\Delta t$ возмущение в $\mathcal{M}$ переносится по ребровым связям $O_2(3)$ длиной $\sqrt{2}$ (в единицах полуцелочисленной ГЦК-сетки) при радиусе вписанной изотропной сферы $1$, что задаёт отношение радиусов $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$. При сшивке с макроскопическим конусом ([18b](18b-planck-si-bridge.md)) $c = \kappa\,c_0$, откуда $c_0 / c = \sqrt{2}$.
2. Изотропный электромагнитный фронт, извлекаемый макроприбором после усреднения $\mathcal{B}_N$ на масштабах $\gg \Delta x$, ограничен вписанной сферой и движется со скоростью $c$. Замена $c \mapsto c_0$ при уменьшении масштаба не входит в допустимые проекции $\pi_{\mathcal{M}\to\mathcal{T}}$, поэтому макроскопический наблюдатель остаётся строго внутри светового конуса $c$.
