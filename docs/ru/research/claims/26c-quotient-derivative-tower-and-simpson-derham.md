# 26c. Башня производных частного C^infty, кубатура Симпсона на O_2(d) и комплекс де Рама

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `83/96` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [26b. Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)
- [07b. Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)

Для целочисленных функций на $\mathbb{Z}$ с разностным оператором $(Df)(x) = f(x+1) - f(x)$:

1. Рекуррентная башня однородных производных отношения $N_0(x) := f(x)$, $N_{n+1}(x) := N_n(x+1)g(x) - N_n(x)g(x+n+1)$ и знаменателей $G_n(x) := \prod_{j=0}^n g(x+j)$ удовлетворяет тождеству $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x) \equiv N_{n+1}(x)G_n(x)$ и остаётся без полюсов для знаменателя Вейерштрасса во всех порядках.
2. Лучи оболочки $O_2^d$ имеют граммиан $E^{\mathsf{T}}E = 4(d-1)I_d$, а сечения вдоль любой оси дают параболические веса кубатуры Симпсона:

$$
\bigl(|Z_{-1}(d)|,\; |Z_0(d)| + w_0(d),\; |Z_{+1}(d)|\bigr) \equiv 2(d - 1)(1,\; 4,\; 1).
$$

3. Граничные матрицы инцидентности образуют комплекс де Рама и допускают обращение унипотентных возмущений без деления:

$$
D_1 D_0 = 0, \qquad D_2 D_1 = 0, \qquad
(I_n + N_{\mathrm{nil}})^{-1} = I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2 \quad (N_{\mathrm{nil}}^3 = 0).
$$


## Доказательство (`Machine`): [Формальное доказательство башни производных частного C^infty в Lean 4](../proofs/26c-quotient-derivative-tower-and-simpson-derham-lean4.md)

*Lean 4:* [`lean/Constructive/ProjectiveFieldCalculus.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ProjectiveFieldCalculus.lean) · `thm38_c_infinity_higher_derivatives_taylor_newton_expansion_and_pole_free_quotients`

## Доказательство (`Text`): [Доказательство башни производных частного, кубатуры Симпсона и комплекса де Рама](../proofs/26c-quotient-derivative-tower-and-simpson-derham-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Из определения произведения $G_n(x) = \prod_{j=0}^n g(x+j)$ немедленно следует сдвиговое соотношение:

$$
G_n(x + 1)\,g(x) = g(x + n + 1)\,G_n(x) = G_{n+1}(x),
$$

откуда вынесение общего множителя в $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x)$ доказывает рекуррентный шаг для $N_{n+1}(x)$. Поскольку знаменатель Вейерштрасса строго положителен ($2R_T \ge Q^2 \ge 1$), $G_n(x) \ne 0$ для всех $n \ge 0$. Тождество весов Симпсона $2(d-1)(1,4,1)$ и обращение $(I_n + N_{\mathrm{nil}})(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2) = I_n + N_{\mathrm{nil}}^3 = I_n$ проверяются прямым раскрытием скобок.


## Следствия (где используется)

- [26e. Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля](26e-discrete-fresnel-gauss-sums-and-parseval.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
