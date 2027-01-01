# Каноническая пара фазы и шов замыкания окружности

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `88/202` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/sec-descent-phase-disc.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/sec-descent-phase-disc.tex)

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

## Утверждение

Всякому состоянию $\varphi_{\mathrm{disc}} \in \mathbb{Z}_{512}$ однозначно отвечает каноническая пара $(k_{\Phi}, \varphi_{\mathrm{f}})$ с наименьшим неотрицательным номером сектора $k_{\Phi}$.

Поскольку $13 \times 41 = 533 > 512$ ([бюджет 533](11c-a8-heisenberg-deadband-41.md)), тринадцатый сектор при замыкании полного круга перекрывается с началом отсчёта ровно на $21$ деление:

$$
512 = 13 \cdot 41 - 21 = 533 - 21 .
$$

## Следствия

- [Пространственная фазовая модуляция фона для |w| = 3 ядер и изотропный фон iso_mod2_20](../next-steps/vacuum-boil-seam-21-necessary-for-w3-baryons.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
