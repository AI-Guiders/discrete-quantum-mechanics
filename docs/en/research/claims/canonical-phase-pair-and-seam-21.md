# Каноническая пара фазы и шов замыкания окружности

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Proposition`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `86/187` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/sec-descent-phase-disc.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/sec-descent-phase-disc.tex)

## Prerequisites

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

## Утверждение

Всякому состоянию $\varphi_{\mathrm{disc}} \in \mathbb{Z}_{512}$ однозначно отвечает каноническая пара $(k_{\Phi}, \varphi_{\mathrm{f}})$ с наименьшим неотрицательным номером сектора $k_{\Phi}$.

Поскольку $13 \times 41 = 533 > 512$ ([бюджет 533](11c-a8-heisenberg-deadband-41.md)), тринадцатый сектор при замыкании полного круга перекрывается с началом отсчёта ровно на $21$ деление:

$$
512 = 13 \cdot 41 - 21 = 533 - 21 .
$$

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
