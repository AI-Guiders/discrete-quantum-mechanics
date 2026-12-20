---
type: Solution
title: "Вычисление эйконального интеграла отклонения света"
description: "Показатель преломления n(r) = 1 + (1 + gamma_PPN) GM / (c^2 r) и тригонометрическая подстановка z = b tan phi."
status: stable
tags: [solution, integral, eikonal, light-deflection, ppn, dqm]
domain: gravity
sort: M->T
osn_kind: Solution
kind: Text
solves: "problems/eikonal-light-deflection-integral.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:25:00Z"
---

Из условия нулевого интервала $\mathrm{d}s^2 = 0$ скорость координатного луча равна $c / n(r)$, где в первом порядке по $GM/(c^2 r)$:

$$
n(r) = \sqrt{\frac{1 + h_{rr}(r)}{1 + h_{00}(r)}} \simeq 1 + \frac{1}{2}\bigl(h_{rr}(r) - h_{00}(r)\bigr) = 1 + (1 + \gamma_{\mathrm{PPN}})\,\frac{GM}{c^2 r}.
$$

Направляя невозмущённый луч вдоль оси $z$ на расстоянии $b$ от центра ($r(z) = \sqrt{b^2 + z^2}$), интегрируем поперечный градиент $\partial n / \partial b$:

$$
\theta_{\mathrm{def}} = \int_{-\infty}^{+\infty} \frac{\partial n}{\partial b}\,\mathrm{d}z = (1 + \gamma_{\mathrm{PPN}})\,\frac{GM}{c^2}\int_{-\infty}^{+\infty} \frac{-b\,\mathrm{d}z}{(b^2 + z^2)^{3/2}}.
$$

Подстановка $z = b\tan\varphi$ ($\mathrm{d}z = b\sec^2\varphi\,\mathrm{d}\varphi$, $(b^2 + z^2)^{3/2} = b^3\sec^3\varphi$) даёт:

$$
\int_{-\infty}^{+\infty} \frac{b\,\mathrm{d}z}{(b^2 + z^2)^{3/2}} = \frac{1}{b}\int_{-\pi/2}^{\pi/2} \cos\varphi\,\mathrm{d}\varphi = \frac{2}{b}.
$$

По модулю полный угол отклонения равен:

$$
|\theta_{\mathrm{def}}| = (1 + \gamma_{\mathrm{PPN}})\,\frac{2GM}{c^2 b}.
$$
