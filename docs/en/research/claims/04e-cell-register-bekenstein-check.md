# Сверка разрядности регистра ячейки с пределом Бекенштейна: девять бит укладываются, ⌊B_V⌋ = 9

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Corollary`) · **Domain:** `foundations` · **Sort:** `M->T` · **Status:** `stable` · **DAG order:** `48/172` · **Language:** `ru-RU`
    - **Wikidata / References:** [Предел Бекенштейна (`Q815018`)](https://www.wikidata.org/wiki/Q815018)

## Prerequisites

- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](18b-planck-si-bridge.md)

## Утверждение

Пусть шаг решётки отождествлён с планковской длиной, $a = \ell_P$ ([18b](18b-planck-si-bridge.md)), и ячейка получает энергию $E = E_P = \hbar c/a$. Тогда предел Бекенштейна $B \le 2\pi R E/(\hbar c \ln 2)$ в точке $R = a$ равен

$$
B_V = \frac{2\pi a E_P}{\hbar c \ln 2} = \frac{2\pi}{\ln 2} \approx 9{,}0647 \ \text{бита},
\qquad
9 \le B_V < 10,
\qquad
\varepsilon_B = B_V - 9 \approx 0{,}065.
$$

Отсюда:

1.  $\lfloor B_V \rfloor = 9 = \mathrm{mod\_bits}$: единое девятибитное слово ячейки ($d^2 = 9$, [04d](04d-cell-register-bitwidth.md)) укладывается в предел с неотрицательным запасом.
2.  Четыре независимые девятибитные дорожки в одной ячейке ($36$ бит) превышают $B_V$ почти вчетверо ($36/B_V \approx 3{,}97$) и эту проверку не проходят: бюджет ячейки — общий на одно слово, а не на каждый регистр отдельно.
3.  Число различимых состояний ячейки — $2^{B_V} \approx 535$.

Источник в книгах: Том 1, гл. 1 §8 (`thm:cell-bit-budget`, сверка на макроуровне), гл. 1 §11 (таблица, «проверка Бекенштейна»), Том 2, гл. 2 §6; тот же итог — в Книге 1, гл. 3 §1. Объект и его имя описаны в [карточке Entity «Предел Бекенштейна»](../entities/bekenstein-bound.md).

## Роль в конструкции

Сверка — проверка на макроуровне $\mathcal{T}$ разрядности, уже выведенной комбинаторикой; в формулу постоянной тонкой структуры она не входит (Том 1, гл. 9 §7). Там, где целая часть $\lfloor B_V \rfloor$ используется как число — размер фазового кольца $N_{\mathrm{ring}} = 2^{\lfloor B_V \rfloor}$, восемь иерархических ступеней $\lfloor B_V \rfloor - 1$ (Том 1, гл. 10 §4), модуль кольца в Томе 7, гл. 5 §4, — работает вторая половина неравенства, $B_V < 10$.

## Границы утверждения

Оценка вычислена в точке $(R, E) = (a, E_P)$. Условие гравитационного не-схлопывания $E \le Rc^4/(2G)$, которое пропуск книг приводит рядом, при $R = a$ допускает лишь $E \le E_P/2$; согласование двух посылок — [открытый вопрос](../next-steps/bekenstein-cell-energy-non-collapse-consistency.md).

## Proof (`External`): [Предел Бекенштейна: внешнее доказательство (Bekenstein, 1981)](../proofs/04e-cell-register-bekenstein-check-external.md)

*Citation:* Bekenstein, J. D. (1981). Universal upper bound on the entropy-to-energy ratio for bounded systems. Physical Review D, 23(2), 287–298. ([source](https://doi.org/10.1103/PhysRevD.23.287))

**Формулировка (предел Бекенштейна, Jacob D. Bekenstein, 1981):** для системы, которую можно заключить в шар радиуса $R$, с полной энергией $E$ (включая энергию покоя)

$$
S \le \frac{2\pi k_B R E}{\hbar c},
\qquad\text{в битах:}\qquad
B = \frac{S}{k_B \ln 2} \le \frac{2\pi R E}{\hbar c \ln 2}.
$$

**Источники.** Статья: J. D. Bekenstein, «Universal upper bound on the entropy-to-energy ratio for bounded systems», Physical Review D 23(2), 287–298 (15 января 1981), doi:10.1103/PhysRevD.23.287; выходные данные сверены по Crossref, та же запись есть в библиографии книг (`bekenstein1981`). Форма неравенства сверена с энциклопедической статьёй «Bekenstein bound», которая прямо возводит универсальную форму $S \le 2\pi k R E/\hbar c$ к этой статье 1981 года. В книгах та же форма — глоссарий `g12-015`, `g12-016`.

**Как применяется в [сверке](../claims/04e-cell-register-bekenstein-check.md).** В точке $R = a = \ell_P$, $E = E_P = \hbar c/a$ правая часть превращается в $2\pi/\ln 2$: в ней не остаётся ни одной размерной величины.

Условие гравитационного не-схлопывания $E \le Rc^4/(2G)$ и энтропия чёрной дыры $S = k_B A/(4\ell_P^2)$ к пределу Бекенштейна не относятся: энциклопедическая статья приводит энтропию чёрной дыры под собственным именем, а в книгах оба утверждения идут в том же пропуске «Неравенства Бекенштейна». Объект и его имя описаны в [карточке Entity «Предел Бекенштейна»](../entities/bekenstein-bound.md).

## Proof (`Text`): [Текстовое доказательство сверки с пределом Бекенштейна: B_V = 2 pi / ln 2](../proofs/04e-cell-register-bekenstein-check-text.md)

*Source:* [`books/making-of/vol1-construction/ru/sections/ch01/s08_descent_phase_disc.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/making-of/vol1-construction/ru/sections/ch01/s08_descent_phase_disc.tex)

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

## Dependents

- [Согласование сверки с пределом Бекенштейна и условия гравитационного не-схлопывания](../next-steps/bekenstein-cell-energy-non-collapse-consistency.md)

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
