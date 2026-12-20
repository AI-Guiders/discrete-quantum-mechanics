# Целочисленная теорема Мейсона–Стотерса: калибровочно-инвариантный кубический вронскиан

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `80/136` · **Язык:** `ru-RU`

## Предпосылки

- [Ортогональный репер F_3 планетарного дифференциала и факторизация Ганкеля H_3](28a-planetary-frame-f3-and-hankel-vandermonde.md)

Для весов $w_x = \widetilde{A}X$, $w_y = \widetilde{B}Y$, $w_z = \widetilde{C}Z$, полного радикал-скелета $R_{\mathrm{full}} = (\widetilde{A}\widetilde{B}\widetilde{C})(X Y Z)$, формы Безу $d_{\mathrm{Bez}} = w_x v_0 - w_y u_0$ и калибровочно-сдвинутого семейства $\alpha(t) = u_0 Z^2 + t w_x$, $\beta(t) = v_0 Z^2 + t w_y$, $A^*(t) = \alpha(t) X^2$, $B^*(t) = \beta(t) Y^2$:


$$
w_x\,\beta(t) - w_y\,\alpha(t) \equiv d_{\mathrm{Bez}}\,Z^2, \qquad
W^*(t) := A\,B^*(t) - B\,A^*(t) \equiv d_{\mathrm{Bez}}\,(X^2 Y^2 Z^2),
$$


$$
d_{\mathrm{Bez}}\,(A B C) \equiv R_{\mathrm{full}}\,W^*(t), \qquad
-\det\mathcal{W}_{\mathrm{MS}} \equiv d_{\mathrm{Bez}}\,(X^4 + Y^4 + Z^4) + (Y^2 u_0 - X^2 v_0)\,S_3.
$$

## Доказательство (`Machine`): [Формальное доказательство теоремы Мейсона–Стотерса в Lean 4](../proofs/28b-integer-mason-stothers-cubic-wronskian-lean4.md)

*Lean 4:* [`lean/Constructive/AbcPlanetaryWronskian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/AbcPlanetaryWronskian.lean) · `thm13_integer_mason_stothers_cubic_wronskian_and_fourth_power_det`

## Доказательство (`Text`): [Доказательство калибровочной инвариантности кубического вронскиана](../proofs/28b-integer-mason-stothers-cubic-wronskian-text.md)

*Источник:* [`books/book5-mathematics/ru/ch04.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch04.tex)

При подстановке $\alpha(t)$ и $\beta(t)$ слагаемые с параметром $t$ взаимно сокращаются: $w_x(t w_y) - w_y(t w_x) = 0$, оставляя $d_{\mathrm{Bez}} Z^2$. Умножение на $(X Y)^2$ и подстановка $A = \widetilde{A}X^3$, $B = \widetilde{B}Y^3$ дают $W^*(t) = d_{\mathrm{Bez}}(X^2 Y^2 Z^2)$ и $d_{\mathrm{Bez}}(A B C) = R_{\mathrm{full}} W^*(t)$. Тождество для $-\det\mathcal{W}_{\mathrm{MS}}$ проверяется прямым раскрытием в $\mathbb{Z}$.

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
