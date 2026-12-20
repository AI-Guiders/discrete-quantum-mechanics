# Вывод фазового геодинамо на пороге Паули P_Pauli = 2048

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Фазовое геодинамо и инверсии магнитного поля на полупороге плотности Паули](../claims/planetary-phase-geodynamo-pauli-flip.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch09.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch09.md)

1.  По [определению полупорога плотности Паули](../definitions/pauli-density-threshold.md "") $P_{\mathrm{Pauli}}(3) = 4096 / 2 = 2048$, и наименьшая целая амплитуда $\mu \in [1, 64]$ с $\mu^2 > 2048$ равна $\mu = 46$ ($45^2 = 2025 < 2048 < 2116 = 46^2$).
2.  При $\mu^2 > 2048$ срабатывает антиподальный затвор $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")), который перебрасывает рёберную фазу на полуоборот кольца $\mathbb{Z}/512\mathbb{Z}$ и по теореме о квантовании потока ([12a](../claims/12a-a10-flux-quantization.md "")) рождает замкнутые вихревые кольца с ненулевым потоком Черна при нулевой кубической дивергенции $d_2 B = 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
