# Машинное доказательство A14 в Lean 4 (WorldTrajectory.lean / FaceAlgebra.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](../claims/11d-a14-u1-cpt-symmetry.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Теорема:** `a14_u1_global_phase_shift_invariance`

- `a14_u1_global_phase_shift_invariance` (`lean/MtCarrier/WorldTrajectory.lean`) — строгая инвариантность разностей фаз при глобальном сдвиге $\varphi \mapsto \varphi + c$.
- `projC_even_projS_odd_interior` (`lean/MtCarrier/FaceAlgebra.lean`) — чётность $C(-a) = C(a)$ и нечётность $S(-a) = -S(a)$ на квадратной грани.
