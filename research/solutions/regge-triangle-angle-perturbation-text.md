---
type: Solution
title: "Вывод угловой поправки Редже из теоремы косинусов"
description: "Дифференцирование cos(theta_f^(c)) = (l_a^2 + l_b^2 - l_c^2) / (2 l_a l_b) в точке равностороннего треугольника l_i = l_P."
status: stable
tags: [solution, geometry, regge-calculus, perturbation, gravity, dqm]
domain: gravity
sort: M->T
osn_kind: Solution
kind: Text
solves: "problems/regge-triangle-angle-perturbation.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:45:00Z"
---

По теореме косинусов для угла $\theta_f^{(c)}$ напротив ребра $c$:

$$
\cos\theta_f^{(c)} = \frac{\ell_a^2 + \ell_b^2 - \ell_c^2}{2\ell_a\ell_b}.
$$

Подставляя $\ell_i^2 = \ell_P^2(1 + 2\varepsilon_i + O(\varepsilon^2))$ и $\ell_a\ell_b = \ell_P^2(1 + \varepsilon_a + \varepsilon_b + O(\varepsilon^2))$, получаем:

$$
\cos\theta_f^{(c)} = \frac{1 + 2(\varepsilon_a + \varepsilon_b - \varepsilon_c)}{2(1 + \varepsilon_a + \varepsilon_b)} + O(\varepsilon^2) = \frac{1}{2} + \frac{\varepsilon_a + \varepsilon_b - 2\varepsilon_c}{2} + O(\varepsilon^2).
$$

С другой стороны, разложение $\cos\bigl(\frac{\pi}{3} + \delta\theta\bigr)$ в окрестности $\theta_0 = \frac{\pi}{3}$ даёт:

$$
\cos\left(\frac{\pi}{3} + \delta\theta\right) = \frac{1}{2} - \frac{\sqrt{3}}{2}\,\delta\theta + O(\delta\theta^2).
$$

Приравнивая линейные по $\varepsilon$ слагаемые и учитывая $\kappa^2 / \kappa_{\mathrm{hex}} = (1/2)/(\sqrt{3}/2) = 1/\sqrt{3}$, получаем:

$$
\theta_f^{(c)} = \frac{\pi}{3} + \frac{1}{\sqrt{3}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2) = \frac{\pi}{d} + \frac{\kappa^2}{\kappa_{\mathrm{hex}}}\bigl(2\varepsilon_c - \varepsilon_a - \varepsilon_b\bigr) + O(\varepsilon^2).
$$
