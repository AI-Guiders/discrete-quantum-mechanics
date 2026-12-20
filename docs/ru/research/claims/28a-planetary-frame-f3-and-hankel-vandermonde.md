# Ортогональный репер F_3 планетарного дифференциала и факторизация Ганкеля H_3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `79/136` · **Язык:** `ru-RU`

## Предпосылки

- [Бескорневое кубическое сжатие Паде и закон ухода на соседний этаж](27c-root-free-cubic-pade-and-adjacent-escape.md)

Для трёхшахтного аддитивного баланса $A = a_1 a_2 = \widetilde{A}X^3$, $B = b_1 b_2 = \widetilde{B}Y^3$, $C = c_1 c_2 = \widetilde{C}Z^3$ с дефектами этажей $S_k = \widetilde{A}X^k + \widetilde{B}Y^k - \widetilde{C}Z^k$ ($k \in \{1, 2, 3\}$), вектором радиусов $\mathbf{r} = (a_1, b_1, c_1)^{\mathsf{T}}$ и вектором угловых скоростей $\boldsymbol{\omega} = (a_2, b_2, -c_2)^{\mathsf{T}}$:


1.  Парные миноры репера $F_3$ удовлетворяют тождеству Лагранжа:


$$
M_{BC}^2 + M_{CA}^2 + S_{AB}^2 + (\mathbf{r}^{\mathsf{T}}\boldsymbol{\omega})^2 \equiv \|\mathbf{r}\|_2^2\,\|\boldsymbol{\omega}\|_2^2.
$$


2.  Матрица моментов Ганкеля $\mathcal{H}_3 = (S_{i+j-1})_{i,j=0}^2 \in M_3(\mathbb{Z})$ факторизуется через матрицу Вандермонда $V$ узлов $(X, Y, Z)$:


$$
\mathcal{H}_3 = V^{\mathsf{T}}\operatorname{diag}(\widetilde{A}, \widetilde{B}, -\widetilde{C})\,V, \qquad
-\det\mathcal{H}_3 \equiv \widetilde{A}\widetilde{B}\widetilde{C}\,(X - Y)^2(Y - Z)^2(Z - X)^2.
$$

## Доказательство (`Machine`): [Формальное доказательство репера F_3 и матрицы Ганкеля в Lean 4](../proofs/28a-planetary-frame-f3-and-hankel-vandermonde-lean4.md)

*Lean 4:* [`lean/Constructive/AbcPlanetaryWronskian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/AbcPlanetaryWronskian.lean) · `thm8_unified_3x3_pillai_abc_skeletal_matrix_and_radical_floor_embedding`

## Доказательство (`Text`): [Доказательство тождества Лагранжа для F_3 и факторизации Ганкеля H_3](../proofs/28a-planetary-frame-f3-and-hankel-vandermonde-text.md)

*Источник:* [`books/book5-mathematics/ru/ch04.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch04.tex)

Тождество Лагранжа для $F_3$ следует из разложения $\|\mathbf{r} \times \boldsymbol{\omega}\|_2^2 + (\mathbf{r}^{\mathsf{T}}\boldsymbol{\omega})^2 = \|\mathbf{r}\|_2^2\|\boldsymbol{\omega}\|_2^2$. Конгруэнтное разложение матрицы Ганкеля $\mathcal{H}_3 = V^{\mathsf{T}} \operatorname{diag}(\widetilde{A}, \widetilde{B}, -\widetilde{C}) V$ в $M_3(\mathbb{Z})$ даёт:


$$
\det\mathcal{H}_3 = \det(V^{\mathsf{T}} D V) = (\det D)(\det V)^2 = -\widetilde{A}\widetilde{B}\widetilde{C}\,(X - Y)^2(Y - Z)^2(Z - X)^2.
$$

## Следствия

- [Целочисленная теорема Мейсона–Стотерса: калибровочно-инвариантный кубический вронскиан](28b-integer-mason-stothers-cubic-wronskian.md)
- [Интерполяционные проекторы Лагранжа и вложение в ротатор Z_4Q](28c-vandermonde-lagrange-projectors-and-rotator-embedding.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
