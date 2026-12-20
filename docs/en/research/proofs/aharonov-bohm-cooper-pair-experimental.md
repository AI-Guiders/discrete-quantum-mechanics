# CE-M-05: проверка эффекта Ааронова–Бома для 1e и 2e на сиде VACUUM_BOIL

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `condensed-matter` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Куперовский 2e-ротатор на фазовом кольце Z/512Z](../claims/cooper-pair-2e-rotator.md)
    - **Experiment Plan:** [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Seed / start:** `VACUUM_BOIL`
    - **Run parameters:** `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены кривые Ааронова–Бома:


-  одиночный заряд $1e$: $I(0) = I(512) = 52$, $I(256) = 0$;
-  куперовская пара $2e$: $I(128) = 0$, $I(256) = 52$ (`PASS`).

*[CQM]: Continuous Quantum Mechanics
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
