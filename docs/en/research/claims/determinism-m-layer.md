# Детерминизм M-слоя

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Proposition`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `102/187` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/02-axioms/sec-determinism.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/02-axioms/sec-determinism.tex)

## Prerequisites

- [Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)

## Утверждение

Поскольку новое состояние есть функция предыдущего,

$$
\Psi^{t+1} = g(\Psi^t),
$$

на каждом такте значение одно, и траектория $\Psi^t$ восстанавливается из $\Psi^0$ и правила $g$ (правая часть при фиксированном $\Psi^t$ однозначна; индукция по $t$).

На $T$-слое частота исхода есть квадрат модуля амплитуды; она возникает из динамического хаоса фаз и грубости прибора. Закон $g$ и его обратимость — [обратимая двухшаговая эволюция](02c-reversible-two-step-evolution.md), следствия невозможности тепловой смерти — [тепловая смерть $M$-слоя невозможна](heat-death-impossible-m-layer.md).

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
