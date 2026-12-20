# Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `69/189` · **Язык:** `ru-RU`

## Предпосылки

- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Полярно-проективный оператор Вейерштрасса (M, phi) <-> [X : Y : R]](../operators/weierstrass-polar-projective-operator.md)

Для любого $Q \in \mathbb{N}_+$ однородный вектор Вейерштрасса $(X_T, Y_T, R_T)^{\mathsf{T}} = (\mathcal{C}_Q^2 - \mathcal{S}_Q^2,\, 2\mathcal{C}_Q\mathcal{S}_Q,\, \|\mathbf{u}_Q\|_2^2)^{\mathsf{T}}$ тождественно лежит на рациональной окружности $S^1(\mathbb{Q})$ и не имеет делителей нуля на $L^1$-окружности $S_{L^1}(Q)$:


$$
X_T^2 + Y_T^2 \equiv R_T^2, \qquad
2 R_T = (\mathcal{C}_Q + \mathcal{S}_Q)^2 + (\mathcal{C}_Q - \mathcal{S}_Q)^2 \ge Q^2 \ge 1.
$$


Каждый однородный элемент полей $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{m})$ и $\mathbb{Q}(i,\sqrt{2})$ представляется регулярной матрицей умножения $L_z \in M_n(\mathbb{Z})$ ($n = 2, 4$) с обращением без деления через присоединённую матрицу $\operatorname{adj}(L_z)$ и определитель:


$$
[L_z : D]^{-1} = \bigl[D\,\operatorname{adj}(L_z) : \det(L_z)\bigr], \qquad
\zeta_8 = \frac{1 + i}{\sqrt{2}} \in \mathbb{Q}(i,\sqrt{2}), \qquad \zeta_8^2 = i, \quad \zeta_8^8 = 1.
$$

## Доказательство (`Machine`): [Формальное доказательство обращения в полях Q(i, sqrt(2)) в Lean 4](../proofs/26b-weierstrass-circle-and-division-free-fields-lean4.md)

*Lean 4:* [`lean/Constructive/RotatorQuadrature.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RotatorQuadrature.lean) · `thm34_rotator_projective_field_invertibility_zero_divisor_freedom_and_q_i_sqrt2_fields`

## Доказательство (`Text`): [Доказательство параметризации Вейерштрасса и матричного обращения полей](../proofs/26b-weierstrass-circle-and-division-free-fields-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Раскрытие квадратов даёт тождество Брахмагупты:


$$
(\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 + (2\mathcal{C}_Q\mathcal{S}_Q)^2 = \mathcal{C}_Q^4 + 2\mathcal{C}_Q^2\mathcal{S}_Q^2 + \mathcal{S}_Q^4 = (\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 = R_T^2.
$$


Из $|\mathcal{C}_Q| + |\mathcal{S}_Q| = Q \ge 1$ следует $\max(|\mathcal{C}_Q + \mathcal{S}_Q|, |\mathcal{C}_Q - \mathcal{S}_Q|) = Q$, откуда $2R_T \ge Q^2 \ge 1$. Для регулярного матричного представления $L_{a+b\sqrt{m}} = \begin{pmatrix} a & m b \\ b & a \end{pmatrix}$ тождество $L_z \operatorname{adj}(L_z) = \det(L_z) I_n$ даёт обращение без деления:


$$
\operatorname{gaussFieldInv}(X, Y, R) = (R X,\, -R Y,\, X^2 + Y^2), \qquad
\operatorname{quadFieldInv}_m(a, b, D) = (D a,\, -D b,\, a^2 - m b^2).
$$

## Следствия

- [Высшие разностные производные частного без полюсов](26c-quotient-derivative-tower.md)
- [Целочисленная биекция полярных координат и обращение гиперболических функций](26d-integer-polar-bijection-and-hyperbolic-inversion.md)
- [Конструктивное построение R и C через дерево Штерна–Броко и теорема Мальцева](29c-constructive-reals-stern-brocot-and-malcev.md)
- [Голономия встречных волн Кэли–Вейерштрасса на Z_4q, поток вронскиана Коши–Римана и минимум энергии Парсеваля](cayley-weierstrass-counterwave-holonomy-and-parseval-minimum.md)
- [Дискретная экспонента Эйлера и тождество e^{i pi} + 1 = 0 на L^1-окружности](discrete-euler-identity.md)
- [Пять внутренних представлений фундаментальной единицы mu_vac = 1](five-identities-of-unit-mu-vac.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
