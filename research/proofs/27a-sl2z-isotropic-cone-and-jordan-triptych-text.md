---
type: Proof
title: "Доказательство изотропного конуса и жорданова семейства в SL_2(Z)"
description: "Разложение определителя 2x2 через полуслед и координаты (X, Y, T) и проверка N_0^2 = 0."
status: stable
tags: [proof, text-proof, sl2z, isotropic-cone, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/27a-sl2z-isotropic-cone-and-jordan-triptych.md"
file: "books/book5-mathematics/ru/ch03.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Выражая элементы матрицы $\widetilde{P}$ через полуслед $\tau = \frac{1}{2}\operatorname{Tr}\widetilde{P}$ и координаты $(X, Y, T)$, получаем:

$$
\det\widetilde{P} = (\tau + X)(\tau - X) - (Y + T)(Y - T) = \tau^2 - X^2 - Y^2 + T^2 = 1,
$$

что равносильно $\tau^2 - 1 = X^2 + Y^2 - T^2$. Для образующей $N_0$ прямое умножение даёт $N_0^2 = 0$ и $\operatorname{Tr}(N_0) = 0$, откуда $\det(\mp I_2 + k N_0) = (\mp 1)^2 = 1$.
