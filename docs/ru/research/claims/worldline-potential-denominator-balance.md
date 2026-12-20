# Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `147/149` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Билинейные операторы многочастичного окружения](multibody-holonomy-bilinear-operators.md)

В каждой точке $x \in \Lambda_{\mathrm{FCC}}$ и на каждом такте эволюции $t$ сумма пространственного градиентного потенциала $\mathcal{U}_{\mathrm{grad}}(x, t)$ и сырого знаменателя ворот $D_{\mathrm{raw}}(x, t)$ определяется только амплитудами $M(x)$ и $\Sigma_\mu(x)$:


$$
\mathcal{U}_{\mathrm{grad}}(x, t) + D_{\mathrm{raw}}(x, t) \equiv Q_\square\, M(x)\,\bigl(\Sigma_\mu(x) + M(x)\bigr) + \varepsilon(3),
$$


и сохраняется инвариантной при фазовой эволюции поля ($t = 0 \to 1 \to 2$).

## Доказательство (`Machine`): [Формальная верификация баланса потенциала и знаменателя в Lean 4](../proofs/worldline-potential-denominator-balance-lean4.md)

*Lean 4:* [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean) · `world_field_lagrangian_hamiltonian_and_worldline_denom_balance_operator`

## Доказательство (`Text`): [Вывод баланса потенциала и знаменателя ворот](../proofs/worldline-potential-denominator-balance-text.md)

*Lean 4:* [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean)

В каждой точке $x \in \Lambda_{\mathrm{FCC}}$ сумма пространственного градиентного потенциала $\mathcal{U}_{\mathrm{grad}}(x, t) = \sum_{y \in O_2(3)} M(x) M(x+y)\bigl(Q_\square - C(d\varphi_y)\bigr)$ и знаменателя $D_{\mathrm{raw}}(x, t) = \varepsilon(3) + Q_\square M(x)^2 + \sum_{y \in O_2(3)} M(x) M(x+y)\,C(d\varphi_y)$ тождественно сокращает все фазовые проекции $C(d\varphi_y)$, оставляя $Q_\square M(x)\bigl(\Sigma_\mu(x) + M(x)\bigr) + \varepsilon(3)$, не зависящее от такта $t$.

## Следствия

- [Полевые плотности Лагранжиана и Гамильтониана на решётке FCC](world-field-lagrangian-hamiltonian.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
