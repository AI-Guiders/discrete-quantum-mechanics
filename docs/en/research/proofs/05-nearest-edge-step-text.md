# Текстовое доказательство шага по ближайшему двухосевому ребру

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `lattice-geometry` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Шаг эволюции строго по ближайшему двухосевому ребру](../claims/05-nearest-edge-step.md)
    - **Proof kind:** `Text`
    - **File:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

В силу дискретности и неделимости элементарного объёма ([02b](../claims/02b-finite-cell-register.md "")) промежуточных дробных положений между узлами решётки не существует, а локальность причинного взаимодействия за один такт допускает передачу состояния только непосредственному соседу без перескока через узел.


На чисто осевой кубической сетке ($\pm\mathbf{e}_i$) поворот траектории на ортогональную ось требует двух тактов: в промежуточном узле автомат был бы вынужден хранить ось прихода во внешней памяти, что запрещено утверждением [02b](../claims/02b-finite-cell-register.md ""). Следовательно, каждый элементарный шаг обязан иметь ненулевые проекции на две ортогональные оси сразу, то есть происходить по ближайшему двухосевому ребру.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
