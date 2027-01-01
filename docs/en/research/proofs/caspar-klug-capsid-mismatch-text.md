# Вывод диофантова несовпадения B_3(3) = 147 с оболочками 10k^2 + 2

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `lattice-geometry` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2](../claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md)
    - **Proof kind:** `Text`
    - **File:** [`docs/ru/making-of/vol6-biology/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol6-biology/ch05.md)

1.  **Уравнение совпадения:** предположим, что для некоторого натурального $k \in \mathbb{N}$ ёмкость икосаэдрической оболочки Каспара–Клуга $S_k = 10 k^2 + 2$ равна мощности трёхсферного шара кубооктаэдра $B_3(3) = 147$:
    $$10 k^2 + 2 = 147 \quad \Longleftrightarrow \quad 10 k^2 = 145.$$

2.  **Несовпадение остатков по модулю $10$:**
    
    - левая часть: $10 k^2 \equiv 0 \pmod{10}$ (равносильно $(10 k^2 + 2) \bmod 10 = 2$);
    - правая часть: $145 \equiv 5 \pmod{10}$ (равносильно $147 \bmod 10 = 7$).
        Поскольку $2 \ne 7$ (эквивалентно $0 \ne 5$), равенство невозможно ни при каком $k \in \mathbb{N}$.

3.  **Прямая численная вилка (ближайшие значения):**
    
    - при $k = 3$: $S_3 = 10 \cdot 9 + 2 = 92 < 147$ (недостача $55$);
    - при $k = 4$: $S_4 = 10 \cdot 16 + 2 = 162 > 147$ (избыток $15$).
        Таким образом, плотноупакованный шар $B_3(3) = 147$ строго разделён с семейством полых оболочек $10 k^2 + 2$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
