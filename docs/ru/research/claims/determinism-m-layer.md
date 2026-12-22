# Детерминизм M-слоя

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `102/187` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/02-axioms/sec-determinism.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/02-axioms/sec-determinism.tex)

## Предпосылки

- [Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)

## Утверждение

Поскольку новое состояние есть функция предыдущего,

$$
\Psi^{t+1} = g(\Psi^t),
$$

на каждом такте значение одно, и траектория $\Psi^t$ восстанавливается из $\Psi^0$ и правила $g$ (правая часть при фиксированном $\Psi^t$ однозначна; индукция по $t$).

На $T$-слое частота исхода есть квадрат модуля амплитуды; она возникает из динамического хаоса фаз и грубости прибора. Закон $g$ и его обратимость — [обратимая двухшаговая эволюция](02c-reversible-two-step-evolution.md), следствия невозможности тепловой смерти — [тепловая смерть $M$-слоя невозможна](heat-death-impossible-m-layer.md).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
