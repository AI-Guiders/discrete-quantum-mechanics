# Конструктивное доказательство единственности d = 3 в Lean 4 (MtCarrier/Spec.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [03. Физическое происхождение уравнения Каталана и единственность d = 3](../claims/03-catalan-equation.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Теорема:** `catalan_lock_iff_d3, eq_three_of_catalan_lock`

В первом контуре (`lean/MtCarrier/Spec.lean`, без `Classical.choice` и без `sorry`, под аудитом `AxiomGuard.lean`) уравнение Каталана формализовано через мощности бинарных состояний ветвления и переходов осей:

- `catalan_lock_eq_branching_axis_cardinalities (d : Nat)` — равенство мощностей множеств ветвления и осевых переходов эквивалентно `CatalanLock d` (`1 + 2^d = d * d`);
- `catalan_lock_iff_d3 (d : Nat)` и `eq_three_of_catalan_lock (d : Nat)` — конструктивное доказательство импликации `CatalanLock d → d = 3` для всех натуральных $d \in \mathbb{N}$ и цепного правила `CatalanLaw`.
