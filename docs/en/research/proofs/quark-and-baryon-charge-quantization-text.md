# Вывод квантования заряда кварков и барионов на клике K_3

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Квантование электрического заряда кварков и барионов на клике K_3](../claims/quark-and-baryon-charge-quantization.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean)

1.  **Нормировка кваркового заряда на $d = 3$:** барионная ячейка образует треугольную клику $K_3$ на оболочке $O_2(3)$ (число вершин равно пространственной размерности $d = 3$). Заряды отдельных вершин выражаются в элементарных долях $e / d = e / 3$:
    
    - верхний тип ($u$): $q_u = +(c_0 / c)^2 \cdot \frac{e}{d} = +\frac{2}{3} e$ (из отношения скоростей $(c_0 / c)^2 = 2$, [18c](../claims/18c-two-speeds-c0-and-c.md));
    - нижний тип ($d$): $q_d = -\mu_{\mathrm{vac}} \cdot \frac{e}{d} = -\frac{1}{3} e$ (из вакуумного кванта $\mu_{\mathrm{vac}} = 1$, [04b](../claims/04b-vacuum-quantum-mu-vac.md)).

2.  **Проверка условия нейтрализации цветовой клики:** разность между типами составляет $q_u - q_d = \frac{2 - (-1)}{3} e = +1e$ (ровно единичный заряд), что согласовано с $\beta$-распадом $d \to u + e^- + \bar\nu_e$.

3.  **Полный перебор всех $4$ неупорядоченных триплетов $(q_1, q_2, q_3) \in K_3$:**
    
    - протон $p = (u, u, d)$: $\frac{2 + 2 - 1}{3} e = \frac{3}{3} e = +1e$;
    - нейтрон $n = (u, d, d)$: $\frac{2 - 1 - 1}{3} e = \frac{0}{3} e = 0$;
    - барион $\Delta^{++} = (u, u, u)$: $\frac{2 + 2 + 2}{3} e = \frac{6}{3} e = +2e$;
    - барион $\Delta^- = (d, d, d)$: $\frac{-1 - 1 - 1}{3} e = \frac{-3}{3} e = -1e$.

4.  В каждом случае числитель кратен $d = 3$, поэтому полный заряд любого трёхвершинного бариона строго целочисленен. Машинная проверка: `lean/MtCarrier/ParticleSpectrum.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
