# Вывод бездиссипативного коридора Гука ниже порога 41

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Бездиссипативный коридор Гука ниже порога 41](../claims/hooke-lossless-corridor-41.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

1.  **Положение внутри первого квадранта:** для любого сдвига $d\varphi \in \{0, 1, \dots, 40\}$ выполняется строгое неравенство
    $$0 \le d\varphi < \Delta\varphi_{\mathrm{disc}} = 41 < Q_\square = 128 < \Phi_{\mathrm{Pauli}} = 256.$$

2.  **Линейность восстанавливающей силы:** на первом квадранте $[0, Q_\square]$ кусочно-линейный ротатор задаётся формулами $C(d\varphi) = Q_\square - d\varphi = 128 - d\varphi$ и $S(d\varphi) = d\varphi$. Следовательно, поперечная восстанавливающая сила строго пропорциональна смещению с единичным коэффициентом (закон Гука).

3.  **Отсутствие переброса ветви:** сдвинутое евклидово деление на $N_{\mathrm{ring}} = 512$ даёт:
    $$q_e(d\varphi) = \left\lfloor \frac{d\varphi + 255}{512} \right\rfloor = 0,$$
    так как $255 \le d\varphi + 255 \le 295 < 512$.

4.  **Нулевая диссипация (порог Гейзенберга):** поскольку $|\mathrm{wrap}_{512}(d\varphi)| = d\varphi < 41$, пороговый оператор энергии даёт $\hat{n}_E(d\varphi) = \lfloor d\varphi / 41 \rfloor = 0$. Внутреннее трение и накопление пластических дефектов при циклировании внутри коридора $[0, 40]$ строго равны нулю. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
