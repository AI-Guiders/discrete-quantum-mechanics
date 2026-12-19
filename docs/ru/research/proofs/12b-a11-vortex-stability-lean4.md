# Машинное доказательство A11 (HolonomyMaxwell.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [12b. Теорема A11: топологическая устойчивость вихрей](../claims/12b-a11-vortex-stability.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Теорема:** `shared_edge_charge_conservation`

Формальная верификация точного сохранения суммарного заряда $\Delta n_{f_+} + \Delta n_{f_-} = 0$ при перебросе общего ребра $e = f_+ \cap f_-$.
