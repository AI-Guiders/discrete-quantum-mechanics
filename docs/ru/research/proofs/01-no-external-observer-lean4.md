# Формальное доказательство в Lean 4 (Spec.lean / HardwarePhotovoltaics.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](../claims/01-no-external-observer.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean)
    - **Теорема:** `internal_observer_no_outside_lattice_and_sat_semantic_isomorphism_operator`

- `internal_observer_no_outside_lattice_and_sat_semantic_isomorphism_operator` (`lean/MtCarrier/HardwarePhotovoltaics.lean`) — формализация невозможности внешнего наблюдателя вне решётки в рамках конструктивного контура `MtCarrier`.
- `d1_d0_zero` и `discrete_gauss_law_cube_zero` (`lean/MtCarrier/HolonomyMaxwell.lean`) — машинная проверка точной нильпотентности кограничных операторов $d_1 \circ d_0 = 0$ и $d_2 \circ d_1 = 0$.
