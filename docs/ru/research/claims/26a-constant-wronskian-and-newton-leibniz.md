# Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `65/187` · **Язык:** `ru-RU`

## Предпосылки

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)

$$
\forall Q \in \mathbb{N}_+,\ \forall \varphi \in \mathbb{Z}_{4Q}: \quad
\mathcal{W}_Q(\varphi) := \det\bigl[\mathbf{u}_Q(\varphi),\; \mathbf{u}_Q(\varphi + 1)\bigr] = \mathbf{u}_Q(\varphi)^{\mathsf{T}} J^{\mathsf{T}} \Delta\mathbf{u}_Q(\varphi) \equiv Q,
$$

$$
\forall F : \mathbb{Z} \to \mathbb{Z},\ \forall a \in \mathbb{Z},\ \forall N \in \mathbb{N}: \quad
\sum_{k=0}^{N-1} \bigl(F(a + k + 1) - F(a + k)\bigr) \equiv F(a + N) - F(a).
$$

## Доказательство (`Machine`): [Формальное доказательство постоянного вронскиана и Ньютона–Лейбница в Lean 4](../proofs/26a-constant-wronskian-and-newton-leibniz-lean4.md)

*Lean 4:* [`lean/Constructive/RotatorQuadrature.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RotatorQuadrature.lean) · `thm1_constant_wronskian_weierstrass_lift_and_newton_leibniz`

## Доказательство (`Text`): [Доказательство постоянства разностного вронскиана на Z_4Q](../proofs/26a-constant-wronskian-and-newton-leibniz-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Внутри первого квадранта ($0 \le m < Q$) вектор $\mathbf{u}_Q(m) = (Q - m, m)^{\mathsf{T}}$ и его сдвиг $\mathbf{u}_Q(m+1) = (Q - m - 1, m + 1)^{\mathsf{T}}$ дают определитель:

$$
\det\begin{pmatrix} Q - m & Q - m - 1 \\ m & m + 1 \end{pmatrix} = (Q - m)(m + 1) - m(Q - m - 1) = Q.
$$

Поскольку поворот на четверть периода задаётся унимодулярной матрицей $J \in \mathrm{SL}_2(\mathbb{Z})$ ($\det J = 1$), для любого $\varphi$ имеем $\mathcal{W}_Q(\varphi + Q) = \det(J)\, \mathcal{W}_Q(\varphi) = \mathcal{W}_Q(\varphi) = Q$, включая граничные вершины $\varphi \equiv 0 \pmod Q$. Тождество Ньютона–Лейбница следует по индукции по $N$ из взаимного сокращения промежуточных слагаемых.

## Следствия

- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)
- [Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля](26e-discrete-fresnel-gauss-sums-and-parseval.md)
- [Изотропный дискриминантный конус и жордановы образующие в SL_2(Z)](27a-sl2z-isotropic-cone-and-jordan-triptych.md)
- [Интерполяционные проекторы Лагранжа и вложение в ротатор Z_4Q](28c-vandermonde-lagrange-projectors-and-rotator-embedding.md)
- [Голономия встречных волн Кэли–Вейерштрасса на Z_4q, поток вронскиана Коши–Римана и минимум энергии Парсеваля](cayley-weierstrass-counterwave-holonomy-and-parseval-minimum.md)
- [Пять внутренних представлений фундаментальной единицы mu_vac = 1](five-identities-of-unit-mu-vac.md)
- [Двухдуговой хордовый вронскиан Пиллаи, встречная склейка Безу и сохранение двойственного дрейфа нечётного ядра](two-arc-pillai-wronskian-and-dual-core-drift-splice.md)
- [Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко](../next-steps/constructive-jordan-lebesgue-stokes-measure.md)
- [Оператор башни разностных производных частного без полюсов D^n(f/g) = N_n / G_n](../operators/quotient-derivative-tower-operator.md)
- [Полярно-проективный оператор Вейерштрасса (M, phi) <-> [X : Y : R]](../operators/weierstrass-polar-projective-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
