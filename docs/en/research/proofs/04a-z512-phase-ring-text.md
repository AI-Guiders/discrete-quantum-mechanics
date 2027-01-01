# Текстовое доказательство мощности фазовой группы N_ring = 512

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
    - **Proof kind:** `Text`
    - **File:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1.  **Число состояний конечного регистра:** каждая двоичная ячейка имеет разрядность $m = d^2 = 3^2 = 9$ бит ([04d](../claims/04d-cell-register-bitwidth.md)), следовательно, множество всех двоичных слов длины $9$ имеет мощность:
    $$N_{\mathrm{ring}} = 2^m = 2^9 = 512.$$

2.  **Групповая операция:** локальная эволюция переводит состояние $a \in \{0, \dots, 511\}$ в $(a + b) \bmod 512$. Эта операция:
    
    - замкнута на множестве размера $512$, ассоциативна и коммутативна;
    - имеет единицу $0$ и единственный обратный элемент $(-a) \bmod 512$ для каждого $a$.

3.  **Запрет внутреннего умножения:** тем самым фазовое пространство каждой ячейки несёт структуру **циклической аддитивной группы** $(\mathbb{Z}/512\mathbb{Z}, +)$ без введения кольцевого умножения на самом регистре (нелинейность возникает лишь при переносе через пороги `41` и `256`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
