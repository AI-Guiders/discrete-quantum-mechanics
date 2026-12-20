# Доказательство мощности нуклеосомы B_3 = 147 и несовпадения с 10k^2 + 2

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `biology` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [24c. Нуклеосома хроматина B_3 = 147 и несовпадение с капсидами Каспара–Клуга](../claims/24c-chromatin-nucleosome-147-and-capsids.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/course/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/06-stage6-biology.tex)

По решению задачи [числа узлов координационной сферы кубооктаэдра](../problems/cuboctahedron-shell-capacity-10k2-2.md "") ёмкость $k$-й оболочки равна $S_k(3) = 10k^2 + 2$ ($S_1 = 12$, $S_2 = 42$, $S_3 = 92$). Суммирование по центральному узлу и первым трём сферам даёт:


$$
B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2.
$$


Для любого натурального $k \in \mathbb{N}$ последняя десятичная цифра числа $S_k = 10k^2 + 2$ равна $2$, тогда как у $B_3(3) = 147$ она равна $7$:


$$
(10k^2 + 2) \bmod 10 = 2 \ne 7 = 147 \bmod 10.
$$


Следовательно, ни при каком $k \in \mathbb{N}$ оболочка вирусного капсида Каспара–Клуга не совпадает с $147$.
