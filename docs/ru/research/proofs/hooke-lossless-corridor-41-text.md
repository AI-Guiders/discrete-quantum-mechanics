# Вывод бездиссипативного коридора Гука ниже порога 41

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Бездиссипативный коридор Гука ниже порога 41](../claims/hooke-lossless-corridor-41.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

Для любого $d\varphi \in [0, 40]$ выполняется $d\varphi < \Delta\varphi_{\mathrm{disc}} = 41 < Q_\square = 128$, откуда $S(d\varphi) = d\varphi$, $|\mathrm{wrap}_{512}(d\varphi)| = d\varphi$, частное ветви $\lfloor(d\varphi + 256)/512\rfloor = 0$, а пороговый оператор трения обнуляется, что даёт нулевое циклическое накопление повреждений.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
