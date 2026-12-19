# Машинное доказательство положительности знаменателя D >= 8192 (WorldTrajectory.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Теорема:** `gravity_denominator_strictly_positive_floor_8192`

Формальная верификация строгой положительности знаменателя $D(y, t) \ge 8\,192 > 0$ для всех узлов и тактов эволюции.
