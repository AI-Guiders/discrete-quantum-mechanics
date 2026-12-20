---
type: Proof
title: "Текстовое доказательство gamma_PPN = 1 и отклонения света"
description: "Прямой расчёт тензора второго момента O_2(3), равенство |h_rr| = |h_00| = 2 epsilon(R) и интегрирование эйконального угла отклонения 4GM/(c^2 b)."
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
  at: "2026-12-20T07:35:00Z"
---

1. **Тензорное тождество кубооктаэдра $O_2(3)$:** $12$ единичных направлений оболочки $O_2(3)$ распадаются на три четвёрки вида $(\pm 1, \pm 1, 0)/\sqrt{2}$, $(\pm 1, 0, \pm 1)/\sqrt{2}$, $(0, \pm 1, \pm 1)/\sqrt{2}$. Для диагональных компонент ($i = j$) ненулевой вклад вносят $8$ векторов с $\hat e_i^2 = 1/2$, а для недиагональных ($i \ne j$) $4$ вектора дают знаки $(+1, -1, -1, +1)/2$, сумма которых равна $0$:

    $$
    \sum_{e \in O_2(3)} (\hat e)_i(\hat e)_j = 4\,\delta_{ij} = \frac{|O_2(3)|}{d}\,\delta_{ij} = d_{\mathrm{in}}(\square)\,\delta_{ij}.
    $$

2. **Равенство пространственной деформации и задержки такта ($\gamma_{\mathrm{PPN}} = 1$):** для статического сферически-симметричного профиля продольной деформации $\varepsilon_e = \varepsilon(R) = GM / (c^2 R)$ усреднённый по звезде пространственный тензор метрического возмущения равен:

    $$
    h_{ij}^{(\mathrm{static})}(R) = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,(\hat e)_i(\hat e)_j = \frac{6}{12}\cdot 4\,\varepsilon(R)\,\delta_{ij} = +2\varepsilon(R)\,\delta_{ij}.
    $$

    Сравнивая радиальную компоненту $h_{rr}(R) = +2\varepsilon(R)$ с временно́й задержкой такта $h_{00}(R) = -2\varepsilon(R)$ в метрике $\mathrm{d}s^2 = -(1 + h_{00})c^2\mathrm{d}t^2 + (1 + h_{rr})\mathrm{d}\mathbf{x}^2$, получаем постньютоновский параметр $\gamma_{\mathrm{PPN}} = h_{rr} / |h_{00}| = 1$.
3. **Интеграл отклонения света:** в изотропной слабой метрике эффективный показатель преломления для нулевого луча ($\mathrm{d}s^2 = 0$) равен

    $$
    n(r) = \sqrt{\frac{1 + h_{rr}(r)}{1 + h_{00}(r)}} \simeq 1 + \frac{1}{2}\bigl(h_{rr}(r) - h_{00}(r)\bigr) = 1 + (1 + \gamma_{\mathrm{PPN}})\,\frac{GM}{c^2 r}.
    $$

    Интегрирование поперечного градиента $\partial n / \partial b$ вдоль прямого прицельного луча $r(z) = \sqrt{b^2 + z^2}$ даёт угол отклонения:

    $$
    \theta_{\mathrm{def}} = \int_{-\infty}^{+\infty} \frac{\partial n}{\partial b}\,\mathrm{d}z = (1 + \gamma_{\mathrm{PPN}})\,\frac{GM}{c^2}\int_{-\infty}^{+\infty} \frac{b\,\mathrm{d}z}{(b^2 + z^2)^{3/2}} = (1 + \gamma_{\mathrm{PPN}})\,\frac{2GM}{c^2 b} = \frac{d_{\mathrm{in}}(\square)\,GM}{c^2 b} = \frac{4GM}{c^2 b}.
    $$
