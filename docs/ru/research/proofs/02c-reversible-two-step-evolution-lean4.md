# Формальное доказательство обратимости без тепловыделения Ландауэра в Lean 4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [02c. Обратимость и двухтактовость локальной эволюции](../claims/02c-reversible-two-step-evolution.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/ReversibleComputing.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ReversibleComputing.lean)
    - **Теорема:** `reversible_computing_zero_landauer_heat_and_paradox_resolutions_operator`

В `lean/MtCarrier/ReversibleComputing.lean` теорема `reversible_computing_zero_landauer_heat_and_paradox_resolutions_operator` формализует обратимость дискретной динамики без стирания информации и без диссипации Ландауэра для произвольного $d$ по `CatalanLaw`.
