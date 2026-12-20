# CE-M-05: проверка опыта Штерна–Герлаха и двойного накрытия SU(2)

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Теорема A4: спинорная когерентность U(1) x SU(2)](../claims/09c-a4-spinor-coherence.md)
    - **Experiment Plan:** [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Seed / start:** `VACUUM_BOIL`
    - **Run parameters:** `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены двухканальное расщепление $\pm p_{\mathrm{floor}}(K)$ ($p_{\mathrm{floor}}(K)\,h_L(K) = s_0$) и спинорное двойное накрытие: $|\psi(2\pi) + \psi| < 10^{-7}$, $|\psi(4\pi) - \psi| < 2 \times 10^{-7}$ (`PASS`).

*[CQM]: Continuous Quantum Mechanics
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
