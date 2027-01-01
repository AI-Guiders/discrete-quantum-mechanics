# Нижняя оценка памяти M >= 2^r для однопроходного прохода по мировой линии (EQ_r и IP_r)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `195/201` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/WorldlineRankBound.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/WorldlineRankBound.lean)

## Предпосылки

- [Точная степень, мировая линия и старший коэффициент Жегалкина переноса Канала 2](channel2-carry-degree-and-zhegalkin-worldline.md)

Разобьём вход длины $2r$ на префикс $x \in \{0, 1\}^r$ (уже пройденный вдоль мировой линии) и суффикс $y \in \{0, 1\}^r$ (ещё не прочитанный). Пусть детерминированный однопроходный вычислитель сжимает $x$ в состояние $\operatorname{enc}(x) \in \{0, \dots, M - 1\}$ и затем вычисляет $f(x, y) = \operatorname{dec}(\operatorname{enc}(x), y)$ для всех $x, y \in \{0, 1\}^r$.

1.  **Общая инъективность (`streaming_enc_inj_of_sep`):** если для любых различных $x_1 \ne x_2$ длины $r$ существует разделяющий суффикс $y$ с $f(x_1, y) \ne f(x_2, y)$, то $\operatorname{enc}$ инъективно.

2.  **Конструктивный принцип Дирихле (`injective_on_range_ge_pow2`):** любое инъективное отображение из $\{0, 1\}^r$ в $\{0, \dots, M - 1\}$ вынуждает $2^r \le M$ (доказано через собственные конструктивные `allDistinct`, `memNatBool`, `eraseNat`, без `Classical.choice`).

3.  **Явные короткие семейства ($O(r)$-описание, без `largeness` случайных таблиц):**
    
    - для проверки равенства `eqBool` (`eq_memory_ge_pow2`): $2^r \le M$ ($\ge r$ бит памяти);
    - для скалярного произведения $\bmod 2$ `ipBool` (`ip_memory_ge_pow2`): $2^r \le M$ ($\ge r$ бит памяти).

## Доказательство (`Text`): [Доказательство нижней оценки памяти M >= 2^r для EQ_r и IP_r на мировой линии](../proofs/worldline-rank-bound-text.md)

*Lean 4:* [`lean/Constructive/WorldlineRankBound.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/WorldlineRankBound.lean)

1.  **Разделяющий суффикс влечёт инъективность (`streaming_enc_inj_of_sep`):** допустим $\operatorname{enc}(x_1) = \operatorname{enc}(x_2)$, но $x_1 \ne x_2$. По условию существует $y$ длины $r$ с $f(x_1, y) \ne f(x_2, y)$. Из корректности автомата получаем $f(x_1, y) = \operatorname{dec}(\operatorname{enc}(x_1), y) = \operatorname{dec}(\operatorname{enc}(x_2), y) = f(x_2, y)$ — противоречие.
2.  **Разделение строк `EQ_r` (`eq_rows_distinct`):** при $x_1 \ne x_2$ выбираем $y := x_1$. Тогда $\operatorname{eqBool}(x_1, x_1) = \mathrm{true}$, а $\operatorname{eqBool}(x_2, x_1) = \mathrm{false}$.
3.  **Разделение строк `IP_r` (`ip_rows_distinct`):** индукцией по длине находим первую позицию $i$, где $(x_1)_i \ne (x_2)_i$, и выбираем базисный вектор $y = e_i$ (`true` только в позиции $i$). Все остальные слагаемые обнуляются (`ipBool_zeros`), поэтому $\operatorname{ipBool}(x_1, e_i) = (x_1)_i \ne (x_2)_i = \operatorname{ipBool}(x_2, e_i)$.
4.  **Конструктивный принцип Дирихле (`length_le_of_distinct_lt`, `injective_on_range_ge_pow2`):** строим список различных натуральных значений $\operatorname{map}(\operatorname{enc}, \operatorname{allBoolLists}(r))$ длины $2^r$, все элементы которого строго меньше $M$. Индукцией по $M$ (при $M = m + 1$ с проверкой принадлежности `memNatBool m xs` и удалением `eraseNat m xs`) получаем $2^r \le M$.
5.  **Вывод:** подстановка лемм (2) и (3) в (1) и (4) даёт `eq_memory_ge_pow2` и `ip_memory_ge_pow2`: $2^r \le M$ для всех $r \in \mathbb{N}$. Машинная проверка: `lean/Constructive/WorldlineRankBound.lean` (`0 Classical.choice`, `0 sorryAx`, `AxiomGuard` clean; аксиомы только `[propext, Quot.sound]`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
