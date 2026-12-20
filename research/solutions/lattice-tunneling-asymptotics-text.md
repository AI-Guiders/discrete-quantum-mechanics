---
type: Solution
title: "Решение уравнения затухания и асимптотики туннелирования"
description: "Отбор корня tau < 1 квадратного уравнения tau^2 - 2(1+u)tau + 1 = 0, предел ВКБ (u << 1) и логарифмический предел (u >> 1)."
status: stable
tags: [solution, asymptotics, tunneling, wkb, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Solution
kind: Text
solves: "problems/lattice-tunneling-asymptotics.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:25:00Z"
---

Умножая уравнение на $2\tau$, получаем квадратное уравнение:

$$
\tau^2 - 2(1 + u)\,\tau + 1 = 0.
$$

Поскольку произведение корней равно $1$, убывающий корень ($\tau < 1$) равен:

$$
\tau = 1 + u - \sqrt{(1 + u)^2 - 1} = \frac{1}{1 + u + \sqrt{2u + u^2}}, \qquad \kappa_{\mathrm{tun}} h_L = \ln\bigl(1 + u + \sqrt{2u + u^2}\bigr).
$$

В двух предельных режимах:

1. При слабом барьере ($u \ll 1$) разложение корня даёт $\kappa_{\mathrm{tun}} h_L = \sqrt{2u} + O(u^{3/2})$, откуда на $N$ шагах воспроизводится стандартный интеграл ВКБ:

    $$
    \tau^N \simeq \exp\!\left(-\frac{1}{\hbar}\int_B \sqrt{2m(V - E)}\,\mathrm{d}x\right).
    $$

2. При высоком барьере ($u \gg 1$) разложение даёт $\kappa_{\mathrm{tun}} h_L = \ln(2u) + O(u^{-1})$, что устраняет корневую сингулярность $\sqrt{2u}$ на одном шаге и даёт степенное убывание вероятности прохождения на $N$ шагах:

    $$
    \tau^{2N} \simeq (2u)^{-2N} \to 0.
    $$
