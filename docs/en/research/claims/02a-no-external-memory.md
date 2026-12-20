# Отсутствие внешней памяти у физической природы

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `2/165` · **Language:** `ru-RU`

## Prerequisites

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](01-no-external-observer.md)

## Утверждение

Физическая природа $\mathfrak{U}$ не имеет внешнего запоминающего устройства («внешнего буфера» вне $\mathfrak{U}$), в который можно записывать или из которого можно считывать состояния.

## Proof (`Text`): [Текстовое доказательство отсутствия внешней памяти](../proofs/02a-no-external-memory-text.md)

*Source:* [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1.  Всякое устройство памяти, с которым система $\mathfrak{U}$ способна обмениваться состояниями (записывать или считывать данные), физически взаимодействует с $\mathfrak{U}$.
2.  По [01](../claims/01-no-external-observer.md "") любая физически взаимодействующая подсистема уже является частью $\mathfrak{U}$, а любая внешняя сущность $\mathcal{E}_{\mathrm{ext}} \notin \mathfrak{U}$ лежит в ядре проекции $\ker\Pi$ и даёт тождественно нулевой вклад во все физические потоки.
3.  Следовательно, вся память, участвующая в эволюции, обязана размещаться внутри самой $\mathfrak{U}$.

## Dependents

- [Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)
- [Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)
- [Физическая машина Тьюринга ФМТ (сорт M)](../definitions/turing-machine-m.md)
- [2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр](../diary/2026-12-19-01-descent-from-continuum-to-nodes.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
