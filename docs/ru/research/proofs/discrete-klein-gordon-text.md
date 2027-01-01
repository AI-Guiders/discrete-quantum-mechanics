# Доказательство обратимости, сохранения энергии и коридора устойчивости дискретного КГФ на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Дискретное уравнение Клейна–Гордона–Фока на O_2(3): обратимость, энергия Верле, предел c_0 и коротковолновой потолок](../claims/discrete-klein-gordon.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/DiscreteKleinGordon.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteKleinGordon.lean)

1.  **Обратимость (`kgf_time_reversal`):** по определению `next = 2c - p - A c`. Применим шаг к паре `(next, c)`:
    $$2c - (2c - p - A c) - A c = p.$$

2.  **Сохранение энергии (`kgf_energy_conserved`):** положим $\delta = c - p$, тогда `next - c = δ - A c` и `next = δ + c - A c`. Подстановка в $E(c, \mathrm{next}) = \|\mathrm{next} - c\|^2 + \langle \mathrm{next}, A c \rangle$ с учётом самосопряжённости $\langle p, A c \rangle = \langle c, A p \rangle$ даёт:
    $$(\|\delta\|^2 - 2\langle \delta, A c \rangle + \|A c\|^2) + (\langle \delta, A c \rangle + \langle c, A c \rangle - \|A c\|^2) = \|\delta\|^2 + \langle c, A p \rangle = E(p, c).$$

3.  **Тождество устойчивости (`kgf_cfl_energy_identity`):** прямое раскрытие суммы
    $$\langle c + p, A(c + p) \rangle + \langle c - p, (4I - A)(c - p) \rangle$$
    при самосопряжённости $A$ сокращает члены $\langle c, A c \rangle + \langle p, A p \rangle$ и оставляет $4\|c - p\|^2 + 4\langle c, A p \rangle = 4 E(p, c)$. При $0 \le A \le 4I$ оба слагаемых неотрицательны, откуда $E(p, c) \ge 0$.

4.  **Численная проверка и коротковолновые точки (`python-physics/verify_klein_gordon_fcc.py`, `731418b`):**
    
    - точный целочисленный скалярный режим ($a = 3$, 500 тиков): $E_0 = 93$, $\max|E_t - E_0| = 0$;
    - 3D $O_2(3)$ Верле ($8^3$, $\alpha = 2{,}4, m^2 = 0{,}6$, CFL $3{,}80 \le 4$, 500 тиков): $\max \delta E / E_0 = 2{,}312 \cdot 10^{-15}$;
    - граница устойчивости на $X = (\pi, 0, 0)$ ($\hat{K} = -1/3$, $1 - \hat{K} = 4/3$): $\alpha = 2{,}99$ устойчиво (`8.68`), $\alpha = 3{,}00$ критично (`201`), $\alpha = 3{,}01$ взрыв (`1.01e+08`).
    - при $\alpha = 1{,}5, m = 0$ ($c = c_0 / \sqrt{2}$): $\frac{4}{3}\alpha = 2$, $\omega_{\max} = 2\arcsin(\sqrt{2}/2) = \pi/2$ (период 4 такта); в точках $L = (\pi/2, \pi/2, \pi/2)$ и $W = (\pi, \pi/2, 0)$ имеем $\hat{K} = 0$ ($\ker \mathcal{K}$).
        Машинная проверка: `lean/Constructive/DiscreteKleinGordon.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`, `AxiomGuard` clean).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
