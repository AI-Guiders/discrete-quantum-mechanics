# Билинейные операторы многочастичного окружения

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `176/202` · **Язык:** `ru-RU`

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

строго линейны по суперпозиции окружений $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$ (а сокращение масштаба $K^2$ следует из [общей теоремы о сокращении масштаба](scale-invariance-action-and-cuboctahedron.md)).

## Доказательство (`Machine`): [Формальная верификация билинейных операторов окружения и масштабной инвариантности в Lean 4](../proofs/multibody-holonomy-bilinear-operators-lean4.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · `universal_operator_linearity_and_multilinearity, scale_invariance_of_holonomy_and_gate_operators`

## Доказательство (`Text`): [Вывод билинейности операторов окружения](../proofs/multibody-holonomy-bilinear-operators-text.md)

*Lean 4:* [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  **Представление в виде конечных сумм:** для фиксированного центрального узла $\mu_x$ и конечного списка соседей $\mathrm{env} = [e_1, \dots, e_m]$ операторы окружения имеют вид
    $$\zeta_{\mathrm{real}}(\mu_x, \mathrm{env}) = \sum_{e \in \mathrm{env}} w_{\mathrm{real}}(\mu_x, e), \qquad \zeta_{\mathrm{imag}}(\mu_x, \mathrm{env}) = \sum_{e \in \mathrm{env}} w_{\mathrm{imag}}(\mu_x, e),$$
    где локальные вклады $w_{\mathrm{real}}, w_{\mathrm{imag}}$ зависят только от пары $(\mu_x, e)$ и не зависят от остальных элементов списка.

2.  **Аддитивность по конкатенации $\mathrm{env}_1 \mathbin{++} \mathrm{env}_2$:** индукцией по первому списку $\mathrm{env}_1$:
    
    - база $\mathrm{env}_1 = []$: $\sum_{e \in \mathrm{env}_2} w = 0 + \sum_{e \in \mathrm{env}_2} w$;
    - шаг $\mathrm{env}_1 = h :: t$: $w(\mu_x, h) + \sum_{e \in t \mathbin{++} \mathrm{env}_2} w = w(\mu_x, h) + \sum_{e \in t} w + \sum_{e \in \mathrm{env}_2} w$.
        То же равенство выполнено для $\zeta_{\mathrm{imag}}$.

3.  **Однородность по кратности $\alpha \in \mathbb{N}$:** повторение списка окружения $\alpha$ раз даёт сумму из $\alpha$ одинаковых слагаемых, т. е. $\alpha \cdot \zeta(\mu_x, \mathrm{env})$. Объединение (2) и (3) даёт точную линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$ без приближений. Машинная проверка: `lean/MtCarrier/MendeleevPeriodicTable.lean`.

## Следствия

- [Открытие каталитических ворот в инкапсулированном 3D-автомате](encapsulated-3d-catalytic-gate.md)
- [Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова](markov-blanket-environment-homomorphism.md)
- [Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля](worldline-potential-denominator-balance.md)
- [Метод функционала плотности (DFT Кон–Шэма)](../theories/kohn-sham-dft.md)

*[DAG]: Ориентированный ациклический граф
*[DFT]: Метод функционала плотности (Density Functional Theory)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
