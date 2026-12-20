# Вывод билинейности операторов окружения и масштабной инвариантности

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Билинейные операторы многочастичного окружения и инвариантность масштаба](../claims/multibody-holonomy-bilinear-operators.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  Операторы $\zeta_{\mathrm{real}}(\mu_x, \mathrm{env})$ и $\zeta_{\mathrm{imag}}(\mu_x, \mathrm{env})$ определены как конечные суммы по элементам списка $\mathrm{env}$, откуда следует строгая линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$.
2.  При масштабировании $(\mu_x, \mu_e) \mapsto (K\mu_x, K\mu_e)$ все слагаемые в $\zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}, Q_\square\mu_x\Sigma\mu, Q_\square\mu_x^2$ и $K^2\varepsilon(3)$ умножаются на $K^2$, откуда $z_{\mathrm{drive}}^{(K)} = K^2 z_{\mathrm{drive}}^{(1)}$ и $D^{(K)} = K^2 D^{(1)}$, следовательно $z_{\mathrm{drive}}^{(K)} D^{(1)} \equiv z_{\mathrm{drive}}^{(1)} D^{(K)}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
