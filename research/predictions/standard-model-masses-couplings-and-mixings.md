---
type: Claim
title: "Предсказания Стандартной модели: спектр масс, константы связи, матрицы CKM/PMNS и времена жизни"
description: "Единая лестница от alpha_fs и инвариантов 13-узлового кластера C_13 предсказывает массы Хиггса (125.31 ГэВ), протона (935.30 МэВ), электрона (0.5133 МэВ), расщепление нейтрон–протон (m_n - m_p)/m_e = 81/32 (0.0103%), отношения m_mu/m_e (9.8 ppm) и m_tau/m_e (70 ppm), массы трёх нейтрино, отношения масс 6 кварков, sin^2(theta_W) = 3/13 + alpha_fs/16, alpha_s(M_Z) = 0.11822, магнитные моменты нуклонов (67/24, -23/12), матрицы CKM/PMNS и времена жизни мюона и нейтрона."
tags:
  - claim
  - prediction
  - standard-model
  - particle-masses
  - ckm
  - pmns
  - neutrino-mass
  - dqm
generated:
  by: opencode/gemini-4-carbon
  at: "2027-01-02T12:00:00Z"
status: stable
domain: quantum-dynamics
sort: "M->T"
osn_kind: Prediction
depends_on:
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/17b-electron-rotor-1-1-4-7.md
  - claims/17c-baryon-clique-k3-and-ckm.md
  - claims/17d-electroweak-and-strong-couplings.md
  - claims/17e-weak-decay-channels-without-pi3.md
  - claims/17f-pmns-and-koide-from-c13.md
  - claims/electroweak-scale-and-higgs-mass-ladder.md
  - claims/proton-and-electron-mass-ladder.md
  - claims/neutron-mass-splitting-81-32.md
  - claims/quark-mass-ladder-six-flavors.md
language: ru-RU
---

# Предсказания Стандартной модели: массы, калибровочные связи, смешивание и распады

## 1. Электрослабая шкала, бозон Хиггса, нуклоны и заряженные лептоны

На $13$-узловом кластере $\mathcal{C}_{13}$ вектор клик $(K_1, K_2, K_3, K_4) = (13, 36, 32, 8)$ не содержит $5$-клик ($K_{\ge 5} = 0$, $\chi(\mathcal{C}_{13}) = 1$, [17a](../claims/17a-c13-clique-atlas-k4-k5.md)), а разбиение $N_\varphi = 1 + 1 + 4 + 7 = 13$ фиксирует ровно три поколения фермионов ([17b](../claims/17b-electron-rotor-1-1-4-7.md)).

| Наблюдаемая | Формула ДКМ | Предсказание ДКМ | Эталон (PDG-2024 / CODATA-2022) | Расхождение | Проверка в коде |
|---|---|---|---|---|---|
| Вакуумное среднее $v$ | Замкнутый каскад от $E_0, \alpha_{\mathrm{fs}}$ | $246{,}087\text{ ГэВ}$ | $246{,}220\text{ ГэВ}$ | $0{,}054\%$ | `Alpha_upstairs_mass_probe` |
| Масса бозона Хиггса $m_H$ | $\frac{v}{2}\sqrt{1 + 64\,\frac{\alpha_{\mathrm{fs}}}{4\pi}}$ ($\lambda = \frac{1}{8} + 8\frac{\alpha_{\mathrm{fs}}}{4\pi}$) | $125{,}309\text{ ГэВ}$ | $125{,}25 \pm 0{,}17\text{ ГэВ}$ | $0{,}047\%$ ($0{,}35\sigma$) | `Higgs_mass` |
| Масса протона $m_p$ | $\alpha_{\mathrm{fs}}\,\frac{v}{2}\bigl(1 + \frac{1}{24}\bigr)$ ($\delta_{\mathrm{pack}} = \frac{\kappa^2}{12} = \frac{1}{24}$) | $935{,}305\text{ МэВ}$ | $938{,}272\text{ МэВ}$ | $0{,}316\%$ | `Proton_mass` |
| Масса электрона $m_e$ | $\frac{\alpha_{\mathrm{fs}}^2\,m_H}{N_\varphi} = \frac{\alpha_{\mathrm{fs}}^2\,m_H}{13}$ | $0{,}513299\text{ МэВ}$ | $0{,}510999\text{ МэВ}$ | $0{,}450\%$ | `Electron_mass` |
| Расщепление масс $(m_n - m_p)/m_e$ | $\dfrac{|\mathcal{E}_{\mathrm{Heis}}|}{K_P / 2} = \dfrac{81}{32}$ | $2{,}53125$ | $2{,}530988$ | $0{,}0103\%$ ($103\text{ ppm}$) | `Neutron_mass` |
| Отношение масс $m_\mu / m_e$ | Лептонный ротор Коидэ на $\mathcal{C}_{13}$ ($Q_{\mathrm{Koide}} = \frac{2}{3}$) | $206{,}770316$ | $206{,}768283$ | $9{,}8\text{ ppm}$ | `SM_vortex_clique_atlas` |
| Отношение масс $m_\tau / m_e$ | Лептонный ротор Коидэ на $\mathcal{C}_{13}$ ($Q_{\mathrm{Koide}} = \frac{2}{3}$) | $3477{,}473$ | $3477{,}23$ | $70\text{ ppm}$ | `SM_vortex_clique_atlas` |
| Магнитный момент протона $\mu_p / \mu_N$ | $\dfrac{67}{24}$ | $+2{,}791667$ | $+2{,}792847$ | $0{,}042\%$ | `Proton_mass` |
| Магнитный момент нейтрона $\mu_n / \mu_N$ | $-\dfrac{23}{12}$ | $-1{,}916667$ | $-1{,}913043$ | $0{,}189\%$ | `Proton_mass` |

## 2. Массы нейтрино (нормальная иерархия) и отношения масс шести кварков

| Наблюдаемая | Формула ДКМ | Предсказание ДКМ | Эталон / статус проверки | Проверка в коде |
|---|---|---|---|---|
| Атмосферная масса нейтрино $m_{\nu_3}$ | $\dfrac{2\,\alpha_{\mathrm{fs}}^5\,m_H}{N_{\mathrm{hier}}\,N_\varphi} = \dfrac{\alpha_{\mathrm{fs}}^3\,m_e}{4}$ | $49{,}866\text{ мэВ}$ | $\sqrt{\Delta m_{32}^2} \approx 50{,}0\text{ мэВ}$ ($0{,}27\%$) | `Neutrino_mass` |
| Солнечная масса нейтрино $m_{\nu_2}$ | Лемма оболочечного подавления от $m_{\nu_3}$ | $8{,}684\text{ мэВ}$ | $\sqrt{\Delta m_{21}^2} \approx 8{,}61\text{ мэВ}$ ($0{,}85\%$) | `Neutrino_mass` |
| Легчайшее нейтрино $m_{\nu_1}$ и сумма $\sum m_\nu$ | Нормальная иерархия ($m_{\nu_1} \ll m_{\nu_2} < m_{\nu_3}$) | $m_{\nu_1} = 0{,}112\text{ мэВ}$, $\sum m_\nu = 58{,}66\text{ мэВ}$ | Прямое предсказание для KATRIN / Euclid / DESI ($< 72\text{ мэВ}$) | `Neutrino_mass` |
| Лёгкие кварки $(m_u/m_e,\, m_d/m_e)$ | $d_{\mathrm{in}}(\square) = 4$, $m = 9$ ($4^2 + 9^2 = 97 = \hat M$) | $m_u/m_e = 4$, $m_d/m_e = 9$ | PDG $\overline{\mathrm{MS}}$ ($2\text{ ГэВ}$): $m_u \approx 2{,}16\text{ МэВ}$, $m_d \approx 4{,}70\text{ МэВ}$ | `quark-mass-ladder-six-flavors.md` |
| Тяжёлые кварки $(s, c, b, t)$ | $m_p/m_s = 10$, $m_c/m_p = \frac{4}{3}$, $\frac{m_b}{\alpha_{\mathrm{fs}} v} = \frac{7}{3}$, $\frac{m_t^{(0)}}{v} = \frac{1}{\sqrt{2}}$ | $m_s \approx 93{,}5\text{ МэВ}$, $m_c \approx 1{,}25\text{ ГэВ}$, $m_b \approx 4{,}19\text{ ГэВ}$, $m_t^{(0)} \approx 174{,}0\text{ ГэВ}$ | Согласуется с полюсными / $\overline{\mathrm{MS}}$ массами PDG | `quark-mass-ladder-six-flavors.md` |

## 3. Калибровочные константы, матрицы CKM / PMNS и слабые распады

| Наблюдаемая | Формула ДКМ | Предсказание ДКМ | Эталон (PDG-2024) |Проверка в коде |
|---|---|---|---|---|
| Угол Вайнберга $\sin^2\theta_W(M_Z)$ | $\dfrac{3}{13} + \dfrac{\alpha_{\mathrm{fs}}}{16}$ | $0{,}231225$ | $0{,}23121 \pm 0{,}00004$ ($0{,}38\sigma$) | `17d-electroweak-and-strong-couplings.md` |
| Сильная связь $\alpha_s(M_Z)$ | $\dfrac{3}{8\pi}\cdot\dfrac{103}{104}$ ($\alpha_s^{\mathrm{IR}} = \frac{123}{1024} = 0{,}12012$) | $0{,}118218$ | $0{,}1180 \pm 0{,}0009$ ($0{,}24\sigma$) | `17d-electroweak-and-strong-couplings.md` |
| Натяжение струны КХД $\sqrt{\sigma_{\mathrm{QCD}}}$ | Барионная клика $K_3$ на $\mathcal{C}_{13}$ | $419{,}6\text{ МэВ}$ | $\approx 420\text{–}440\text{ МэВ}$ (решёточная КХД) | `SM_vortex_clique_atlas` |
| Параметры CKM $(\lambda, A, \bar\rho, \bar\eta, \gamma)$ | $\lambda = \frac{35}{156}$, $A = \frac{5}{6}$, $\bar\rho = \frac{2}{13}$, $\bar\eta = \frac{9}{26}$ ($\hat M = 4^2 + 9^2$) | $(0{,}22436;\, 0{,}8333;\, 0{,}15385;\, 0{,}34615;\, 66{,}04^\circ)$ | $(0{,}2250;\, 0{,}826;\, 0{,}159;\, 0{,}348;\, 65{,}7^\circ)$ | `SM_vortex_clique_atlas` |
| Углы смешивания PMNS $(\sin^2\theta_{12}, \sin^2\theta_{23}, \sin^2\theta_{13})$ | $\bigl(\dfrac{4}{13},\, \dfrac{7}{13},\, \dfrac{1}{46}\bigr)$ ($46 = S_3(3)/2$) | $(0{,}30769;\, 0{,}53846;\, 0{,}02174)$ | $(0{,}307 \pm 0{,}013;\, 0{,}546 \pm 0{,}021;\, 0{,}0220 \pm 0{,}0007)$ | `SM_vortex_clique_atlas` |
| Аксиальный заряд нуклона $g_A$ | $\dfrac{5}{4} + \dfrac{1}{3\cdot 13} = \dfrac{199}{156}$ | $1{,}27564$ | $1{,}2754 \pm 0{,}0013$ ($0{,}19\sigma$) | `SM_vortex_clique_atlas` |
| Время жизни мюона $\tau_\mu$ | $N_{\mathrm{open}}(\mu) = 12(512 - 13) = 5988$ (без $\pi^3$) | $2{,}19571\times 10^{-6}\text{ с}$ | $2{,}19698\times 10^{-6}\text{ с}$ ($0{,}058\%$) | `SM_vortex_clique_atlas` |
| Время жизни свободного нейтрона $\tau_n$ | Из $g_A = 199/156$ и $(m_n - m_p)/m_e = 81/32$ | $875{,}03\text{ с}$ | бутылочный метод $877{,}75 \pm 0{,}36\text{ с}$ ($0{,}31\%$); против пучкового $\sim 888\text{ с}$ | `SM_vortex_clique_atlas` |

## Острые фальсифицируемые следствия

1. **Четвёртое поколение фермионов строго запрещено:** $N_\varphi = 1 + 1 + 4 + 7 = 13$ и $K_{\ge 5}(\mathcal{C}_{13}) = 0$.
2. **Сумма масс нейтрино и нормальный порядок:** модель предсказывает нормальный порядок масс с $\sum m_\nu \approx 58{,}7\text{ мэВ}$ и $\sin^2\theta_{23} = 7/13 > 1/2$ (верхний октант $\theta_{23}$), что напрямую проверяется экспериментами JUNO, DUNE, Hyper-Kamiokande и космологическими обзорами DESI/Euclid.
3. **Загадка времени жизни нейтрона:** модель однозначно выбирает «бутылочную» ветвь ($\tau_n \approx 875{,}0\text{ с}$), отвергая фундаментальное расхождение на уровне $\sim 888\text{ с}$ как систематический эффект пучкового счёта протонов.
