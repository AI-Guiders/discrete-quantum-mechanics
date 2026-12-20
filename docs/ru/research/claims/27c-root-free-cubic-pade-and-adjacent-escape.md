# Бескорневое кубическое сжатие Паде и закон ухода на соседний этаж

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `78/136` · **Язык:** `ru-RU`

## Предпосылки

- [Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара](27b-pade-tower-monoid-and-hadamard-diagonalization.md)

Для двух пар кубов $(U, V) = (\widetilde{A}X^3, \widetilde{B}Y^3)$, $(U', V') = (\widetilde{A}X'^3, \widetilde{B}Y'^3)$, $a = Y'X$, $b = X'Y$, линейной формы $I_{\mathcal{R}} = a P_{\mathcal{R}} - b Q_{\mathcal{R}}$ и формы $\Phi_3(u, v) = u^2 + uv + v^2$:


1.  На каждом этаже башни выполняется тождество бескорневого кубического сжатия с точным сокращением куба $X^3 \ge 1$:


$$
\widetilde{A}\,I_{\mathcal{R}}\,\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) \equiv Y'^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) - C'\,Y^3\,Q_{\mathcal{R}}^3.
$$


2.  При переходе на соседний этаж $\mathcal{R}'$ с матрицей сдвига $k_{\mathrm{shift}}$ линейная форма удовлетворяет разностному закону:


$$
I_{\mathcal{R}'} - (k_{\mathrm{shift}} + 1)\,I_{\mathcal{R}} \equiv -k_{\mathrm{shift}}\,(a + b)\,\Pi_-(\mathcal{R})\,C,
$$


вследствие чего при ненулевой правой части формы $I_{\mathcal{R}}$ и $I_{\mathcal{R}'}$ не могут обратиться в нуль одновременно.

## Доказательство (`Machine`): [Формальное доказательство кубического сжатия Паде в Lean 4](../proofs/27c-root-free-cubic-pade-and-adjacent-escape-lean4.md)

*Lean 4:* [`lean/Constructive/PillaiDiophantine.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/PillaiDiophantine.lean) · `thm10c_pillai_arbitrary_floor_closed_cubic_residual_and_annihilation_condition`

## Доказательство (`Text`): [Доказательство кубического сжатия Паде и закона ухода на соседний этаж](../proofs/27c-root-free-cubic-pade-and-adjacent-escape-text.md)

*Источник:* [`books/book5-mathematics/ru/ch03.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch03.tex)

Из определения разности кубов $(a P_{\mathcal{R}} - b Q_{\mathcal{R}})\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) = a^3 P_{\mathcal{R}}^3 - b^3 Q_{\mathcal{R}}^3$ умножение на $U = \widetilde{A}X^3$ и подстановка $a = Y'X$, $b = X'Y$ выносят общий множитель $X^3 \ge 1$ из обеих частей тождества. Для соседнего этажа действие сдвиговой матрицы даёт разность $I_{\mathcal{R}'} - (k_{\mathrm{shift}} + 1)I_{\mathcal{R}}$, пропорциональную $(P_{\mathcal{R}} - Q_{\mathcal{R}}) = \Pi_-(\mathcal{R})C$, что исключает одновременное зануление $I_{\mathcal{R}}$ и $I_{\mathcal{R}'}$ при ненулевой правой части.

## Следствия

- [Ортогональный репер F_3 планетарного дифференциала и факторизация Ганкеля H_3](28a-planetary-frame-f3-and-hankel-vandermonde.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
