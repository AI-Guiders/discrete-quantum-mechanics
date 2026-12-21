# Текстовое доказательство сверки с пределом Бекенштейна: B_V = 2 pi / ln 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Сверка разрядности регистра ячейки с пределом Бекенштейна: девять бит укладываются, ⌊B_V⌋ = 9](../claims/04e-cell-register-bekenstein-check.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/making-of/vol1-construction/ru/sections/ch01/s08_descent_phase_disc.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/making-of/vol1-construction/ru/sections/ch01/s08_descent_phase_disc.tex)

Доказательство книги — подстановка в предел Бекенштейна; здесь оно развёрнуто в четыре шага.

1.  **Радиус согласован с шагом решётки.** Из $E_P = \hbar c/a$ следует $a = \hbar c/E_P = \sqrt{\hbar G/c^3} = \ell_P$: подстановка $R = a$ — то же отождествление $dh = \ell_P$, что и в [18b](../claims/18b-planck-si-bridge.md).

2.  **Подстановка.** По [внешней оценке](../proofs/04e-cell-register-bekenstein-check-external.md) $B \le 2\pi R E/(\hbar c \ln 2)$. При $R = a$, $E = \hbar c/a$:

$$
B_V = \frac{2\pi \, a \, (\hbar c/a)}{\hbar c \ln 2} = \frac{2\pi}{\ln 2}.
$$

Постоянные $\hbar$, $c$, $G$ и шаг $a$ сокращаются: $B_V$ — чистая математическая константа.

3.  **Где лежит число.** Возьмём десятичные границы $3{,}14159 < \pi < 3{,}14160$ и $0{,}69314 < \ln 2 < 0{,}69315$. Дробь $2\pi/\ln 2$ возрастает по $\pi$ и убывает по $\ln 2$, поэтому

$$
\frac{2 \cdot 3{,}14159}{0{,}69315} < B_V < \frac{2 \cdot 3{,}14160}{0{,}69314},
\qquad\text{то есть}\qquad
9{,}06468 < B_V < 9{,}06484.
$$

Отсюда $9 < B_V < 10$: девять бит укладываются, десять — нет, и $\lfloor B_V \rfloor = 9$; запас $\varepsilon_B = B_V - 9 \approx 0{,}065$.

4.  **Четыре дорожки и число состояний.** $36 > 10 > B_V$, причём $36/B_V \approx 3{,}97$. Число различимых состояний $2^{B_V} \approx 535{,}5$.

Способ проверки: символьный расчёт в SymPy для шагов 1–2 и рациональные границы для шага 3. Десятичные границы для $\pi$ и $\ln 2$ — стандартные, отдельно в графе не доказаны; Lean-формализации у этого утверждения нет.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
