# Доказательство законов группоида M, необратимости carryInd и скачка степени

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Дискретный группоид M, необратимость переноса Канала 2 и скачок степени при композиции](../claims/discrete-morphisms-category.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/DiscreteMorphismsCategory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteMorphismsCategory.lean)

1.  Тождества `id_comp`, `comp_id`, `comp_assoc` выполняются по определению композиции; для `Iso` симметрия и композиция проверяются прямой подстановкой `left_inv`/`right_inv`.

2.  Если $x \ne y$ и $f(x) = f(y)$, то для любого $h$ из $h \circ f = \mathrm{id}$ следовало бы $x = h(f(x)) = h(f(y)) = y$ — противоречие. Для `carryInd` при любом хвосте `tail` входы `false :: false :: tail` и `true :: false :: tail` различны, но оба дают `0`.

3.  Прямое вычисление на `{0, 1}²`:
    
    - `altSum2 add2 = 0 - 1 - 1 + 2 = 0`;
    - `altSum2 (threshEq2 ∘ add2) = 0 - 0 - 0 + 1 = 1 ≠ 0`.
        То же равенство подтверждается на 4-тактовой лексикографической мировой линии `worldlineAltSum 2`. Машинная проверка: `lean/Constructive/DiscreteMorphismsCategory.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
