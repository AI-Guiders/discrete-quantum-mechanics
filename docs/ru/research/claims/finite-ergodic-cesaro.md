# Конструктивная эргодическая оценка Чезаро на конечном окне и запрет глобальной транзитивности

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `119/202` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/FiniteErgodicCesaro.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/FiniteErgodicCesaro.lean)

## Предпосылки

- [Осевая (временная) бесконечность (T -> inf)](../definitions/axial-infinity-t.md)

Для любой периодической последовательности наблюдаемых `orbit : List Int` (периода $P = |\text{orbit}|$, амплитудной границы $M = \max |o_i|$) и любого окна $T = k P + r$:

1.  **Точное периодическое среднее:** при $r = 0$ выполнено $S(kP) = k \cdot S(P)$.

2.  **Конструктивная скорость $O(1/T)$:**
    $$\bigl|P \cdot S(T) - T \cdot S(P)\bigr| \le 2 P r M.$$

3.  **Приборное совпадение двух орбит:** если две периодические орбиты $o_1, o_2$ имеют равные точные средние по циклу ($P_2 S_1 = P_1 S_2$), то на любом общем окне $T = k_1 P_1 + r_1 = k_2 P_2 + r_2$:
    $$\bigl|P_1 P_2 \bigl(S_T(o_1) - S_T(o_2)\bigr)\bigr| \le 2 P_1 P_2 (r_1 M_1 + r_2 M_2).$$

4.  **Препятствие глобальной транзитивности:** для любого сохраняемого инварианта $I(g(z)) = I(z)$ из $I(x) \ne I(y)$ следует $g^t(x) \ne y$ для всех $t \in \mathbb{N}$.

## Доказательство (`Text`): [Доказательство конструктивной оценки Чезаро и запрета глобальной транзитивности](../proofs/finite-ergodic-cesaro-text.md)

*Lean 4:* [`lean/Constructive/FiniteErgodicCesaro.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/FiniteErgodicCesaro.lean)

1.  По определению `periodicWindowSum orbit k r = k * S(P) + S_r`, где $S_r$ — сумма первых $r$ элементов орбиты. При $r = 0$ имеем $S_0 = 0$, откуда $S(kP) = k \cdot S(P)$.

2.  Подставляя $T = k P + r$, члены $k P \cdot S(P)$ сокращаются тождественно:
    $$P \cdot S(T) - T \cdot S(P) = P \cdot S_r - r \cdot S(P).$$
    Из оценок $|S_r| \le r M$ и $|S(P)| \le P M$ (доказываются индукцией по длине через `iabs_bounds` и `max`) по неравенству треугольника получаем $|P S_r - r S(P)| \le P r M + r P M = 2 P r M$.

3.  Для двух орбит $o_1, o_2$ с общим $T$ умножаем первое неравенство на $P_2$, второе — на $P_1$ и вычитаем. При $P_2 S_1 = P_1 S_2$ слагаемые $P_2 T S_1$ и $P_1 T S_2$ сокращаются, оставляя $|P_1 P_2 (S_T(o_1) - S_T(o_2))| \le 2 P_1 P_2 (r_1 M_1 + r_2 M_2)$.

4.  Для любого инварианта $I(g(z)) = I(z)$ индукцией по $t$ получаем $I(g^t(x)) = I(x)$. Если бы нашлось $g^t(x) = y$, мы получили бы $I(x) = I(y)$ вопреки посылке. Машинная проверка: `lean/Constructive/FiniteErgodicCesaro.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

## Следствия

- [Теория измерений (двусортная: прибор B_N в M и классический предел в T)](../theories/measurement-theory.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
