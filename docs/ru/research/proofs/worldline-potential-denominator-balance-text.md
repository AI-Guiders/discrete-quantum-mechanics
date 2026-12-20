# Вывод баланса потенциала и знаменателя ворот

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля](../claims/worldline-potential-denominator-balance.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean)

В каждой точке $x \in \Lambda_{\mathrm{FCC}}$ сумма пространственного градиентного потенциала $\mathcal{U}_{\mathrm{grad}}(x, t) = \sum_{y \in O_2(3)} M(x) M(x+y)\bigl(Q_\square - C(d\varphi_y)\bigr)$ и знаменателя $D_{\mathrm{raw}}(x, t) = \varepsilon(3) + Q_\square M(x)^2 + \sum_{y \in O_2(3)} M(x) M(x+y)\,C(d\varphi_y)$ тождественно сокращает все фазовые проекции $C(d\varphi_y)$, оставляя $Q_\square M(x)\bigl(\Sigma_\mu(x) + M(x)\bigr) + \varepsilon(3)$, не зависящее от такта $t$.

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
