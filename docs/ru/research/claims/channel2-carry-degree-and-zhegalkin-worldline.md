# Точная степень, мировая линия и старший коэффициент Жегалкина переноса Канала 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `153/202` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/ZhegalkinWorldline.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ZhegalkinWorldline.lean)

## Предпосылки

- [Осевая (временная) бесконечность (T -> inf)](../definitions/axial-infinity-t.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](post-completeness-and-3sat-channel-branching.md)

Для любой ширины дизъюнкта $k \in \mathbb{N}$ и булева индикатора переноса Канала 2 `carryInd : List Bool → Int` ($1$ iff все входы `true` = `256`, иначе $0$):

1.  **Единственный моном и прообразы:** `carryInd xs = ∏ b2i(x_i)`, причём среди всех $2^k$ входов ровно $1$ даёт `1` и ровно $2^k - 1$ дают `0`.

2.  **Точная степень для всех $k \in \mathbb{N}$:** $k$-мерный гиперкубный дифференциал `altSumK k carryInd = (-1)^k ≠ 0`, тогда как для любой функции, не зависящей хотя бы от одной координаты $i < k$ (и любой их суммы, т. е. полинома степени $< k$), `altSumK k p = 0`.

3.  **Лексикографическая мировая линия (без таблицы $2^k$):**
    $$\operatorname{altSumK}(k, f) = \sum_{t=0}^{2^k - 1} (-1)^{\operatorname{popcount}(\operatorname{bits}_k(t))} f(\operatorname{bits}_k(t)).$$

4.  **Старший коэффициент Жегалкина ($\mathbb{F}_2$):** по модулю $2$ знак `(-1)^popcount` сокращается, и старший коэффициент Жегалкина равен чётности суммы вдоль мировой линии (`worldlineSum k carryInd % 2 = 1`, против `0` для всех функций степени $< k$).

5.  **Следствие для `odd-#SAT` и `Unique-SAT` (Z4–Z6):** для любой формулы $f$ с нечётным числом решений (`worldlineSum k f % 2 = 1`, включая `Unique-SAT`, $\#\mathrm{SAT}(f) = 1$) имеем `zhegalkinTop k f = 1`, `altSumK k f ≠ 0`, и ни одна функция с `altSumK k p = 0` (любой полином степени $< k$) не совпадает с $f$ даже по модулю `2`. Обратно, любая функция с `altSumK k p = 0` имеет чётную сумму на мировой линии (`worldlineSum k p % 2 = 0`).

6.  **Коллапс беспереносной линейной суммы:** на полной симметричной `UNSAT` 3-SAT (8 дизъюнктов) точный дефект Канала 2 равен `1` везде, а линейная сумма без переноса тождественно равна `1024`.

## Доказательство (`Text`): [Доказательство точной степени, мировой линии и старшего коэффициента Жегалкина Канала 2](../proofs/channel2-carry-degree-and-zhegalkin-worldline-text.md)

*Lean 4:* [`lean/Constructive/ZhegalkinWorldline.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ZhegalkinWorldline.lean)

1.  **Моном и число прообразов:** индукцией по списку `xs`: на `false` оба выражения равны `0`, на `true` множитель `1` сохраняет результат. Перечисляя все $2^k$ списков разбиением на начинающиеся с `false` (вклад `0`) и с `true` (вклад как для $k-1$), индукцией получаем ровно `1` единицу и `2^k - 1` нулей.
2.  **Гиперкубный дифференциал `altSumK`:** определяем `altSumK 0 f = f []`, `altSumK (k+1) f = altSumK k (f ∘ cons false) - altSumK k (f ∘ cons true)`. Для `carryInd` первое слагаемое равно `0`, второе — `altSumK k carryInd`, откуда `altSumK k carryInd = (-1)^k ≠ 0`. Если `f` не зависит от координаты `i < k`, на шаге `i` два слагаемых совпадают и сокращаются в `0`.
3.  **Тождество с мировой линией:** индукцией по $k$, разбивая интервал `[0, 2^(k+1))` на `[0, 2^k)` (старший бит `false`, знак `+1`) и `[2^k, 2^(k+1))` (старший бит `true`, знак `-1`).
4.  **Редукция по модулю `2`:** из `(-1)^p % 2 = 1` следует `paritySign(xs) * v ≡ v (mod 2)`, поэтому `altSumK k f % 2 = worldlineSum k f % 2` — ровно старший коэффициент Жегалкина $a_{1\dots k}(f)$. Для `carryInd` он равен `1`, для любой функции с `altSumK k p = 0` — `0`.
5.  **Коллапс при `k = 3`:** перебором всех $8$ присваиваний `(x0, x1, x2) ∈ Bool³` проверяется `defectSum = 1` и `linearSum = 1024`. Машинная проверка: `lean/Constructive/Channel2CarryDegree.lean`, `BooleanWorldline.lean`, `ZhegalkinWorldline.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

## Следствия

- [Поворотом дизъюнкта ⊕CNF-SAT точно сводится к ⊕2-SAT вдоль мировой линии](parity-2sat-clause-rotation.md)
- [Нижняя оценка памяти M >= 2^r для однопроходного прохода по мировой линии (EQ_r и IP_r)](worldline-rank-bound.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
