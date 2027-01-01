# Вывод отношения голономного гало Omega_halo / Omega_b = 16/3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`
    - **Доказывает:** [Голономное гало вакуума и отношение Omega_halo / Omega_b = 16/3](../next-steps/holonomic-halo-ratio-16-3.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean)

1.  **Параметры оболочки $O_2(3)$:** пространственная размерность $d = 3$, число треугольных граней $|\triangle| = 2^d = 8$, четверть фазового кольца $Q_\square = 128$ ([04c](../claims/04c-square-face-l1-identity.md)).

2.  **Расчёт канальных ёмкостей при когерентном сдвиге $A_{\mathrm{coh}} = 139$** ([22e](../claims/22e-coherent-barrier-collapse-139.md)):
    
    - ёмкость ореола голономии (два направления обхода по каждой из $|\triangle| = 8$ треугольных граней):
        $$W_{\mathrm{halo}} = 2\,|\triangle|\,Q_\square = 2 \cdot 8 \cdot 128 = 2048;$$
    
    - ёмкость $3\mathrm{D}$-ядра (барионные каналы по $d = 3$ осям):
        $$W_{\mathrm{core}} = d\,Q_\square = 3 \cdot 128 = 384.$$

3.  **Отношение (сокращение $Q_\square$):**
    $$\frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2\,|\triangle|\,Q_\square}{d\,Q_\square} = \frac{2 \cdot 8}{3} = \frac{16}{3} \approx 5{,}333.$$

4.  **Статус (`draft`):** тождество проверено в `lean/MtCarrier/CosmologyHalo.lean`; космологическое отождествление отношения канальных ёмкостей с наблюдаемым $\Omega_{\mathrm{DM}} / \Omega_b$ требует отдельного вывода из эволюции крупномасштабной структуры.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
