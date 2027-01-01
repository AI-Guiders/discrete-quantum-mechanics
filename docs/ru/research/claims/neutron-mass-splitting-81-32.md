# Расщепление масс нуклонов: древесное m_n = m_p + 2 m_e и одетое (m_n - m_p)/m_e = 81/32

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `163/201` · **Язык:** `ru-RU`
    - **Файл:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)
    - **Wikidata / Справочники:** [`Q2348`](https://www.wikidata.org/wiki/Q2348)

## Предпосылки

- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Сверка разрядности регистра ячейки с пределом Бекенштейна: девять бит укладываются, ⌊B_V⌋ = 9](04e-cell-register-bekenstein-check.md)
- [Модуль упругости K_P](../definitions/planck-pressure-modulus-kp.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](18c-two-speeds-c0-and-c.md)

## Утверждение

Разность масс нейтрона и протона квантуется электронным квантом $m_e$ ([лестница масс протона и электрона](proton-and-electron-mass-ladder.md)) на двух уровнях:

1.  **Древесный (канальный) шаг $k = 2$:**
    
    $$
    m_n = m_p + k\,m_e, \qquad k = 2 = \min\{\,k \in \mathbb{Z} : m_n > m_p + m_e\,\}
    $$
    
    — минимальный целый шаг, открывающий порог $\beta$-канала: распад $n \to p + e + \bar\nu_e$ идёт под гору ($Q = \Delta m - m_e = m_e > 0$). Численно $m_n \approx 935{,}30 + 2 \times 0{,}5133 \approx 936{,}33$ МэВ; древесное расщепление $\Delta m = 2 m_e \approx 1{,}027$ МэВ против экспериментального $1{,}293$ МэВ (отклонение $-20{,}6\%$; таблица отклонений зафиксирована в MODEL `08-masses.md`).

2.  **Одетое расщепление (бекенштейновский фактор регистра):**
    
    $$
    \frac{m_n - m_p}{m_e} = 2\left(\frac{\lfloor B_V \rfloor}{N_{\mathrm{hier}}}\right)^{2} = 2\left(\frac{9}{8}\right)^{2} = 2 \cdot \frac{81}{64} = \frac{81}{32} = 2{,}53125
    $$
    
    (CODATA-2022: $2{,}53099$; отклонение $+0{,}0103\%$). Три эквивалентные записи одного инварианта: код — $q_{np} = 2\,(\mathrm{mod\_bits}/N_{\mathrm{hier}})^2$ (`si_sm_rows.py`, `neutron_mass_row`); Lean — `nucleonMassDiffOverMeRatOp d = (modBits^2,\ K_P/(c_0/c)^2) = (81,\ 32)`, где $\mathrm{mod\_bits} = 9$ ([04d](04d-cell-register-bitwidth.md)), $\lfloor B_V \rfloor = 9$ ([04e](04e-cell-register-bekenstein-check.md)), $K_P = 64$ ([планковская постоянная упругости](../definitions/planck-pressure-modulus-kp.md)), $(c_0/c)^2 = 2$ ([18c](18c-two-speeds-c0-and-c.md)); книга — $2|\mathcal{E}_{\mathrm{Heis}}|/K_P = 162/64$ (`course/04-stage4-particles-cosmos.tex`, строка 72).

## Проверка

- **Lean 4:** `nucleonMassDiffOverMeRatOp` и теорема в `MtCarrier/ParticleSpectrum.lean` (строки 118, 163, 228; пакет под `AxiomGuard`, 0 `sorryAx`).
- **CI:** `check_neutron_mass` (`verify_checks/sm.py`, ship-набор `sm`).
- **T-сверка:** одетое отношение $+0{,}0103\%$ (CODATA-2022); абсолютная масса наследует отклонение протонной ступени лестницы ($m_p \approx 935{,}30$ МэВ, $-0{,}32\%$ относительно $938{,}272$ МэВ).

## Доказательство (`Text`): [Вывод расщепления масс нуклонов (древесный шаг k = 2, одетое отношение 81/32)](../proofs/neutron-mass-splitting-81-32-text.md)

*Источник:* [`book/sources/chapters/course/04-stage4-particles-cosmos.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/04-stage4-particles-cosmos.tex)

1.  **Древесный порог $\beta$-канала.** Из лестницы масс ([claim](../claims/proton-and-electron-mass-ladder.md)) $m_p = \frac{25}{48}\alpha_{\mathrm{fs}} v \approx 935{,}30$ МэВ и $m_e = \alpha_{\mathrm{fs}}^2 m_H / 13 \approx 0{,}5133$ МэВ. Распад $n \to p + e + \bar\nu_e$ энергетически открыт тогда и только тогда, когда $m_n > m_p + m_e$; минимальный целый электронный шаг, удовлетворяющий порогу, есть $k = 2$:
    
    $$
    m_n = m_p + 2 m_e \approx 936{,}33\ \text{МэВ}, \qquad Q = \Delta m - m_e = m_e > 0.
    $$
    
    Древесное расщепление $\Delta m = 2 m_e \approx 1{,}027$ МэВ; экспериментальное $1{,}293$ МэВ. Отклонение $-20{,}6\%$ зафиксировано таблицей MODEL `08-masses.md` (строки 122–128) — древесный уровень честно отмечен как грубый.

2.  **Одетый фактор регистра.** Разрядность ячейки $\mathrm{mod\_bits} = 9$ (04d) и предел Бекенштейна $\lfloor B_V \rfloor = 9$ (04e) при иерархическом числе $N_{\mathrm{hier}} = 8$ дают безразмерный фактор одеяния $(9/8)^2 = 81/64$. Удвоенный электронный квант с этим фактором:
    
    $$
    \frac{m_n - m_p}{m_e} = 2 \cdot \frac{81}{64} = \frac{81}{32} = 2{,}53125.
    $$
    
    Эквивалентность трёх записей: (a) код — `q_np = 2.0 * ((mod_bits / n_hier) ** 2)` (`si_sm_rows.py`, строка 411); (b) Lean — `nucleonMassDiffOverMeRatOp d = (modBits d * modBits d,\ kP d / c0OverCSqOp d) = (81,\ 64/2) = (81,\ 32)` (`ParticleSpectrum.lean`, строка 118; теоремы — строки 163, 228); (c) книга — $2|\mathcal{E}_{\mathrm{Heis}}|/K_P = 2 \times 81/64 = 162/64$ (`course/04-stage4-particles-cosmos.tex`, строка 72), где $|\mathcal{E}_{\mathrm{Heis}}| = \mathrm{mod\_bits}^2 = 81$, $K_P = 64$, $(c_0/c)^2 = 2$ (18c).

3.  **Сверка с CODATA-2022.** Отношение $(m_n - m_p)/m_e$: модель $2{,}53125$, опыт $2{,}53099$; относительное отклонение $+0{,}0103\%$. Абсолютные значения на модельной лестнице: $\Delta m = (81/32) \times 0{,}5133 \approx 1{,}2993$ МэВ, $m_n \approx 936{,}60$ МэВ; отклонения абсолютных масс наследуют протонную ступень ($-0{,}32\%$). CI-сверка: `check_neutron_mass` (ship-набор `sm`).

4.  **Разграничение со слабым сектором.** Магнитный момент $\mu_n/\mu_N = -23/12$ и изоскалярная сумма $\mu_p + \mu_n = 7/8\,\mu_N$ выводятся квантом упаковки $\delta_{\mathrm{pack}} = 1/24$ ([17c](../claims/17c-baryon-clique-k3-and-ckm.md)); аксиальный заряд $g_A = 199/156$, открытые слоты $N_{\mathrm{open}}(n) = 57{,}75$ и время жизни $\tau_n \approx 875{,}0$ с — знаменателями фазового объёма ([17e](../claims/17e-weak-decay-channels-without-pi3.md)). Настоящий вывод касается только массового расщепления.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
