# Машинное доказательство A7 в Lean 4 (PolarVerletParabola.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](../claims/11a-a7-density-ceiling.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Теорема:** `a7_quarter_disk_step_invariant`

В `lean/MtCarrier/PolarVerletParabola.lean` теорема `a7_quarter_disk_step_invariant` формально доказывает инвариантность ограничения четверть-диска $\mu_0^2 + \mu_1^2 \le K_P^2 = 4096$ на каждом шаге эволюции.
