# Вывод дискретного закона Гесса на замкнутом цикле Z/512Z

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `chemistry` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Дискретный закон Гесса на замкнутом цикле Z/512Z](../claims/discrete-hess-law-cycle.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

В силу $512$-периодичности $\mathcal{E}_{\mathrm{bond}}(512) = \mathcal{E}_{\mathrm{bond}}(0)$ на $\mathbb{Z}/512\mathbb{Z}$ сумма одношаговых приращений по полному замкнутому циклу телескопически равна нулю: $\sum_{\varphi = 0}^{511} (\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)) = \mathcal{E}_{\mathrm{bond}}(512) - \mathcal{E}_{\mathrm{bond}}(0) = 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
