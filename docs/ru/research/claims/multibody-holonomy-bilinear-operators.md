# Билинейные операторы многочастичного окружения и инвариантность масштаба

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `130/144` · **Язык:** `ru-RU`

## Предпосылки

- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)
- [Тождественное сокращение масштаба этажа K в геометрии O_2(3), кванте действия и операторе ворот](scale-invariance-action-and-cuboctahedron.md)

Для центрального узла с амплитудой $\mu_x$ в произвольном многочастичном окружении $\mathrm{env} = [(\mu_e, d\varphi_e)]_{e=1}^m$ на кольце $\mathbb{Z}/512\mathbb{Z}$ с масштабом этажа $K$ и полом $\varepsilon(3) = K_P Q_\square = 8192$ билинейные операторы:


$$
\zeta_{\mathrm{real}}(\mu_x, \mathrm{env}) = \mu_x \sum_{e \in \mathrm{env}} \mu_e\,C(d\varphi_e), \qquad
\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env}) = \mu_x \sum_{e \in \mathrm{env}} \mu_e\,S(d\varphi_e),
$$


$$
z_{\mathrm{drive}} = \zeta_{\mathrm{imag}} + s\bigl(Q_\square \mu_x \Sigma\mu - \zeta_{\mathrm{real}}\bigr), \qquad
D^{(K)} = \max\bigl(\zeta_{\mathrm{real}} + Q_\square \mu_x^2 + K^2 \varepsilon(3),\; K^2 \varepsilon(3)\bigr)
$$


строго линейны по суперпозиции окружений $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$, а при масштабировании $(\mu_x, \Sigma\mu) \mapsto (K\mu_x, K\Sigma\mu)$ множитель $K^2$ тождественно сокращается:


$$
z_{\mathrm{drive}}^{(K)} \cdot D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} \cdot D^{(K)}.
$$

## Доказательство (`Machine`): [Формальная верификация билинейных операторов окружения и масштабной инвариантности в Lean 4](../proofs/multibody-holonomy-bilinear-operators-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `universal_operator_linearity_and_multilinearity, scale_invariance_of_holonomy_and_gate_operators`

## Доказательство (`Text`): [Вывод билинейности операторов окружения и масштабной инвариантности](../proofs/multibody-holonomy-bilinear-operators-text.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  Операторы $\zeta_{\mathrm{real}}(\mu_x, \mathrm{env})$ и $\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env})$ определены как конечные суммы по элементам списка $\mathrm{env}$, откуда следует строгая линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$.
2.  При масштабировании $(\mu_x, \mu_e) \mapsto (K\mu_x, K\mu_e)$ все слагаемые в $\zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}, Q_\square\mu_x\Sigma\mu, Q_\square\mu_x^2$ и $K^2\varepsilon(3)$ умножаются на $K^2$, откуда $z_{\mathrm{drive}}^{(K)} = K^2 z_{\mathrm{drive}}^{(1)}$ и $D^{(K)} = K^2 D^{(1)}$, следовательно $z_{\mathrm{drive}}^{(K)} D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} D^{(K)}$.

## Следствия

- [Открытие каталитических ворот в инкапсулированном 3D-автомате](encapsulated-3d-catalytic-gate.md)
- [Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля](worldline-potential-denominator-balance.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
