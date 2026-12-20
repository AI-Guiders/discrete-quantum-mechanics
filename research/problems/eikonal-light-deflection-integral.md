---
type: Problem
title: "Задача: эйкональный интеграл гравитационного отклонения света"
description: "Вычислить угол отклонения нулевого луча в слабой изотропной метрике с показателем преломления n(r) = 1 + (1 + gamma_PPN) GM / (c^2 r) на прицельном параметре b."
status: stable
tags: [problem, integral, eikonal, light-deflection, ppn, dqm]
domain: gravity
sort: M->T
osn_kind: Problem
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:00:00Z"
---

# Задача: эйкональный интеграл гравитационного отклонения света

## Постановка задачи

В слабой изотропной метрике $\mathrm{d}s^2 = -(1 + h_{00})c^2\mathrm{d}t^2 + (1 + h_{rr})\mathrm{d}\mathbf{x}^2$ с $h_{00} = -2GM/(c^2 r)$ и $h_{rr} = 2\gamma_{\mathrm{PPN}}\,GM/(c^2 r)$ найти эффективный показатель преломления $n(r)$ и вычислить полный угол отклонения луча света на прицельном параметре $b \gg GM/c^2$.

## Решение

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
