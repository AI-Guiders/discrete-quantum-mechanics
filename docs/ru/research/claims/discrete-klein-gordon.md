# Дискретное уравнение Клейна–Гордона–Фока на O_2(3): обратимость, энергия Верле, предел c_0 и коротковолновой потолок

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `109/202` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/DiscreteKleinGordon.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteKleinGordon.lean)

## Предпосылки

- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](18c-two-speeds-c0-and-c.md)
- [Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна](brillouin-dispersion-o2-3-stability.md)

Для любого самосопряжённого линейного оператора $A$ на конечном целочисленном пространстве (в частности $A = \alpha(I - K_{\mathrm{FCC}}) + m^2 I$ на $12$-соседней решётке $O_2(3)$) рассмотрим двухтактовый шаг Верле:

$$\psi_{t+1} = 2\psi_t - \psi_{t-1} - A\psi_t.$$

1.  **Точная обратимость во времени (`kgf_time_reversal`):** перестановка $(\psi_{t-1}, \psi_t) \mapsto (\psi_t, \psi_{t-1})$ и один шаг вперёд точно возвращают предыдущее состояние.

2.  **Точное сохранение симплектической энергии в $\mathbb{Z}$ (`kgf_energy_conserved`):**
    $$E(p, c) = \|c - p\|^2 + \langle c, A p \rangle \implies E(c, \psi_{\mathrm{next}}) = E(p, c).$$

3.  **Алгебраическое тождество устойчивости (`kgf_cfl_energy_identity`):**
    $$4 E(p, c) = \langle c + p,\, A(c + p) \rangle + \langle c - p,\, (4I - A)(c - p) \rangle.$$
    Условие $0 \le A \le 4I$ (на $O_2(3)$, где $\min \hat{K} = -1/3$ и $\max(1 - \hat{K}) = 4/3$: $\frac{4}{3}\alpha + m^2 \le 4$) гарантирует $E \ge 0$ без собственных значений и $\mathbb{C}$.
    
    - При $m = 0$ и $\alpha = 3(c_{\mathrm{eff}}\,\Delta t / a)^2$ граница $\frac{4}{3}\alpha \le 4 \iff \alpha \le 3$ эквивалентна **$c_{\mathrm{eff}} \le c_0$**.
    - При родной скорости света $c = c_0 / \sqrt{2}$ ($\alpha = 1{,}5$, $m = 0$) система находится ровно посередине коридора ($\frac{4}{3}\alpha = 2 \in [0, 4]$).

4.  **Коммутативность с $\mathcal{B}_N$ (`kgf_commutes_with_BN`):** любой линейный оператор $B$, коммутирующий с $A$, коммутирует со всей эволюцией КГФ.

5.  **Коротковолновой предел на краю зоны Бриллюэна (`python-physics/verify_klein_gordon_fcc.py`):**
    
    - жёсткий потолок частоты при $\alpha = 1{,}5, m = 0$: $\omega_{\max} = 2\arcsin(\sqrt{2}/2) = \pi/2$ (период $4$ такта), УФ-расходимость отсутствует;
    - в точке $X = (\pi, 0, 0)$ имеем $\hat{K}(X) = -1/3$, $1 - \hat{K}(X) = 4/3$;
    - в точках $L = (\pi/2, \pi/2, \pi/2)$ и $W = (\pi, \pi/2, 0)$ имеем $\hat{K} = 0$ — слепые пятна прибора $\mathcal{B}_N$ ($\ker \mathcal{K}$).

## Доказательство (`Text`): [Доказательство обратимости, сохранения энергии и коридора устойчивости дискретного КГФ на O_2(3)](../proofs/discrete-klein-gordon-text.md)

*Lean 4:* [`lean/Constructive/DiscreteKleinGordon.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteKleinGordon.lean)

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

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
