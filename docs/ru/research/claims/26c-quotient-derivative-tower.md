# Высшие разностные производные частного без полюсов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `70/189` · **Язык:** `ru-RU`

## Предпосылки

- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)
- [Оператор башни разностных производных частного без полюсов D^n(f/g) = N_n / G_n](../operators/quotient-derivative-tower-operator.md)

Для целочисленных функций $f, g : \mathbb{Z} \to \mathbb{Z}$ с разностным оператором $(Df)(x) = f(x+1) - f(x)$ и однородными числителями и знаменателями высших разностных производных частного:


$$
N_0(x) := f(x), \qquad
N_{n+1}(x) := N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \qquad
G_n(x) := \prod_{j=0}^n g(x+j),
$$


выполняется точное шаговое тождество во всех порядках $n \ge 0$:


$$
\bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x) \equiv N_{n+1}(x)\,G_n(x),
$$


причём для однородного знаменателя Вейерштрасса $g(\varphi) = \|\mathbf{u}_Q(\varphi)\|_2^2 \ge Q^2/2 > 0$ знаменатель $G_n$ остаётся строго положительным во всех порядках.

## Доказательство (`Machine`): [Формальное доказательство высших разностных производных частного в Lean 4](../proofs/26c-quotient-derivative-tower-lean4.md)

*Lean 4:* [`lean/Constructive/ProjectiveFieldCalculus.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ProjectiveFieldCalculus.lean) · `thm38_c_infinity_higher_derivatives_taylor_newton_expansion_and_pole_free_quotients`

## Доказательство (`Text`): [Доказательство формулы высших разностных производных частного](../proofs/26c-quotient-derivative-tower-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Из определения $G_n(x) = \prod_{j=0}^n g(x+j)$ следует сдвиговое соотношение:


$$
G_n(x + 1)\,g(x) = g(x + n + 1)\,G_n(x) = G_{n+1}(x).
$$


Подстановка этого равенства в $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x)$ выносит общий множитель $G_n(x)$ и даёт $N_{n+1}(x) G_n(x)$. Поскольку знаменатель Вейерштрасса строго положителен во всех точках кольца $\mathbb{Z}_{4Q}$, произведение $G_n(\varphi) > 0$ при любом $n \ge 0$.

## Следствия

- [Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля](26e-discrete-fresnel-gauss-sums-and-parseval.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
