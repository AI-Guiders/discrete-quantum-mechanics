# Двухдуговой хордовый вронскиан Пиллаи, встречная склейка Безу и сохранение двойственного дрейфа нечётного ядра

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `175/189` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Крейг Вашингтон (`Q1138504`)](https://www.wikidata.org/wiki/Q1138504)

## Предпосылки

- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Матричный моноид многовинтовых каскадов и перестановочная вилка дрейфа](29a-multiscrew-monoid-and-extremal-drift-envelope.md)

Для произвольных целочисленных передаточных пар $(P_1, Q_1)$ и $(P_2, Q_2)$ с дуговыми дрейфами $D_1 = P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}}$, $D_2 = P_2 n_{\mathrm{final}} - Q_2 n_{\mathrm{mid}}$ и модулями зазора $C_i = P_i - Q_i$, $C_{\mathrm{tot}} = P_1 P_2 - Q_1 Q_2$ выполняются три безусловных тождества:


1.  **Композиция двухдугового вронскиана и хордовый закон цикла:** сквозной баланс равен $(P_1 P_2) n_{\mathrm{final}} - (Q_1 Q_2) n_{\mathrm{start}} \equiv Q_2 D_1 + P_1 D_2$, а при замыкании траектории ($n_{\mathrm{final}} = n_{\mathrm{start}}$) хордовый сдвиг промежуточного узла выражается через вронскиан двух дуг:


$$
C_{\mathrm{tot}}\,(n_{\mathrm{mid}} - n_{\mathrm{start}}) \equiv C_2 D_1 - C_1 D_2.
$$


2.  **Встречная склейка шестерён в $\mathbb{Z}_{P_1} \times \mathbb{Z}_{Q_2}$ и реконструкция точки встречи Безу:** для встречного баланса $D_1 = P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}}$, $\widetilde{D}_2 = P_2 - Q_2 n_{\mathrm{mid}}$ и определителя Безу $d_{\mathrm{Bez}} = P_1 v - Q_2 u$ выполняются тождества $(Q_1 Q_2) n_{\mathrm{start}} + (Q_2 D_1 + P_1 \widetilde{D}_2) \equiv P_1 P_2$ и $d_{\mathrm{Bez}}\,n_{\mathrm{mid}} \equiv v(Q_1 n_{\mathrm{start}} + D_1) - u(P_2 - \widetilde{D}_2)$.
3.  **Закон сохранения двойственного дрейфа нечётного ядра и дуальность ротора Уиллиса:** для нечётных координат $n_0 = 2m_0 + 1$, $n_b = 2m_b + 1$ прямой дрейф $D_{a,b} = P_{\mathrm{tot}} n_b - Q_{\mathrm{tot}} n_0$ и двойственный потолочный дефект $E_{a,b} = F_{\mathrm{tot}} n_0 - P_{\mathrm{tot}} n_b$ удовлетворяют закону сохранения, а центрированные сдвиги $S_+ = P_{\mathrm{tot}}(m_b + 1) - Q_{\mathrm{tot}}(m_0 + 1)$ и $S_d = Q_{\mathrm{tot}} m_0 - P_{\mathrm{tot}} m_b$ образуют сопряжённую пару:


$$
D_{a,b} + E_{a,b} \equiv (F_{\mathrm{tot}} - Q_{\mathrm{tot}})\,n_0, \qquad
S_+ + S_d \equiv P_{\mathrm{tot}} - Q_{\mathrm{tot}}, \qquad
S_+ - S_d \equiv D_{a,b}.
$$

## Доказательство (`Machine`): [Формальная верификация двухдугового хордового вронскиана, встречной склейки Безу и двойственного дрейфа в Lean 4](../proofs/two-arc-pillai-wronskian-and-dual-core-drift-splice-lean4.md)

*Lean 4:* [`lean/Constructive/CollatzPlanetarySplice.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/CollatzPlanetarySplice.lean) · `thm18_arbitrary_modulus_rotator_and_two_arc_trajectory_wronskian`

## Доказательство (`Text`): [Вывод двухдугового хордового вронскиана, линейной реконструкции Безу и сохранения двойственного дрейфа](../proofs/two-arc-pillai-wronskian-and-dual-core-drift-splice-text.md)

*Источник:* [`docs/ru/books/book5-mathematics/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book5-mathematics/ch05.md)

1.  Умножая $P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}} = D_1$ на $Q_2$ и $P_2 n_{\mathrm{final}} - Q_2 n_{\mathrm{mid}} = D_2$ на $P_1$ и складывая, исключаем $P_1 Q_2 n_{\mathrm{mid}}$ и получаем $(P_1 P_2) n_{\mathrm{final}} - (Q_1 Q_2) n_{\mathrm{start}} = Q_2 D_1 + P_1 D_2$. При $n_{\mathrm{final}} = n_{\mathrm{start}}$ имеем $C_{\mathrm{tot}} n_{\mathrm{start}} = Q_2 D_1 + P_1 D_2$ и симметрично $C_{\mathrm{tot}} n_{\mathrm{mid}} = P_2 D_1 + Q_1 D_2$, вычитание которых даёт $C_{\mathrm{tot}}(n_{\mathrm{mid}} - n_{\mathrm{start}}) = (P_2 - Q_2) D_1 - (P_1 - Q_1) D_2$.
2.  Подстановка $P_1 n_{\mathrm{mid}} = Q_1 n_{\mathrm{start}} + D_1$ и $Q_2 n_{\mathrm{mid}} = P_2 - \widetilde{D}_2$ в $(P_1 v - Q_2 u) n_{\mathrm{mid}}$ тождественно даёт $v(Q_1 n_{\mathrm{start}} + D_1) - u(P_2 - \widetilde{D}_2)$.
3.  В сумме $(P_{\mathrm{tot}} n_b - Q_{\mathrm{tot}} n_0) + (F_{\mathrm{tot}} n_0 - P_{\mathrm{tot}} n_b)$ член $P_{\mathrm{tot}} n_b$ сокращается, оставляя $(F_{\mathrm{tot}} - Q_{\mathrm{tot}}) n_0$, а сложение и вычитание $S_+$ и $S_d$ при $n_k = 2m_k + 1$ даёт $P_{\mathrm{tot}} - Q_{\mathrm{tot}}$ и $D_{a,b}$ (`book5-mathematics/ch05.md`, Теорема 5.1 и `CollatzPlanetarySplice.lean`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
