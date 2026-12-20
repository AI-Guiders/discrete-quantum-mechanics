# Вывод полевых плотностей Лагранжиана и Гамильтониана на C_13

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Полевые плотности Лагранжиана и Гамильтониана на решётке FCC](../claims/world-field-lagrangian-hamiltonian.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean)

1.  Для центрального узла с нулевой разностью фаз $S(0) = 0$ и $C(0) = Q_\square = 128$, откуда $M^2 S(0) = 0$ и $\mathcal{Z}_{\mathrm{imag}}^{\mathcal{C}_{13}} = \mathcal{Z}_{\mathrm{imag}}^{O_2}$, а $\mathcal{Z}_{\mathrm{real}}^{\mathcal{C}_{13}} = 128 M^2 + \mathcal{Z}_{\mathrm{real}}^{O_2}$.
2.  При старте из покоя ($\mathcal{T}_{\mathrm{time}}^{(0)} = 0$) определения $\mathcal{L}_{\mathrm{world}} = \mathcal{T}_{\mathrm{time}} - \mathcal{U}_{\mathrm{grad}}$ и $\mathcal{H}_{\mathrm{world}} = \mathcal{T}_{\mathrm{time}} + \mathcal{U}_{\mathrm{grad}}$ дают $\mathcal{H}_{\mathrm{world}}^{(0)} = -\mathcal{L}_{\mathrm{world}}^{(0)} = \mathcal{U}_{\mathrm{grad}}^{(0)}$.

*[FCC]: Face-Centered Cubic lattice
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
