# Доказательство точной степени, мировой линии и старшего коэффициента Жегалкина Канала 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Точная степень, мировая линия и старший коэффициент Жегалкина переноса Канала 2](../claims/channel2-carry-degree-and-zhegalkin-worldline.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/ZhegalkinWorldline.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ZhegalkinWorldline.lean)

1.  **Моном и число прообразов:** индукцией по списку `xs`: на `false` оба выражения равны `0`, на `true` множитель `1` сохраняет результат. Перечисляя все $2^k$ списков разбиением на начинающиеся с `false` (вклад `0`) и с `true` (вклад как для $k-1$), индукцией получаем ровно `1` единицу и `2^k - 1` нулей.
2.  **Гиперкубный дифференциал `altSumK`:** определяем `altSumK 0 f = f []`, `altSumK (k+1) f = altSumK k (f ∘ cons false) - altSumK k (f ∘ cons true)`. Для `carryInd` первое слагаемое равно `0`, второе — `altSumK k carryInd`, откуда `altSumK k carryInd = (-1)^k ≠ 0`. Если `f` не зависит от координаты `i < k`, на шаге `i` два слагаемых совпадают и сокращаются в `0`.
3.  **Тождество с мировой линией:** индукцией по $k$, разбивая интервал `[0, 2^(k+1))` на `[0, 2^k)` (старший бит `false`, знак `+1`) и `[2^k, 2^(k+1))` (старший бит `true`, знак `-1`).
4.  **Редукция по модулю `2`:** из `(-1)^p % 2 = 1` следует `paritySign(xs) * v ≡ v (mod 2)`, поэтому `altSumK k f % 2 = worldlineSum k f % 2` — ровно старший коэффициент Жегалкина $a_{1\dots k}(f)$. Для `carryInd` он равен `1`, для любой функции с `altSumK k p = 0` — `0`.
5.  **Коллапс при `k = 3`:** перебором всех $8$ присваиваний `(x0, x1, x2) ∈ Bool³` проверяется `defectSum = 1` и `linearSum = 1024`. Машинная проверка: `lean/Constructive/Channel2CarryDegree.lean`, `BooleanWorldline.lean`, `ZhegalkinWorldline.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
