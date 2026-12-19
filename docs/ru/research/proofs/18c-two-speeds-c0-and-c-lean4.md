# Машинное доказательство операторного отношения c_0/c (UnifiedOperators.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [18c. Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/UnifiedOperators.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/UnifiedOperators.lean)
    - **Теорема:** `quantum_entanglement_c0_causal_holonomy_and_tsirelson_bound`

Формальная верификация операторного тождества `c0OverCSqOp(d) = d - 1` (`c_0^2 / c^2 = 2` при $d = 3$) и запрета сверхсветовой сигнализации (*no-signaling*) по `CatalanLaw`.
