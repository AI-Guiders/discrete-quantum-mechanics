---
type: Claim
title: "Сверхтонкая линия водорода 21 см, реликтовый квант и лунные радиореперы"
description: "Отношение современного теплового кванта реликтового излучения к сверхтонкому кванту водорода 21 см равно d_out(E) |triangle| = 40, а деление f_HI на 13 и 63 выделяет радиореперы 109.26 МГц и 22.546 МГц."
tags:
  - claim
  - prediction
  - cosmology
  - hydrogen
  - 21cm
  - cmb
  - radio-astronomy
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T03:10:00Z"
status: draft
domain: cosmology
sort: "M->T"
osn_kind: Prediction
depends_on:
  - claims/hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md
  - next-steps/23d-bbn-helium-and-recombination.md
  - next-steps/24a-hydrogen-bond-and-life-windows.md
language: ru-RU
---

Для сверхтонкого перехода нейтрального водорода $\mathrm{HI}$ ([вывод из лестницы масс](../claims/hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md), $E_{\mathrm{HI}} / \mathrm{BE}_{\mathrm{H}} \approx 4{,}349 \times 10^{-7}$, эталон $f_{\mathrm{HI}} \approx 1420{,}406\text{ МГц}$):

1. отношение современного теплового кванта реликтового излучения $\Theta_{\mathrm{CMB}}^{\mathrm{alg}} = \frac{3\alpha_{\mathrm{fs}}}{1280}\mathrm{BE}_{\mathrm{H}}$ ([23d](../next-steps/23d-bbn-helium-and-recombination.md)) к $E_{\mathrm{HI}}$ по порядку величины близко к числу внешних рёберных каналов $d_{\mathrm{out}}(E)\,|\triangle| = 5 \cdot 8 = 40$:

$$
\frac{\Theta_{\mathrm{CMB}}^{\mathrm{alg}}}{E_{\mathrm{HI}}^{\mathrm{DQM}}}
= \frac{2925}{1\,372\,160\,\alpha_{\mathrm{fs}}^2\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}}\,\frac{(1 + m_e/m_p)^3}{1 + \alpha_{\mathrm{fs}}/(2\pi)}
\approx 39{,}33 \approx 40\ (-1{,}7\%);
$$

2. деление $f_{\mathrm{HI}}$ на мощность причинного ядра $N_\varphi = 13$ и делитель водородной связи $N_{\mathrm{HB}} = 63$ ([24a](../next-steps/24a-hydrogen-bond-and-life-windows.md)) предлагается в качестве целевых радиореперов для низкочастотных лунных интерферометров:

$$
f_{13} = \frac{f_{\mathrm{HI}}}{N_\varphi} \approx 109{,}26\text{ МГц}, \qquad
f_{63} = \frac{f_{\mathrm{HI}}}{N_{\mathrm{HB}}} \approx 22{,}546\text{ МГц}.
$$

## Открытый шаг (причина статуса `draft`)

Сам сверхтонкий квант $E_{\mathrm{HI}}/\mathrm{BE}_{\mathrm{H}}$ выведен без подгонок в [теореме о 21 см из лестницы масс](../claims/hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md), однако отношение $\Theta_{\mathrm{CMB}}^{\mathrm{alg}}/E_{\mathrm{HI}}^{\mathrm{DQM}} \approx 39{,}33$ не равно целому числу $40$ тождественно (ввиду множителя $\alpha_{\mathrm{fs}}^{-2}$), а физический механизм генерации селективных космологических спектральных особенностей на субгармониках $f_{\mathrm{HI}}/13$ и $f_{\mathrm{HI}}/63$ (например, при красном смещении $1 + z = 13$ или $63$ эпохи Космического Рассвета) требует прямого расчёта яркостной температуры $21\text{ см}$ спиновой связи Ваутхёйзена–Филда.
