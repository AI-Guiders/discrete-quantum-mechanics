# Шаг эволюции строго по ближайшему двухосевому ребру

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Lemma`) · **Domain:** `lattice-geometry` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `10/136` · **Language:** `ru-RU`

## Prerequisites

- [Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)

## Утверждение

За один элементарный такт $\tau$ возбуждение переходит только к непосредственному соседу вдоль ребра $\mathbf{e} = \pm\mathbf{e}_i \pm \mathbf{e}_j$ ($i < j$).

## Proof (`Text`): [Текстовое доказательство шага по ближайшему двухосевому ребру](../proofs/05-nearest-edge-step-text.md)

*Source:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

В силу дискретности и неделимости элементарного объёма ([02b](../claims/02b-finite-cell-register.md "")) промежуточных дробных положений между узлами решётки не существует, а локальность причинного взаимодействия за один такт допускает передачу состояния только непосредственному соседу без перескока через узел.


На чисто осевой кубической сетке ($\pm\mathbf{e}_i$) поворот траектории на ортогональную ось требует двух тактов: в промежуточном узле автомат был бы вынужден хранить ось прихода во внешней памяти, что запрещено утверждением [02b](../claims/02b-finite-cell-register.md ""). Следовательно, каждый элементарный шаг обязан иметь ненулевые проекции на две ортогональные оси сразу, то есть происходить по ближайшему двухосевому ребру.

## Dependents

- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
