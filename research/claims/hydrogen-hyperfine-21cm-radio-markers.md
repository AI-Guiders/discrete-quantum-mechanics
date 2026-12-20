---
type: Claim
title: "Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы"
description: "Отношение современного теплового кванта реликтового излучения к сверхтонкому кванту водорода 21 см равно d_out(E) |triangle| = 40, а деление f_HI на 13 и 63 выделяет радиореперы 109.26 МГц и 22.546 МГц."
status: draft
tags: [claim, prediction, cosmology, hydrogen, 21cm, cmb, radio-astronomy, dqm]
domain: cosmology
sort: M->T
osn_kind: Prediction
depends_on:
  - claims/hydrogen-rydberg-and-lyman-alpha.md
  - claims/24a-hydrogen-bond-and-life-windows.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T03:10:00Z"
---

Для сверхтонкого перехода нейтрального водорода $\mathrm{HI}$ ($21\text{ см}$, $f_{\mathrm{HI}} \approx 1420{,}406\text{ МГц}$, $E_{\mathrm{HI}} = h f_{\mathrm{HI}}$):

1. современный тепловой квант реликтового излучения $\Theta_{\mathrm{CMB}}$ связан с $E_{\mathrm{HI}}$ через число внешних рёберных каналов $d_{\mathrm{out}}(E)\,|\triangle| = 5 \cdot 8 = 40$:

$$
\frac{\Theta_{\mathrm{CMB}}}{E_{\mathrm{HI}}} \approx d_{\mathrm{out}}(E)\,|\triangle| = 40;
$$

2. деление $f_{\mathrm{HI}}$ на мощность причинного ядра $N_\varphi = 13$ и делитель водородной связи $N_{\mathrm{HB}} = 63$ ([24a](24a-hydrogen-bond-and-life-windows.md)) выделяет целевые радиореперы для лунных интерферометров:

$$
f_{13} = \frac{f_{\mathrm{HI}}}{N_\varphi} \approx 109{,}26\text{ МГц}, \qquad
f_{63} = \frac{f_{\mathrm{HI}}}{N_{\mathrm{HB}}} \approx 22{,}546\text{ МГц}.
$$

*Открытый шаг:* вывести коэффициент $40$ и $f_{\mathrm{HI}}$ напрямую из спин-спинового взаимодействия ядра и электрона в $\mathcal{C}_{13}$ (сейчас опирается на наблюдаемую $f_{\mathrm{HI}}$).
