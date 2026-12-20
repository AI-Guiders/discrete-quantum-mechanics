# Сверка переброса фазовой ветви на O_2(3) и кликах K_3 с КХД-инстантонами (ATLAS 3.5 sigma)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `draft` · **Language:** `ru-RU`
    - **Wikidata / References:** [инстантон (`Q1192916`)](https://www.wikidata.org/wiki/Q1192916) · [nLab](https://ncatlab.org/nlab/show/instanton)

## Prerequisites

- [Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
- [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
- [Теорема A11: топологическая устойчивость вихрей](../claims/12b-a11-vortex-stability.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](../claims/energy-operator-spectrum-0-to-6-squares.md)
- [Лестница масс шести ароматов кварков (u, d, s, c, b, t)](../claims/quark-mass-ladder-six-flavors.md)
- [Инфракрасный порог сильной связи alpha_s^(IR) = 123/1024 и размерная трансмутация](../claims/alpha-s-ir-threshold-and-dimensional-transmutation.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Калибровочный сектор: угол Вайнберга sin^2(theta_W) и сильная связь alpha_s](../claims/17d-electroweak-and-strong-couplings.md)

## Экспериментальные параметры поиска ATLAS (`arXiv:2611.22092v2`, `CERN-EP-2026-284`)

В первом прямом поиске КХД-инстантонов на БАК в $pp$-столкновениях при $\sqrt{s} = 13\text{ ТэВ}$ и сверхнизкой светимости $1{,}6\ \text{nb}^{-1}$ ($\langle\mu\rangle = 0{,}028$, [`arXiv:2611.22092v2`](https://arxiv.org/abs/2611.22092)) зафиксирован избыток низкомассовых изотропных событий со значимостью **$3{,}5\sigma$** ($1{,}5\sigma$ ожидаемая; в сигнальной области $S/B > 4\%$ выделено $(3{,}942 \pm 1{,}079)\times 10^3$ сигнальных событий над фоном $(2{,}879 \pm 0{,}109)\times 10^4$ при $32\,789$ событиях данных):

- видимое сечение сигнала составляет $\sigma_{\mathrm{vis}}^{\mathrm{ATLAS}} = 2{,}4 \pm 0{,}7\ \mu\text{b}$ (модельно-независимый верхний предел $95\%\ \mathrm{CL}_s$: $3{,}51\ \mu\text{b}$ при ожидаемом $1{,}41 \pm 0{,}03\ \mu\text{b}$);
- относительно базового расчёта Хозе–Краусса–Шотта (`JHEP 04 (2020) 201`, `Sherpa 3.0.1` + `CT18nnlo` при $\alpha_s(M_Z) = 0{,}1180$, $M_{\mathrm{inst}} > 20\text{ ГэВ}$, $\mu_r = \mu_f = \langle 1/\rho\rangle$), где полное адронное сечение равно $\sigma_{\mathrm{tot}}^{\mathrm{KKS}} \approx 0{,}23\text{ мб} = 230\ \mu\text{b}$, аксептанс окна $10 < S_T < 20\text{ ГэВ}$ равен $\mathcal{A}_{S_T} = 7{,}4\%$, а взвешенный аксептанс сигнальной области ABCDisCo равен $\mathcal{A}_{\mathrm{SR}} = 6{,}1\%$ ($\sigma_{\mathrm{vis}}^{\mathrm{KKS}} = 230 \times 0{,}074 \times 0{,}061 \approx 1{,}04\ \mu\text{b}$), измеренная сила сигнала равна $\mu = 2{,}3 \pm 0{,}6$ (в альтернативной калибровке на `Epos LHC`: $\mu = 1{,}9 \pm 0{,}8$, $3{,}0\sigma$);
- в контрольных окнах $20 < S_T < 30\text{ ГэВ}$ и $30 < S_T < 40\text{ ГэВ}$ вклад падает более чем в $30$ раз и совместим с нулём;
- события выделяются малой шириной псевдобыстрот $\langle|\Delta\eta|\rangle$ и систематическим избытком при больших значениях 3D-сферичности $D_{\mathrm{DD}} = 27\,\lambda_1\lambda_2\lambda_3 \in [0, 1]$ тензора импульсов $S^{\alpha\beta} = \sum_i p_i^\alpha p_i^\beta / \sum_i \mathbf{p}_i^2$;
- для перехода $gg \to u\bar{u}d\bar{d}s\bar{s}c\bar{c} + N_g g$ обратный размер инстантона лежит в окне $\langle 1/\rho \rangle \in [1{,}6;\; 3{,}1]\text{ ГэВ}$, а среднее число глюонов — $\langle N_g \rangle \in [5{,}5;\; 6{,}8]$.

## Аналитические точки стыковки с DQM и двухпетлевой баланс сечения

1.  **Разграничение мировой трубки и локализованного переброса:** устойчивый вихрь $n_f \ne 0$ ([квантование потока](../claims/12a-a10-flux-quantization.md), [устойчивость вихрей](../claims/12b-a11-vortex-stability.md)) является 3D-пространственной нитью ($\operatorname{div}_{\mathrm{cube}} n_f \equiv 0$ в силу $d_2 \circ d_1 = 0$), а дискретным аналогом инстантона служит локализованный в $(x, t)$ акт смены топологического сектора $k_e \to k_e \pm 1$ при переходе разности фаз через разрез Паули $\Phi_{\mathrm{Pauli}}(3) = 256$.
2.  **Сцепление с барионными кликами $K_3$ и изотропия $D_{\mathrm{DD}}(O_2(3)) = 1$:** каждое из $24$ поверхностных рёбер $O_2(3)$ ([атлас клик $\mathcal{C}_{13}$](../claims/17a-c13-clique-atlas-k4-k5.md)) разделяет одну барионную грань $K_3 \in 8\triangle$ и одну калибровочную грань $\square \in 6\square$, а из тождества $\sum_{a=1}^{12} e_a^\alpha e_a^\beta = 8\,\delta^{\alpha\beta}$ ([изотропия лапласиана](../claims/07-cuboctahedron-laplacian-isotropy.md)) следует $S^{\alpha\beta} = \frac{1}{3}\delta^{\alpha\beta}$ и $D_{\mathrm{DD}} = 27\,(1/3)^3 = 1$ (в 3D-лабе `floor1_two_body pm_nn`: $D_{\mathrm{DD}} = 0{,}9990\text{–}0{,}9998$).
3.  **Число активных ароматов и потолок множественности затвора:** окно $\langle 1/\rho \rangle \in [1{,}6;\; 3{,}1]\text{ ГэВ}$ лежит строго между выведенными в [лестнице масс кварков](../claims/quark-mass-ladder-six-flavors.md) порогами $m_c = \frac{4}{3}m_p \approx 1{,}25\text{ ГэВ}$ и $m_b = \frac{7}{3}\alpha_{\mathrm{fs}}v \approx 4{,}18\text{ ГэВ}$ ($N_f = 4$ активных аромата $u, d, s, c$), а $\langle N_g \rangle \in [5{,}5;\; 6{,}8]$ совпадает с потолком спектра затвора ячейки $n_{\max} = \lfloor 256 / 41 \rfloor = 6 = |\square(3)|$ ([спектр оператора энергии](../claims/energy-operator-spectrum-0-to-6-squares.md)).
4.  **Сдвиг туннельной экспоненты ’т Хоофта при подстановке $\alpha_s^{\mathrm{DQM}}(M_Z)$:** выведенная без подгонок константа сильной связи $\alpha_s^{\mathrm{DQM}}(M_Z) = \frac{3}{8\pi}\cdot\frac{103}{104} \approx 0{,}118218$ ([17d](../claims/17d-electroweak-and-strong-couplings.md), против $0{,}1180$ в `CT18nnlo`) при двухпетлевом беге через порог $m_b \approx 4{,}18\text{ ГэВ}$ ($N_f = 5 \to 4$) даёт на окне $\langle 1/\rho\rangle \in [1{,}6;\; 3{,}1]\text{ ГэВ}$ значения $\alpha_s^{\mathrm{DQM}}(1/\rho) \in [0{,}2491;\; 0{,}3318]$ (действие инстантона $S_I = 2\pi/\alpha_s \in [18{,}94;\; 25{,}22]$, геометрическое сечение $\pi\rho^2(\hbar c)^2 \in [127;\; 478]\ \mu\text{b}$). Это сдвигает экспоненту сечения $\exp(-4\pi F_{\mathrm{hg}}/\alpha_s)$ вверх относительно эталона `CT18nnlo` в $\mu_{\mathrm{DQM}/\mathrm{CT18}} \approx 1{,}11\text{–}1{,}24$ раза ($\sigma_{\mathrm{vis}} \approx 1{,}16\text{–}1{,}29\ \mu\text{b}$, согласие в пределах $1{,}6\text{–}1{,}8\sigma$ с $\sigma_{\mathrm{vis}}^{\mathrm{ATLAS}} = 2{,}4 \pm 0{,}7\ \mu\text{b}$ при центральном выборе $\mu_r = 1/\rho$).

## Открытый шаг (причина статуса `draft`)

1.  **Масштабная чувствительность континуальной партонной свёртки:** в самом расчёте KKS/ATLAS вариация $\mu_r \to 0{,}5\,\mu_r$ увеличивает сечение в $24$ раза, а $\mu_f \to 0{,}5\,\mu_f$ уменьшает его в $20$ раз (вилка в $480$ раз из-за экспоненты по $\alpha_s$ и крутого спада глюонной плотности $x g(x, \mu_f^2)$ при $x \sim M_I / \sqrt{s} \sim 1{,}5\text{–}3{,}8 \times 10^{-3}$). Для замкнутого вывода в ДКМ без внешних таблиц `CT18nnlo` требуется вывести глюонную светимость протона напрямую из спектра возбуждений барионной $3$-клики $K_3$ на $\mathcal{C}_{13}$.
2.  **Экспериментальная верификация ароматового состава:** как отмечает ATLAS в заключении `arXiv:2611.22092v2`, для окончательного отделения инстантонного сигнала от мягкого MPI-фона КХД необходима прямая идентификация пар тяжёлых и странных кварков ($c\bar{c}$, $s\bar{s}$) вершины ’т Хоофта в событиях с $D_{\mathrm{DD}} \to 1$.

## Proof (`Computational`): [Стендовая проверка изотропии топологического сброса pm_nn на 3+1 ГЦК-лаборатории mt_ca.app.lab](../proofs/qcd-instanton-branch-flip-experimental.md)

*Source:* [`python-physics/mt_ca/floor1_two_body.py`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/python-physics/mt_ca/floor1_two_body.py)

*Parameters:* seed `VACUUM_BOIL (habitat_boil, VOLUME_3P1, N = 26 = 2 * N_phi)` · parameters `mt_ca.app.lab.open_lab + mt_ca.floor1_two_body (birth_impulse, birth_plane_wave, pm_nn vs pp_nn, t = 0..72, cuda)`

На штатном лабораторном стенде `mt_ca.app.lab` (`open_lab` / `open_lab_from_spec` и `mt_ca.floor1_two_body.make_two_planckon_field`, `run_two_body_harness`) на соизмеримой 3+1 ГЦК-решётке $N = 26 = 2 N_\varphi$ (`LatticeDimension.VOLUME_3P1`, `habitat_boil`, CUDA) сопоставлены четыре режима по показаниям макроприбора `t_isotropy` (`mt_ca/instruments/t_panel.py`), собственным плакетам ГЦК ($6\square$ и треугольным $3$-кликам $8\triangle = K_3$) и 3D-сферичности ATLAS $D_{\mathrm{DD}} = 27\,\lambda_1\lambda_2\lambda_3$ тензора рёберной активности $O_2(3)$ над фоном `habitat_boil`:

1.  **Точечный удар без фазовой скрутки (`birth_impulse`, `amp = 0.15..0.70`, $t = 12$):**
    число рёберных перебросов ветви над фоном равно $0$, собственные плакеты ГЦК `sq = (0, 0, 0)`, `k3 = 0` — чисто амплитудный всплеск не меняет топологический сектор.

2.  **Направленный волновой пакет (`birth_plane_wave`, `amp = 0.35`, $t = 12$ — струйный контроль):**
    выраженная анизотропия собственных квадратных плакетов ГЦК `sq = (11, 44, 44)` ($1:4:4$), макроприбор `t_isotropy = 1.687`, 3D-сферичность рёберных перебросов $D_{\mathrm{DD}}^{(\mathrm{jump})} = 0{,}9146$ с расщеплённым спектром $(\lambda_1, \lambda_2, \lambda_3) = (0{,}2696,\; 0{,}2773,\; 0{,}4531)$.

3.  **Двухчастичный контроль без смены сектора (`pp_nn`, $Q = (+1, +1)$, `pair_annihilated_final = False`):**
    одноимённая пара сохраняется и расталкивается в вытянутую двухструйную конфигурацию — макроприбор `t_isotropy` вырастает с $1{,}132$ ($t = 0$) до $2{,}369$ ($t = 36$) и остаётся анизотропным $1{,}487$ ($t = 72$).

4.  **Локализованный топологический переход (`pm_nn`, $Q = (+1, -1) \to (0, 0)$, `pm_event_tick = 60`, `pair_annihilated_final = True`):**
    при аннигиляции пары через переброс ветви на общем ребре ГЦК высвобожденная фазовая волна разряжается равномерно по всем $12$ каналам $O_2(3)$:
    
    - макроприбор возвращается к изотропному значению `t_isotropy = 1.072` ($t = 72$);
    - собственные квадратные плакеты ГЦК выравниваются до `sq = (416, 430, 436)` ($32{,}4\% : 33{,}5\% : 34{,}0\%$) при связном возбуждении треугольных барионных граней `k3 = 2476`;
    - 3D-сферичность ATLAS выходит на потолок $O_2(3)$: $D_{\mathrm{DD}}^{(\mathrm{jump})} = 0{,}9990$ ($[0{,}3246,\; 0{,}3300,\; 0{,}3454]$) и $D_{\mathrm{DD}}^{(\mathrm{flux})} = 0{,}9998$ ($[0{,}3289,\; 0{,}3341,\; 0{,}3370]$).

*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
