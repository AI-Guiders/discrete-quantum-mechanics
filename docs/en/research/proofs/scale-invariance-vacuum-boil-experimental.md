# CE-M-05: побитовая инвариантность траекторий на 5 этажах масштаба K

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Тождественное сокращение масштаба этажа K в геометрии O_2(3), кванте действия и операторе ворот](../claims/scale-invariance-action-and-cuboctahedron.md)
    - **Experiment Plan:** [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Seed / start:** `VACUUM_BOIL`
    - **Run parameters:** `python verify_principles.py --suite qm; K in [1, 8.97e26]`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждено побитовое совпадение траекторий автомата $\mathbb{Z}_{512}[i]^2$ и равенство $s_{\mathrm{floor}}(K) = s_0$ на всех пяти этажах масштаба (`planck`, `star_2`, `compton`, `bohr`, `lyman`) при $K \in [1,\, 8{,}97 \times 10^{26}]$ (`PASS`).

*[CQM]: Continuous Quantum Mechanics
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
