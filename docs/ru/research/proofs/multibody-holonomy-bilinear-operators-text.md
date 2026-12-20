# Вывод билинейности операторов окружения

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Билинейные операторы многочастичного окружения](../claims/multibody-holonomy-bilinear-operators.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

Операторы $\zeta_{\mathrm{real}}(\mu_x, \mathrm{env})$ и $\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env})$ определены как конечные суммы по элементам списка $\mathrm{env}$, откуда следует строгая линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
