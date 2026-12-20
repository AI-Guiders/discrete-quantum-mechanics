# CE-M-00 / CE-M-01: две скорости (c_0 = sqrt(2) c) и макросветовой конус

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Falsification:** Обнаружение сверхсветовой групповой сигнализации v > c в макронаблюдаемых сорта T после осреднения B_N либо отклонение c_0 / c от sqrt(2) при сшивке с СИ.
    - **Run parameters:** `suites: Kappa_bottom_up, t_macro; B_N (N >= 1)`

1.  **CE-M-00 (`Kappa_bottom_up`):** независимая сшивка такта $dt = t_P / \sqrt{2}$ и шага $dh = \ell_P$ воспроизводит скорость света $c = \kappa\,c_0 = c_0 / \sqrt{2}$ без кругового ввода констант СИ.
2.  **CE-M-01 (suite `t_macro`):** прогон волновых пакетов в 3D-автомате после пространственного осреднения $\mathcal{B}_N$ ($N \ge 1$) подтверждает изотропный фронт со скоростью $c$ без превышения светового конуса.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
