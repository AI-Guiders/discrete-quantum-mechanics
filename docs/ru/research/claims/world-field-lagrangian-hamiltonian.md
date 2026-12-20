# Полевые плотности Лагранжиана и Гамильтониана на решётке FCC

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `186/190` · **Язык:** `ru-RU`

## Предпосылки

- [Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля](worldline-potential-denominator-balance.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)](../operators/verlet-lagrangian-hamiltonian-operators.md)

Для трёхмерного поля на решётке $\Lambda_{\mathrm{FCC}}$ в $13$-узловой звезде $\mathcal{C}_{13} = \{0\} \cup O_2(3)$:


1.  включение центрального узла не меняет нечётный числитель ($\mathcal{Z}_{\mathrm{imag}}^{\mathcal{C}_{13}} \equiv \mathcal{Z}_{\mathrm{imag}}^{O_2}$) и выделяет в чётном знаменателе квадратичный вклад амплитуды:


$$
D_{\mathrm{raw}}(\mathbf{x}) \equiv 128\,M(\mathbf{x})^2 + \mathcal{Z}_{\mathrm{real}}^{O_2}(\mathbf{x}) + \varepsilon(3);
$$


2.  плотности полевого Лагранжиана $\mathcal{L}_{\mathrm{world}} := \mathcal{T}_{\mathrm{time}} - \mathcal{U}_{\mathrm{grad}}$ и Гамильтониана $\mathcal{H}_{\mathrm{world}} := \mathcal{T}_{\mathrm{time}} + \mathcal{U}_{\mathrm{grad}}$ в начальном состоянии покоя ($t = 0$) удовлетворяют


$$
\mathcal{H}_{\mathrm{world}}^{(0)}(\mathbf{x}) = -\mathcal{L}_{\mathrm{world}}^{(0)}(\mathbf{x}) = \mathcal{U}_{\mathrm{grad}}^{(0)}(\mathbf{x}).
$$

## Доказательство (`Machine`): [Формальная верификация полевых Лагранжиана и Гамильтониана в Lean 4](../proofs/world-field-lagrangian-hamiltonian-lean4.md)

*Lean 4:* [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean) · `world_field_lagrangian_hamiltonian_and_worldline_denom_balance_operator`

## Доказательство (`Text`): [Вывод полевых плотностей Лагранжиана и Гамильтониана на C_13](../proofs/world-field-lagrangian-hamiltonian-text.md)

*Lean 4:* [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean)

1.  Для центрального узла с нулевой разностью фаз $S(0) = 0$ и $C(0) = Q_\square = 128$, откуда $M^2 S(0) = 0$ и $\mathcal{Z}_{\mathrm{imag}}^{\mathcal{C}_{13}} = \mathcal{Z}_{\mathrm{imag}}^{O_2}$, а $\mathcal{Z}_{\mathrm{real}}^{\mathcal{C}_{13}} = 128 M^2 + \mathcal{Z}_{\mathrm{real}}^{O_2}$.
2.  При старте из покоя ($\mathcal{T}_{\mathrm{time}}^{(0)} = 0$) определения $\mathcal{L}_{\mathrm{world}} = \mathcal{T}_{\mathrm{time}} - \mathcal{U}_{\mathrm{grad}}$ и $\mathcal{H}_{\mathrm{world}} = \mathcal{T}_{\mathrm{time}} + \mathcal{U}_{\mathrm{grad}}$ дают $\mathcal{H}_{\mathrm{world}}^{(0)} = -\mathcal{L}_{\mathrm{world}}^{(0)} = \mathcal{U}_{\mathrm{grad}}^{(0)}$.

## Следствия

- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
