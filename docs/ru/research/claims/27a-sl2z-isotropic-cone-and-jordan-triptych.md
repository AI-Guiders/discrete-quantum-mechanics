# Изотропный дискриминантный конус и жордановы образующие в SL_2(Z)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `76/136` · **Язык:** `ru-RU`

## Предпосылки

- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)

Для унимодулярной матрицы межступенчатого перехода $\widetilde{P} \in \mathrm{SL}_2(\mathbb{Z})$ в полусуммах и полуразностях $X = \frac{\widetilde{P}_{11} - \widetilde{P}_{22}}{2}$, $Y = \frac{\widetilde{P}_{12} + \widetilde{P}_{21}}{2}$, $T = \frac{\widetilde{P}_{12} - \widetilde{P}_{21}}{2}$ условие $\det\widetilde{P} = 1$ тождественно эквивалентно уравнению изотропного конуса:


$$
\frac{1}{4}\Bigl((\operatorname{Tr}\widetilde{P})^2 - 4\Bigr) = X^2 + Y^2 - T^2,
$$


а параболическое семейство жордановых матриц с нильпотентной образующей $N_0$ второго порядка принадлежит $\mathrm{SL}_2(\mathbb{Z})$ при всех $k \in \mathbb{Z}$:


$$
\widetilde{P}_k = \mp I_2 + k\,N_0 \in \mathrm{SL}_2(\mathbb{Z}), \qquad
N_0 = \begin{pmatrix} -1 & -1 \\ 1 & 1 \end{pmatrix}, \qquad N_0^2 = 0.
$$

## Доказательство (`Machine`): [Формальное доказательство изотропного конуса в SL_2(Z) в Lean 4](../proofs/27a-sl2z-isotropic-cone-and-jordan-triptych-lean4.md)

*Lean 4:* [`lean/Constructive/PillaiDiophantine.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/PillaiDiophantine.lean) · `thm6_pillai_skeletal_matrix_decomposition_and_parabolic_sl2_jordan_triptych`

## Доказательство (`Text`): [Доказательство изотропного конуса и жорданова семейства в SL_2(Z)](../proofs/27a-sl2z-isotropic-cone-and-jordan-triptych-text.md)

*Источник:* [`books/book5-mathematics/ru/ch03.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch03.tex)

Выражая элементы матрицы $\widetilde{P}$ через полуслед $\tau = \frac{1}{2}\operatorname{Tr}\widetilde{P}$ и координаты $(X, Y, T)$, получаем:


$$
\det\widetilde{P} = (\tau + X)(\tau - X) - (Y + T)(Y - T) = \tau^2 - X^2 - Y^2 + T^2 = 1,
$$


что равносильно $\tau^2 - 1 = X^2 + Y^2 - T^2$. Для образующей $N_0$ прямое умножение даёт $N_0^2 = 0$ и $\operatorname{Tr}(N_0) = 0$, откуда $\det(\mp I_2 + k N_0) = (\mp 1)^2 = 1$.

## Следствия

- [Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара](27b-pade-tower-monoid-and-hadamard-diagonalization.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
