# Вывод L1-закона сохранения связи и седла 128

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `chemistry` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](../claims/chemical-bond-l1-and-saddle-128.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

По лемме [04c](../claims/04c-square-face-l1-identity.md "") $|C(A)| + |S(A)| = 128$ для любого $A \in \mathbb{Z}$. Умножение на $b\,\mu_x\mu_y > 0$ даёт $|\mathcal{E}_{\mathrm{bond}}(A)| + |\mathcal{J}_{\mathrm{rxn}}(A)| = 128\,b\,\mu_x\mu_y$, причём $C(A) > 0$ при $|A| < 128$, $C(128) = 0$ ($S(128) = 128$) в седле и $C(A) < 0$ при $|A| \in (128, 256]$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
