# Машинное доказательство единственности шага Верле A13 в Lean 4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [10. Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Теорема:** `verlet_coefficients_uniqueness_from_a13, a13_verlet_from_clock_shift_and_unit_symplectic_det`

В `lean/MtCarrier/PolarVerletParabola.lean` доказаны:
- `verlet_coefficients_uniqueness_from_a13` — единственность $(\alpha, \beta) = (2, -1)$ из $\alpha + \beta = 1$ и $-\beta = 1$;
- `a13_verlet_from_clock_shift_and_unit_symplectic_det` — точная обратимость шага Верле в целых числах без вещественных вычислений.
