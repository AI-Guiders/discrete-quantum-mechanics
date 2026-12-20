# Фазовое геодинамо и инверсии магнитного поля на полупороге плотности Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `122/136` · **Язык:** `ru-RU`

## Предпосылки

- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

При сжатии гранецентрированного внутреннего ядра планеты выше [полупорога плотности Паули](../definitions/pauli-density-threshold.md "") $P_{\mathrm{Pauli}}(3) = 2048$:


$$
\mu_{\min} = 46 \implies \mu_{\min}^2 = 2116 > 2048 = P_{\mathrm{Pauli}}(3),
$$


срабатывает антиподальный затвор Паули $\Phi_{\mathrm{Pauli}} = 256$, перебрасывающий рёберную фазу и порождающий квантованные вихревые кольца магнитного потока ($n_f \in \mathbb{Z}$) на границе внутреннего и внешнего ядра, что вызывает квазипериодические инверсии магнитного поля.

## Доказательство (`Text`): [Вывод фазового геодинамо на пороге Паули P_Pauli = 2048](../proofs/planetary-phase-geodynamo-pauli-flip-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch09.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch09.md)

1.  По [определению полупорога плотности Паули](../definitions/pauli-density-threshold.md "") $P_{\mathrm{Pauli}}(3) = 4096 / 2 = 2048$, и наименьшая целая амплитуда $\mu \in [1, 64]$ с $\mu^2 > 2048$ равна $\mu = 46$ ($45^2 = 2025 < 2048 < 2116 = 46^2$).
2.  При $\mu^2 > 2048$ срабатывает антиподальный затвор $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")), который перебрасывает рёберную фазу на полуоборот кольца $\mathbb{Z}/512\mathbb{Z}$ и по теореме о квантовании потока ([12a](../claims/12a-a10-flux-quantization.md "")) рождает замкнутые вихревые кольца с ненулевым потоком Черна при нулевой кубической дивергенции $d_2 B = 0$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
