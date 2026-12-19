---
type: Claim
title: "18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)"
description: "При отождествлении dh = l_P коэффициент кубооктаэдра kappa = 1/sqrt(2) связывает такт автомата dt = kappa * t_P, энергию E_0 = kappa * E_P и скорость света c = kappa * c_0 с единицами СИ."
status: stable
tags: [claim, theorem, si-bridge, planck-units, natural-units, kappa, dqm]
domain: electrodynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/18a-natural-units-ladder.md
  - definitions/cuboctahedron-o2-3.md
  - definitions/fine-structure-constant-t.md
  - operators/measurement-operator-bn.md
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T22:20:00Z"
---

# 18b. Планковская сшивка естественных единиц с системой СИ

## Утверждение

При отождествлении шага решётки с планковской длиной $dh := \ell_P$ геометрический коэффициент вписанной и описанной сфер однотактового кубооктаэдра $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$ однозначно связывает естественные масштабы дискретного сорта $\mathcal{M}$ с единицами системы СИ в $\mathcal{T}$:

$$
dt = \kappa\,t_P = \frac{t_P}{\sqrt{2}}, \qquad
E_0 = \kappa\,E_P = \frac{E_P}{\sqrt{2}}, \qquad
c = \kappa\,c_0 \implies c_0 = \sqrt{2}\,c.
$$

## Доказательство (`TextProof`)

1. На ГЦК-решётке $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) изотропный сферический фронт вписан в однотактовый кубооктаэдр с отношением радиусов $\kappa = 1/\sqrt{2}$. Поэтому макроскопическая скорость света $c$ меньше тактовой скорости переноса по ребру $c_0 = \ell_P/dt$ в $\sqrt{2}$ раз: $c = \kappa\,c_0$.
2. Отсюда истинный такт автомата равен $dt = \ell_P / c_0 = \kappa\,(\ell_P/c) = \kappa\,t_P$, а первичный квант энергии равен $E_0 = \frac{\mathcal{A}_0}{dt} = \frac{\hbar/2}{t_P/\sqrt{2}} = \frac{1}{\sqrt{2}}\,\frac{\hbar}{t_P} = \kappa\,E_P$, что воспроизводит все размерности СИ $(\mathrm{L}, \mathrm{T}, \mathrm{M})$ через $(\ell_P, dt, \mathcal{A}_0)$ ([18a](18a-natural-units-ladder.md)).
3. Постоянная тонкой структуры $\alpha_{\mathrm{fs}}$ при этом остаётся безразмерной ($[\alpha_{\mathrm{fs}}] = 1$), а элементарный заряд $e_0$ ([определение](../definitions/fine-structure-constant-t.md)) играет роль переводного множителя от целого числа намотки $n \in \mathbb{Z}$ к кулонам.
