---
type: Problem
title: "Задача: множитель затухания на решётке и асимптотики туннелирования"
description: "Решить уравнение (tau + tau^-1)/2 - 1 = u для убывающей ветви tau in (0, 1) и найти асимптотики при u << 1 (ВКБ) и u >> 1 (логарифмическая)."
status: stable
tags: [problem, asymptotics, tunneling, wkb, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Problem
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:25:00Z"
---

Найти решение $\tau = e^{-\kappa_{\mathrm{tun}} h_L} \in (0, 1)$ уравнения дисперсии внутри потенциального барьера

$$
\frac{\tau + \tau^{-1}}{2} - 1 = u \qquad (u > 0)
$$

и определить асимптотическое поведение коэффициента прохождения $\tau^N$ на барьере толщины $L = N h_L$ в предельных случаях $u \ll 1$ и $u \gg 1$.
