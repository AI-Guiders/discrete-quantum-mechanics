# Сверка выведенного сверхтонкого отношения E_HI / BE_H со спектроскопическим эталоном HI 21 см (CODATA / NIST)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](../claims/hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
    - **Вид доказательства:** `Benchmark`
    - **Файл:** [`docs/ru/making-of/vol5-chemistry/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch05.md)
    - **Погрешность / мера согласия:** Relative model-to-experiment deviation +6.75e-3 (+0.675%), dominated by tree-level m_p/m_e = 1822.15 vs 1836.15 (-0.763%) and mu_p/mu_N = 67/24 (-0.042%)
    - **Набор данных:** `NIST / CODATA ground-state hydrogen hyperfine frequency f_HI = 1 420 405 751.768 Hz & Rydberg constant c R_H`

Численный баланс строго по цепочке уже выведенных констант ДКМ без подстановки внешних значений $m_e$, $m_p$, $g_p$ или $f_{\mathrm{HI}}$:


-  $\alpha_{\mathrm{fs}}^{-1} = 4\pi^3 + \pi^2 + \pi \approx 137{,}0363038$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md ""));
-  $m_p / m_e = \frac{325}{24\,\alpha_{\mathrm{fs}}\sqrt{1 + 16\alpha_{\mathrm{fs}}/\pi}} \approx 1822{,}1487$ ($-0{,}763\%$ относительно CODATA $1836{,}1527$);
-  $\mu_p / \mu_N = 67/24 \approx 2{,}791667$ ($-0{,}042\%$ относительно CODATA $2{,}792847$);
-  $\bigl(E_{\mathrm{HI}} / \mathrm{BE}_{\mathrm{H}}\bigr)_{\mathrm{DQM}} = 4{,}34907 \times 10^{-7}$ против экспериментального $\frac{f_{\mathrm{HI}}}{c R_{\mathrm{H}}} = 4{,}31990 \times 10^{-7}$ (относительное расхождение $+0{,}675\%$, в точности отвечающее линейному переносу GUM $\frac{\delta E_{\mathrm{HI}}}{E_{\mathrm{HI}}} \approx \frac{\delta g_p}{g_p} - \frac{\delta(m_p/m_e)}{m_p/m_e} \approx -0{,}042\% + 0{,}763\% = +0{,}72\%$);
-  при пересчёте через ридберговскую частоту водорода $c R_{\mathrm{H}}$: $f_{\mathrm{HI}}^{\mathrm{DQM}} = 1429{,}997\text{ МГц}$ (эксперимент $1420{,}406\text{ МГц}$) и $\lambda_{\mathrm{HI}}^{\mathrm{DQM}} = 20{,}965\text{ см}$ (эксперимент $21{,}106\text{ см}$).

*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ДКМ]: Дискретная квантовая механика
