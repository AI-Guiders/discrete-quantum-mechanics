# Кольцевой квадрат q: функция класса и границы инвариантности

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Proposition`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `153/187` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Prerequisites

- [Спинор (сорт M)](../definitions/spinor-m.md)

## Утверждение

Для дорожек $u, v \in \mathbb{Z}_{2^{b}}$ компоненты [спинора](../definitions/spinor-m.md) положим кольцевой квадрат

$$
q(z) := (u^2 + v^2) \bmod 2^{b}.
$$

1.  **$q$ не зависит от разреза.** Сдвиг представителя на полный период $u \mapsto u + 2^{b}$ не меняет $q$: $2 \cdot 2^{b} u + (2^{b})^2 \equiv 0 \pmod{2^{b}}$. Следовательно $q$ есть функция класса, а не координаты, и это единственная величина, которая ведёт себя как модуль, но определена на кольце честно.
2.  **$q$ инвариантен для поворота и не инвариантен для шага.** Точный поворот (умножение на единицу) сохраняет $q$ поячеечно. Шаг эволюции содержит, кроме поворота, сложение по схеме «лягушки», поэтому $q$ поячеечно не сохраняется: измерение на сиде с открытыми воротами даёт сохранение $q$ в $94\%$ ячеек за $32$ такта.

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
