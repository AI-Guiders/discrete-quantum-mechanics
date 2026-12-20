# Вывод бездиссипативного коридора Гука ниже порога 41

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `condensed-matter` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Бездиссипативный коридор Гука ниже порога 41](../claims/hooke-lossless-corridor-41.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

Для любого $d\varphi \in [0, 40]$ выполняется $d\varphi < \Delta\varphi_{\mathrm{disc}} = 41 < Q_\square = 128$, откуда $S(d\varphi) = d\varphi$, $|\mathrm{wrap}_{512}(d\varphi)| = d\varphi$, частное ветви $\lfloor(d\varphi + 256)/512\rfloor = 0$, а пороговый оператор трения обнуляется, что даёт нулевое циклическое накопление повреждений.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
