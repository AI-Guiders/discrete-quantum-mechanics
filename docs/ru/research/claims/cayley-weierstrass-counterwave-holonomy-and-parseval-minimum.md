# Голономия встречных волн Кэли–Вейерштрасса на Z_4q, поток вронскиана Коши–Римана и минимум энергии Парсеваля

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `88/189` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Gozo Football League First Division (`Q847239`)](https://www.wikidata.org/wiki/Q847239)

## Предпосылки

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)

Для любого четверть-периода $q > 0$ на кольце $\mathbb{Z}_{4q}$ с кусочно-линейным косинусом $\mathcal{C}_q(\Delta\varphi) \ge -q$ ([ротатор на $\mathbb{Z}_{4Q}$](../definitions/polar-rotator-zq.md "")) и встречными амплитудами Кэли $\mu_\pm(\delta) = (c_0 \pm \delta)^2 + s_0^2 > 0$ ($c_0 > 0$) выполняются три безусловных конструктивных закона:


1.  **Замок деструктивной интерференции на унитарном экваторе Кэли–Вейерштрасса:** дисбаланс квадратов норм прямой и отражённой волн равен $\mu_+(\delta) - \mu_-(\delta) \equiv 4 c_0 \delta$, а интенсивность встречной интерференции раскладывается в сумму двух неотрицательных слагаемых и обращается в нуль (как для одного канала, так и для суммы ортогональных каналов с весами $c_k > 0$) тогда и только тогда, когда $\delta = 0$ и фаза находится в антиподальной точке Паули $\Delta\varphi \equiv 2q \pmod{4q}$:


$$
I_q(\mu_+, \mu_-, \mathcal{C}_q(\Delta\varphi)) \equiv q(\mu_+ - \mu_-)^2 + 2\mu_+\mu_-\bigl(q + \mathcal{C}_q(\Delta\varphi)\bigr) = 0
\;\Longleftrightarrow\;
\bigl(\delta = 0 \;\land\; \operatorname{pauliPhaseDistNat}(q, \Delta\varphi) = 0\bigr).
$$


2.  **Тождество Коши–Римана для частотного вронскиана и сохранение $2\mathrm{D}$-тока:** для гармонической пары $(U, V)$ с соотношениями Коши–Римана ($V_t = U_\delta$, $U_t = -V_\delta$) и Лапласа ($U_{\delta\delta} = -U_{tt}$, $V_{\delta\delta} = -V_{tt}$) частотный вронскиан тождественно равен радиальной полупроизводной интенсивности $W_t(U, V) := U V_t - V U_t \equiv U U_\delta + V V_\delta$, при $V = 0$ его радиальная производная сводится к вронскиану Йенсена–Пойа–Турана $U_t^2 - U U_{tt}$, а двумерный ток $(J_t, J_\delta) = (U V_t - V U_t,\, U V_\delta - V U_\delta)$ строго бездивергентен с неотрицательным источником Гаусса–Грина:


$$
\partial_t J_t + \partial_\delta J_\delta \equiv 0, \qquad \partial_\delta J_t - \partial_t J_\delta \equiv 2\bigl(U_\delta^2 + V_\delta^2\bigr) \ge 0.
$$


3.  **Единственный минимум избытка энергии Парсеваля:** при любом положительном весе ядра $\Phi > 0$ масштабный избыток энергии Парсеваля тождественно равен полному квадрату $\Phi^2(\mu_+^2 + \mu_-^2 - 2\mu_+\mu_-) \equiv \Phi^2(\mu_+ - \mu_-)^2 \ge 0$ и обращается в нуль тогда и только тогда, когда $\mu_+ = \mu_-$.

## Доказательство (`Machine`): [Формальная верификация голономии встречных волн Кэли–Вейерштрасса и минимума Парсеваля в Lean 4](../proofs/cayley-weierstrass-counterwave-holonomy-and-parseval-minimum-lean4.md)

*Lean 4:* [`lean/Constructive/RiemannHolonomy.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RiemannHolonomy.lean) · `riemann_holonomy_critical_line_zero_lock`

## Доказательство (`Text`): [Конструктивный вывод замка интерференции Кэли, тождества вронскиана Коши–Римана и минимума Парсеваля](../proofs/cayley-weierstrass-counterwave-holonomy-and-parseval-minimum-text.md)

*Источник:* [`docs/ru/books/book5-mathematics/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book5-mathematics/ch05.md)

1.  Раскрытие скобок даёт $(c_0 + \delta)^2 - (c_0 - \delta)^2 = 4 c_0 \delta$ и $q(\mu_+^2 + \mu_-^2) + 2\mu_+\mu_-\mathcal{C}_q = q(\mu_+ - \mu_-)^2 + 2\mu_+\mu_-(q + \mathcal{C}_q)$. Поскольку $q > 0$, $\mu_+\mu_- > 0$ и $q + \mathcal{C}_q(\Delta\varphi) \ge 0$, сумма двух неотрицательных целых чисел равна нулю тогда и только тогда, когда оба слагаемых равны нулю: $\mu_+ = \mu_-$ ($4 c_0 \delta = 0 \iff \delta = 0$) и $\mathcal{C}_q(\Delta\varphi) = -q$ ($\Delta\varphi \equiv 2q \pmod{4q}$).
2.  Подстановка $V_t = U_\delta$ и $U_t = -V_\delta$ даёт $U V_t - V U_t = U U_\delta + V V_\delta$. Дифференцирование с учётом $U_{\delta\delta} = -U_{tt}$ и $V_{\delta\delta} = -V_{tt}$ тождественно зануляет $\partial_t J_t + \partial_\delta J_\delta = U(V_{tt} + V_{\delta\delta}) - V(U_{tt} + U_{\delta\delta}) = 0$ и даёт $\partial_\delta J_t - \partial_t J_\delta = U_\delta^2 + V_\delta^2 + U_t^2 + V_t^2 = 2(U_\delta^2 + V_\delta^2) \ge 0$.
3.  Выделение полного квадрата $\mu_+^2 + \mu_-^2 - 2\mu_+\mu_- = (\mu_+ - \mu_-)^2$ при $\Phi^2 > 0$ доказывает неотрицательность и единственность нуля $\mu_+ = \mu_-$ (`RiemannHolonomy.lean` и `book5-mathematics/ch05.md`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
