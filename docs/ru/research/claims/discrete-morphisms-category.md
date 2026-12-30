# Дискретный группоид M, необратимость переноса Канала 2 и скачок степени при композиции

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `109/199` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/DiscreteMorphismsCategory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteMorphismsCategory.lean)

В конструктивной категории дискретных отображений (`idM`, `compM`):

1.  **Законы категории и группоид `M`:** композиция ассоциативна, `idM` — двусторонняя единица, а биективные морфизмы (`Iso`) образуют группоид (включая проективную инволюцию `projInvIso : [w:d] ↦ [d:w]`).
2.  **Запрет обратимости при склейке:** любой морфизм $f$ с коллизией ($x \ne y \land f(x) = f(y)$) не имеет левого обратного; в частности, `carryInd` для любой ширины $k \ge 2$ лежит строго **вне** обратимого группоида `M`.
3.  **Не-функториальный скачок степени при композиции с порогом:** аддитивный морфизм `add2 (x, y) = x + y` имеет `altSum2 = 0` (и `worldlineAltSum 2 = 0`), но его композиция с негладким порогом `threshEq2 z = [z = 2]` даёт `altSum2 = 1 ≠ 0` (и `worldlineAltSum 2 = 1`).

## Доказательство (`Text`): [Доказательство законов группоида M, необратимости carryInd и скачка степени](../proofs/discrete-morphisms-category-text.md)

*Lean 4:* [`lean/Constructive/DiscreteMorphismsCategory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/DiscreteMorphismsCategory.lean)

1.  Тождества `id_comp`, `comp_id`, `comp_assoc` выполняются по определению композиции; для `Iso` симметрия и композиция проверяются прямой подстановкой `left_inv`/`right_inv`.

2.  Если $x \ne y$ и $f(x) = f(y)$, то для любого $h$ из $h \circ f = \mathrm{id}$ следовало бы $x = h(f(x)) = h(f(y)) = y$ — противоречие. Для `carryInd` при любом хвосте `tail` входы `false :: false :: tail` и `true :: false :: tail` различны, но оба дают `0`.

3.  Прямое вычисление на `{0, 1}²`:
    
    - `altSum2 add2 = 0 - 1 - 1 + 2 = 0`;
    - `altSum2 (threshEq2 ∘ add2) = 0 - 0 - 0 + 1 = 1 ≠ 0`.
        То же равенство подтверждается на 4-тактовой лексикографической мировой линии `worldlineAltSum 2`. Машинная проверка: `lean/Constructive/DiscreteMorphismsCategory.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
