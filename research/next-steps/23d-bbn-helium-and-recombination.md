---
type: Claim
title: Первичный гелий BBN (Y_p = 51/208) и температура рекомбинации (3/160)
description: "Замкнутые рациональные операторы первичного нуклеосинтеза гелия-4 (Y_p^(0) = 1/4, Y_p = 51/208) и эпохи рекомбинации (Theta_rec / E_Ry = 3/160)."
tags:
  - claim
  - hypothesis
  - cosmology
  - bbn
  - helium
  - recombination
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:00:00Z"
status: draft
domain: cosmology
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/17e-weak-decay-channels-without-pi3.md
language: ru-RU
---

В космологическом секторе $\mathcal{T}$ массовая доля первичного гелия-4 (BBN) и отношение температуры отцепления реликтового излучения к энергии Ридберга сопоставляются рациональным дробям от инвариантов $O_2(3)$:

$$
Y_p^{(0)} = \frac{1}{d_{\mathrm{in}}(\square)} = \frac{1}{4}, \qquad
Y_p = \frac{d_{\mathrm{in}}(\square)\,N_\varphi - 1}{d_{\mathrm{in}}(\square)^2\,N_\varphi} = \frac{51}{208} \approx 0{,}24519, \qquad
\frac{\Theta_{\mathrm{rec}}}{E_{\mathrm{Ry}}} = \frac{d}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,|\triangle|} = \frac{3}{160} = 0{,}01875.
$$

## Открытый шаг и проверка по уравнению Саха (причина статуса `draft`)

1. Алгебраически $Y_p^{(0)} = \frac{2(n/p)}{1 + n/p} = \frac{1}{4}$ эквивалентно $n/p = \frac{1}{7}$, однако само отношение заморозки $n/p = e^{-\Delta m_{np}/T_f} \approx 1/7$ и поправка распада свободных нейтронов до дейтериевого окна ($51/208$) требуют кинетического вывода из слабых скоростей $\Gamma_{n\leftrightarrow p}(T)$ и темпа расширения пузыря.
2. Численное решение уравнения ионизационного равновесия Саха при $\eta_B = \frac{45}{208}\alpha_{\mathrm{fs}}^4 = 6{,}135 \times 10^{-10}$ даёт $\Theta/\mathrm{BE}_{\mathrm{H}} = 0{,}02383$ ($3762\text{ К}$) при $x_e = 0{,}5$, $0{,}02178$ ($3439\text{ К}$) при $x_e = 0{,}1$ и остаточную ионизацию $x_e \approx 2{,}87 \times 10^{-3}$ при $\Theta/\mathrm{BE}_{\mathrm{H}} = 3/160$ ($2960\text{ К}$, поверхность последнего рассеяния Пиблса с задержкой Лайман-$\alpha$). При этом логарифмический энтропийный делитель $\frac{5}{2}\ln(1/\eta_B) \approx 53{,}030$ близок к $\frac{160}{3} \approx 53{,}333$ с точностью $0{,}57\%$, но содержит трансцендентный логарифм $\ln(1/\alpha_{\mathrm{fs}})$, поэтому рациональная дробь $3/160$ является алгебраической аппроксимацией, а не точным тождеством равновесия Саха.
