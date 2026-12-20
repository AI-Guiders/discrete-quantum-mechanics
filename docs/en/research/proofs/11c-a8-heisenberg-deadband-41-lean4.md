# Машинное доказательство A8 и единственности делимости 41 в Lean 4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Теорема:** `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41`

- `heisenberg_divisibility_d3` и `heisenberg_divisibility_lock_unique_d3_up_to_8` (`lean/MtCarrier/Spec.lean`) — доказательство того, что целочисленная делимость `(2^(1+2^d) + (1+2d(d-1)) + 2^d) mod (1+2d(d-1)) = 0` однозначно выделяет $d = 3$ и даёт $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
- `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41` (`lean/MtCarrier/WorldTrajectory.lean`) — формализация затвора $|\Phi| < 41 \implies \widehat{n}_E = 0$.
