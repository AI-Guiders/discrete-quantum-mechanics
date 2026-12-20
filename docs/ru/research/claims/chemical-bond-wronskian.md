# Постоянный разностный вронскиан химической связи на Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `89/136` · **Язык:** `ru-RU`

## Предпосылки

- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)

Для единичной химической связи ($b = \mu_x = \mu_y = 1$) со связывающей энергией $\mathcal{E}_{\mathrm{bond}}(\varphi) = C(\varphi)$ и реакционным током $\mathcal{J}_{\mathrm{rxn}}(\varphi) = S(\varphi)$ разностный вронскиан тождественно постоянен на всём кольце $\mathbb{Z}/512\mathbb{Z}$:


$$
\forall \varphi \in \mathbb{Z}/512\mathbb{Z}: \quad
\mathcal{E}_{\mathrm{bond}}(\varphi)\,\mathcal{J}_{\mathrm{rxn}}(\varphi+1) - \mathcal{J}_{\mathrm{rxn}}(\varphi)\,\mathcal{E}_{\mathrm{bond}}(\varphi+1) \equiv Q_\square = 128.
$$

## Доказательство (`Machine`): [Формальная верификация постоянного вронскиана связи в Lean 4](../proofs/chemical-bond-wronskian-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `chemical_bond_holonomy_conservation_and_saddle_128`

## Доказательство (`Text`): [Вывод постоянного разностного вронскиана химической связи](../proofs/chemical-bond-wronskian-text.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

Для единичной связи ($b = \mu_x = \mu_y = 1$) имеем $\mathcal{E}_{\mathrm{bond}}(\varphi) = C(\varphi)$ и $\mathcal{J}_{\mathrm{rxn}}(\varphi) = S(\varphi)$, которые образуют дискретный ротатор на $\mathbb{Z}/512\mathbb{Z}$ с параметром $Q = Q_\square = 128$. По [теореме о постоянном вронскиане](../claims/26a-constant-wronskian-and-newton-leibniz.md "") разностный вронскиан $C(\varphi)S(\varphi+1) - S(\varphi)C(\varphi+1) \equiv 128$ во всех точках $\mathbb{Z}/512\mathbb{Z}$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
