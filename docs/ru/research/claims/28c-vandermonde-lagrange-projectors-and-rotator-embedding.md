# Интерполяционные проекторы Лагранжа и вложение в ротатор Z_4Q

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `81/136` · **Язык:** `ru-RU`

## Предпосылки

- [Ортогональный репер F_3 планетарного дифференциала и факторизация Ганкеля H_3](28a-planetary-frame-f3-and-hankel-vandermonde.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)

1.  Обращение матрицы Вандермонда по интерполяционной формуле Лагранжа выражает валы $(A, B, C)$ через дефекты трёх этажей $S_1, S_2, S_3$:


$$
A(X - Y)(X - Z) \equiv X^2\bigl(S_1 Y Z - S_2(Y + Z) + S_3\bigr), \qquad
C(Z - X)(Z - Y) \equiv Z^2\bigl(S_2(X + Y) - S_1 X Y - S_3\bigr),
$$


и аналогично для $B(Y - X)(Y - Z)$.


2.  При стереографическом вложении баланса $\mathcal{C} := \mathcal{A} + \mathcal{B}$ в ротатор $\mathbb{Z}_{4Q}$ с определителем $I_{\mathrm{rot}} = \mathcal{B}\mathcal{C}_{\mathrm{rot}} - \mathcal{A}\mathcal{S}_{\mathrm{rot}}$ и формой Безу $g = \mathcal{A}v - \mathcal{B}u$:


$$
Q\,\mathcal{A} \equiv \mathcal{C}\,\mathcal{C}_{\mathrm{rot}} - I_{\mathrm{rot}}, \qquad
Q\,\mathcal{B} \equiv \mathcal{C}\,\mathcal{S}_{\mathrm{rot}} + I_{\mathrm{rot}}, \qquad
\mathcal{C}\,\Delta_{\mathrm{rot}} - (u + v)\,I_{\mathrm{rot}} \equiv g\,Q,
$$


где $\Delta_{\mathrm{rot}} = \mathcal{C}_{\mathrm{rot}} v - \mathcal{S}_{\mathrm{rot}} u$.

## Доказательство (`Machine`): [Формальное доказательство вложения в ротатор Z_4Q в Lean 4](../proofs/28c-vandermonde-lagrange-projectors-and-rotator-embedding-lean4.md)

*Lean 4:* [`lean/Constructive/AbcPlanetaryWronskian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/AbcPlanetaryWronskian.lean) · `thm16_weierstrass_stereographic_abc_embedding_into_z512_rotator`

## Доказательство (`Text`): [Доказательство интерполяционных проекторов Лагранжа и вложения в ротатор](../proofs/28c-vandermonde-lagrange-projectors-and-rotator-embedding-text.md)

*Источник:* [`books/book5-mathematics/ru/ch04.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch04.tex)

Подстановка определений $S_k = \widetilde{A}X^k + \widetilde{B}Y^k - \widetilde{C}Z^k$ в правые части проекторов Лагранжа обнуляет коэффициенты при двух других валах и выносит соответствующие разности корней, оставляя $A(X-Y)(X-Z)$, $B(Y-X)(Y-Z)$ и $C(Z-X)(Z-Y)$. Для вложения в ротатор использование $\mathcal{C}_{\mathrm{rot}} + \mathcal{S}_{\mathrm{rot}} = Q$ в первом квадранте и $\mathcal{C} = \mathcal{A} + \mathcal{B}$ даёт $Q\mathcal{A} - \mathcal{C}\mathcal{C}_{\mathrm{rot}} = \mathcal{A}\mathcal{S}_{\mathrm{rot}} - \mathcal{B}\mathcal{C}_{\mathrm{rot}} = -I_{\mathrm{rot}}$ и симметрично $Q\mathcal{B} = \mathcal{C}\mathcal{S}_{\mathrm{rot}} + I_{\mathrm{rot}}$.

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
