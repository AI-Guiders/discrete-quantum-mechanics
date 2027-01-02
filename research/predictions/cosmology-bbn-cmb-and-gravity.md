---
type: Claim
title: "Космологические и гравитационные предсказания: BBN, рекомбинация, ТКФ, отношение гало к барионам 16/3 и ОТО-предел"
description: "Без подгоночных космологических параметров модель предсказывает барион-фотонную асимметрию eta_B = (45/208) alpha_fs^4 = 6.135e-10, отношение заморозки n/p = 1/7, первичный гелий Y_p = 51/208 = 0.24519 (0.078%), дейтерий D/H = 2.560e-5 (0.52%), температуру рекомбинации T_rec = 2977.3 К (0.15%), 1 + z_rec = 8 / alpha_fs = 1096.3, температуру ТКФ T_CMB = 2.7158 К (0.35%), отношение голономного гало к барионам 16/3 = 5.333, параметр ОТО gamma_PPN = 1 и ровно 2 поляризации гравитационных волн."
tags:
  - claim
  - prediction
  - cosmology
  - bbn
  - cmb
  - dark-matter-halo
  - general-relativity
  - dqm
generated:
  by: opencode/gemini-4-carbon
  at: "2027-01-02T12:00:00Z"
status: stable
domain: cosmology
sort: "M->T"
osn_kind: Prediction
depends_on:
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/20b-gravity-ppn-gamma-1-light-deflection.md
  - claims/20c-gravitational-waves-two-polarizations.md
  - next-steps/23c-baryon-asymmetry-eta-b.md
  - next-steps/23d-bbn-helium-and-recombination.md
  - next-steps/holonomic-halo-ratio-16-3.md
language: ru-RU
---

# Космологические и гравитационные предсказания ДКМ

## 1. Барионная асимметрия, первичный нуклеосинтез (BBN) и термодинамика реликтового фона (CMB)

Вся цепочка космологической термодинамики выводится без постоянной Больцмана $k_B$ и без свободных параметров плотности на носителе $\mathcal{M}$ (`Cosmo_CMB_natural_thermodynamics`):

| Космологическая наблюдаемая | Замкнутая формула ДКМ | Предсказание ДКМ | Наблюдения (Planck-2018 / PDG-2024) | Расхождение | Проверка в коде |
|---|---|---|---|---|---|
| Барион-фотонное отношение $\eta_B$ | $\dfrac{9}{26}\cdot\dfrac{5}{8}\,\alpha_{\mathrm{fs}}^4 = \dfrac{45}{208}\,\alpha_{\mathrm{fs}}^4$ | $6{,}1349\times 10^{-10}$ | $(6{,}12 \pm 0{,}04)\times 10^{-10}$ | $0{,}24\%$ ($0{,}37\sigma$) | `Cosmo_CMB_natural_thermodynamics` |
| Отношение заморозки $(n/p)_{\mathrm{freeze}}$ | $\dfrac{1}{d_{\mathrm{out}}(V)} = \dfrac{1}{7}$ | $0{,}142857$ | $\approx 1/7$ | согласовано | `Cosmo_CMB_natural_thermodynamics` |
| Массовая доля первичного гелия-4 $Y_p$ | $\dfrac{1}{4}\Bigl(1 - \dfrac{4}{208}\Bigr) = \dfrac{51}{208}$ (затравочное $1/4$) | $0{,}245192$ | $0{,}245 \pm 0{,}003$ | $0{,}078\%$ ($0{,}06\sigma$) | `Cosmo_CMB_natural_thermodynamics` |
| Первичный дейтерий $\mathrm{D/H}$ | Из $\eta_B = \frac{45}{208}\alpha_{\mathrm{fs}}^4$ | $2{,}5602\times 10^{-5}$ | $(2{,}547 \pm 0{,}025)\times 10^{-5}$ | $0{,}52\%$ ($0{,}53\sigma$) | `Cosmo_CMB_natural_thermodynamics` |
| Квант эпохи рекомбинации $\Theta_{\mathrm{rec}} / E_{\mathrm{Ry}}$ | $\dfrac{d}{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)\,N_{\mathrm{hier}}} = \dfrac{3}{160}$ | $0{,}01875$ ($E_{\mathrm{Ly}\alpha}/\Theta_{\mathrm{rec}} = 40$) | $0{,}01886$ ($T_{\mathrm{rec}} = 2973{,}0\text{ К}$) | $T_{\mathrm{rec}}^{\mathrm{DQM}} = 2977{,}35\text{ К}$ ($0{,}147\%$) | `Cosmo_CMB_natural_thermodynamics` |
| Красное смещение рекомбинации $1 + z_{\mathrm{rec}}$ | $\dfrac{N_{\mathrm{hier}}}{\alpha_{\mathrm{fs}}} = \dfrac{8}{\alpha_{\mathrm{fs}}}$ (тактовая сшивка $1095{,}95$) | $1096{,}29$ | $1090{,}80 \pm 0{,}21$ ($z_* \approx 1089{,}8$) | $0{,}50\%$ | `Cosmo_CMB_natural_thermodynamics` |
| Современная температура ТКФ $T_{\mathrm{CMB}}$ | $\dfrac{\Theta_{\mathrm{CMB}}}{E_{\mathrm{Ry}}} = \dfrac{3\,\alpha_{\mathrm{fs}}}{1280}$ | $2{,}7158\text{ К}$ (тактовая $2{,}7167\text{ К}$) | $2{,}72548 \pm 0{,}00057\text{ К}$ (COBE/FIRAS) | $0{,}35\%$ | `Cosmo_CMB_natural_thermodynamics` |
| Возраст каузального пузыря $N_{\mathrm{today}}$ | $\frac{11}{40}\bigl(\frac{E_0}{\Theta_{\mathrm{rec}}}\bigr)^2\bigl(\frac{8}{\alpha_{\mathrm{fs}}}\bigr)^{3/2}$ | $1{,}1413\times 10^{61}$ тактов $h_T$ | $t_{\mathrm{age}} = 13{,}787\text{ млрд лет}$ | точная тактовая лестница | `Bubble_tick` |
| Отношение голономного гало к барионам $\Omega_{\mathrm{halo}} / \Omega_b$ | $\dfrac{2\,|\triangle|}{d} = \dfrac{16}{3}$ (без частиц тёмной материи) | $5{,}3333$ | Planck-2018 $\Omega_c / \Omega_b = 5{,}36 \pm 0{,}05$ | $0{,}50\%$ ($0{,}53\sigma$) | `SM_vortex_clique_atlas` |

## 2. Межзвёздный экран и локальная среда Гелиосферы (Voyager 1/2)

Проверка `ISM_screen_v1` предсказывает параметры локального межзвёздного облака (LIC) и внешней гелиосферы (VLISM) для экранирования микроскопической бани $T_M \approx 2{,}338\times 10^{31}\text{ К}$ до наблюдаемой анизотропии $\Delta T / T \sim 10^{-5}$:
- оптическая толща локального облака ($r = 15\text{ пк}$, $N_{\mathrm{H}} = 5{,}02\times 10^{19}\text{ см}^{-2}$): $\tau_{\mathrm{LIC}} = 12{,}05 > \tau_{\mathrm{req}} = 5{,}52$;
- электронная концентрация в LIC: $n_e^{\mathrm{LIC}} = 0{,}00893\text{ см}^{-3}$ (наблюдаемый диапазон $0{,}005\text{–}0{,}04\text{ см}^{-3}$);
- электронная концентрация за гелиопаузой (VLISM): $n_e^{\mathrm{VLISM}} = 0{,}198\text{ см}^{-3}$ при $T_{\mathrm{eff}} = 36\,400\text{ К}$ (измерения плазменно-волновых приборов *Voyager 1/2*: $0{,}10\text{–}0{,}20\text{ см}^{-3}$, $T \sim 30\,000\text{–}40\,000\text{ К}$).

## 3. Гравитация как упругая деформация океана (без фундаментального спина-2 в сорте $\mathcal{M}$)

1. **Точное равенство $\gamma_{\mathrm{PPN}} = 1$ и отклонение света $4GM/(c^2 b)$:** изотропия второго момента кубооктаэдра $\sum_{e \in O_2(3)} e_i e_j = 4\delta_{ij}$ уравнивает пространственную деформацию $h_{ij}$ и замедление такта $h_{00}$ ([20b](../claims/20b-gravity-ppn-gamma-1-light-deflection.md); Cassini: $\gamma - 1 = (2{,}1 \pm 2{,}3)\times 10^{-5}$).
2. **Ровно $N_{\mathrm{GW}} = 2$ поперечные бесследовые поляризации $(+, \times)$ и скорость $v_{\mathrm{GW}} = c$:** симметричный тензор деформации $h_{ij}$ имеет $6 = |\square|$ компонент; закон сохранения импульса снимает $3$ продольные моды, а несжимаемость $A_3 \cap A_7$ фиксирует $\operatorname{Tr}(h^{\mathrm{wave}}) = 0$ ([20c](../claims/20c-gravitational-waves-two-polarizations.md); GW170817: $|v_{\mathrm{GW}}/c - 1| < 10^{-15}$).
3. **Фальсифицируемое отличие от $\Lambda\mathrm{CDM}$:** прямое детектирование новых фундаментальных частиц тёмной материи (WIMP / аксионов) опровергло бы чисто голономную природу гало $\Omega_{\mathrm{halo}}/\Omega_b = 16/3$.
