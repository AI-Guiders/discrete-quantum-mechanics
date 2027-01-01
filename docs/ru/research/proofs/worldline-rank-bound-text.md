# Доказательство нижней оценки памяти M >= 2^r для EQ_r и IP_r на мировой линии

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Нижняя оценка памяти M >= 2^r для однопроходного прохода по мировой линии (EQ_r и IP_r)](../claims/worldline-rank-bound.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/WorldlineRankBound.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/WorldlineRankBound.lean)

1.  **Разделяющий суффикс влечёт инъективность (`streaming_enc_inj_of_sep`):** допустим $\operatorname{enc}(x_1) = \operatorname{enc}(x_2)$, но $x_1 \ne x_2$. По условию существует $y$ длины $r$ с $f(x_1, y) \ne f(x_2, y)$. Из корректности автомата получаем $f(x_1, y) = \operatorname{dec}(\operatorname{enc}(x_1), y) = \operatorname{dec}(\operatorname{enc}(x_2), y) = f(x_2, y)$ — противоречие.
2.  **Разделение строк `EQ_r` (`eq_rows_distinct`):** при $x_1 \ne x_2$ выбираем $y := x_1$. Тогда $\operatorname{eqBool}(x_1, x_1) = \mathrm{true}$, а $\operatorname{eqBool}(x_2, x_1) = \mathrm{false}$.
3.  **Разделение строк `IP_r` (`ip_rows_distinct`):** индукцией по длине находим первую позицию $i$, где $(x_1)_i \ne (x_2)_i$, и выбираем базисный вектор $y = e_i$ (`true` только в позиции $i$). Все остальные слагаемые обнуляются (`ipBool_zeros`), поэтому $\operatorname{ipBool}(x_1, e_i) = (x_1)_i \ne (x_2)_i = \operatorname{ipBool}(x_2, e_i)$.
4.  **Конструктивный принцип Дирихле (`length_le_of_distinct_lt`, `injective_on_range_ge_pow2`):** строим список различных натуральных значений $\operatorname{map}(\operatorname{enc}, \operatorname{allBoolLists}(r))$ длины $2^r$, все элементы которого строго меньше $M$. Индукцией по $M$ (при $M = m + 1$ с проверкой принадлежности `memNatBool m xs` и удалением `eraseNat m xs`) получаем $2^r \le M$.
5.  **Вывод:** подстановка лемм (2) и (3) в (1) и (4) даёт `eq_memory_ge_pow2` и `ip_memory_ge_pow2`: $2^r \le M$ для всех $r \in \mathbb{N}$. Машинная проверка: `lean/Constructive/WorldlineRankBound.lean` (`0 Classical.choice`, `0 sorryAx`, `AxiomGuard` clean; аксиомы только `[propext, Quot.sound]`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
