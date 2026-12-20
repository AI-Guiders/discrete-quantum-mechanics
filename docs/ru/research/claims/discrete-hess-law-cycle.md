# Дискретный закон Гесса на замкнутом цикле Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `94/136` · **Язык:** `ru-RU`

## Предпосылки

- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)

Суммарная энтальпия одношаговых приращений энергии связи вдоль полного замкнутого цикла на $\mathbb{Z}/512\mathbb{Z}$ тождественно равна нулю (дискретный закон Гесса):


$$
\sum_{\varphi = 0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr) \equiv 0.
$$

## Доказательство (`Machine`): [Формальная верификация дискретного закона Гесса в Lean 4](../proofs/discrete-hess-law-cycle-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `hess_law_and_catalytic_cycle_zero_enthalpy`

## Доказательство (`Text`): [Вывод дискретного закона Гесса на замкнутом цикле Z/512Z](../proofs/discrete-hess-law-cycle-text.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

В силу $512$-периодичности $\mathcal{E}_{\mathrm{bond}}(512) = \mathcal{E}_{\mathrm{bond}}(0)$ на $\mathbb{Z}/512\mathbb{Z}$ сумма одношаговых приращений по полному замкнутому циклу телескопически равна нулю: $\sum_{\varphi = 0}^{511} (\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)) = \mathcal{E}_{\mathrm{bond}}(512) - \mathcal{E}_{\mathrm{bond}}(0) = 0$.

## Следствия

- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
