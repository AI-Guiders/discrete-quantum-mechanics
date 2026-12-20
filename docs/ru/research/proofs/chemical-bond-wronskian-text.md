# Вывод постоянного разностного вронскиана химической связи

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Постоянный разностный вронскиан химической связи на Z/512Z](../claims/chemical-bond-wronskian.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

Для единичной связи ($b = \mu_x = \mu_y = 1$) имеем $\mathcal{E}_{\mathrm{bond}}(\varphi) = C(\varphi)$ и $\mathcal{J}_{\mathrm{rxn}}(\varphi) = S(\varphi)$, которые образуют дискретный ротатор на $\mathbb{Z}/512\mathbb{Z}$ с параметром $Q = Q_\square = 128$. По [теореме о постоянном вронскиане](../claims/26a-constant-wronskian-and-newton-leibniz.md "") разностный вронскиан $C(\varphi)S(\varphi+1) - S(\varphi)C(\varphi+1) \equiv 128$ во всех точках $\mathbb{Z}/512\mathbb{Z}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
