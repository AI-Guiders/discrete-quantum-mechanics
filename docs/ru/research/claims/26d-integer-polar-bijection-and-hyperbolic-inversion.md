# Целочисленная биекция полярных координат и обращение гиперболических функций

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `71/183` · **Язык:** `ru-RU`

## Предпосылки

- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)
- [Полярно-проективный оператор Вейерштрасса (M, phi) <-> [X : Y : R]](../operators/weierstrass-polar-projective-operator.md)

Для декартова вектора $\mathbf{x} = (X, Y)^{\mathsf{T}} = M\,\mathbf{u}_Q(\varphi)$ в первом квадранте $L^1$-окружности $S_{L^1}(Q)$ ($\|\mathbf{x}\|_1 = |X| + |Y| = M Q$):


1.  Полярный радиус и угол восстанавливаются точно без корней и рядов:


$$
M = \frac{\|\mathbf{x}\|_1}{Q}, \qquad
\operatorname{atan}_{L^1}(Y, X) := \frac{Q Y}{\|\mathbf{x}\|_1} \equiv \varphi, \qquad
\operatorname{acot}_{L^1}(X, Y) := \frac{Q X}{\|\mathbf{x}\|_1} \equiv Q - \varphi.
$$


2.  Проективная гиперболическая тройка $(\mathcal{Ch}_Q, \mathcal{Sh}_Q, D_{\mathrm{hyp}}) := (\mathcal{C}_Q^2 + \mathcal{S}_Q^2,\; 2\mathcal{C}_Q\mathcal{S}_Q,\; \mathcal{C}_Q^2 - \mathcal{S}_Q^2)$ лежит на гиперболе Минковского $\mathcal{Ch}_Q^2 - \mathcal{Sh}_Q^2 \equiv D_{\mathrm{hyp}}^2$, сохраняет сумму светового конуса $\mathcal{Ch}_Q + |\mathcal{Sh}_Q| \equiv Q^2$ и точно обращается без логарифмов:


$$
\operatorname{invHyp}_Q(\mathcal{Ch}_Q, \mathcal{Sh}_Q, D_{\mathrm{hyp}}) := \frac{\mathcal{Ch}_Q + \mathcal{Sh}_Q - D_{\mathrm{hyp}}}{2 Q} \equiv \varphi.
$$

## Доказательство (`Machine`): [Формальное доказательство биекции и обращения гиперболических функций в Lean 4](../proofs/26d-integer-polar-bijection-and-hyperbolic-inversion-lean4.md)

*Lean 4:* [`lean/Constructive/InverseTrigHyperbolic.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/InverseTrigHyperbolic.lean) · `exact_inverse_trig_and_rootfree_hyperbolic_calculus`

## Доказательство (`Text`): [Доказательство целочисленной биекции и обращения гиперболических функций](../proofs/26d-integer-polar-bijection-and-hyperbolic-inversion-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

В первом квадранте $X = M(Q - \varphi)$ и $Y = M\varphi$, откуда $QY / (|X| + |Y|) = QM\varphi / (MQ) = \varphi$. Для гиперболической тройки раскрытие квадратов даёт $(\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 - (2\mathcal{C}_Q\mathcal{S}_Q)^2 = (\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 = D_{\mathrm{hyp}}^2$, а числитель обратного оператора факторизуется:


$$
\mathcal{Ch}_Q(\varphi) + \mathcal{Sh}_Q(\varphi) - D_{\mathrm{hyp}}(\varphi) \equiv 2\,\mathcal{S}_Q(\varphi)\,\bigl(\mathcal{C}_Q(\varphi) + \mathcal{S}_Q(\varphi)\bigr) = 2\varphi Q,
$$


что после деления на $2Q$ даёт точное значение фазового угла $\varphi$.

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Специальная теория относительности (СТО)](../theories/special-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
