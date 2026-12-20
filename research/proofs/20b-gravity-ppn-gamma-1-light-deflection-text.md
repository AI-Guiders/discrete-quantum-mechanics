---
type: Proof
title: "Текстовое доказательство gamma_PPN = 1 и отклонения света"
description: "Тензорное тождество кубооктаэдра O_2(3), равенство |h_rr| = |h_00| = 2 epsilon(R) и ссылка на задачу вычисления эйконального интеграла отклонения света."
status: stable
tags: [proof, text-proof, gravity, ppn, light-deflection, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/20b-gravity-ppn-gamma-1-light-deflection.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T12:05:00Z"
---

Двенадцать единичных направлений оболочки $O_2(3)$ распадаются на три четвёрки вида $(\pm 1, \pm 1, 0)/\sqrt{2}$, $(\pm 1, 0, \pm 1)/\sqrt{2}$, $(0, \pm 1, \pm 1)/\sqrt{2}$. Для диагональных компонент ($i = j$) ненулевой вклад вносят $8$ векторов с $\hat e_i^2 = 1/2$, а для недиагональных ($i \ne j$) суммы знаков попарно сокращаются, что даёт точное тензорное тождество:

$$
\sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = 4\,\delta_{ij} = \frac{|O_2(3)|}{d}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij}.
$$

Для статического сферически-симметричного профиля деформации $\varepsilon_e = \varepsilon(R) = GM / (c^2 R)$ усреднённый по звезде пространственный тензор метрического возмущения равен:

$$
h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
$$

Сравнивая радиальную компоненту $h_{rr}(R) = +2\varepsilon(R)$ с временно́й задержкой такта $h_{00}(R) = -2\varepsilon(R)$, получаем $\gamma_{\mathrm{PPN}} = h_{rr} / |h_{00}| = 1$.

Полный угол отклонения нулевого луча в полученной изотропной слабой метрике вычислен в задаче [эйконального интеграла отклонения света](../problems/eikonal-light-deflection-integral.md) и при $\gamma_{\mathrm{PPN}} = 1$ даёт точное эйнштейновское значение:

$$
\theta_{\mathrm{def}} = (1 + \gamma_{\mathrm{PPN}})\,\frac{2GM}{c^2 b} = \frac{d_{\mathrm{in}}(\square)\,GM}{c^2 b} = \frac{4GM}{c^2 b}.
$$
