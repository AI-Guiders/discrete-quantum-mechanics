# Вывод ядерных магических чисел и острова стабильности N = 184

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `chemistry` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [22b. Ядерные магические оболочки и остров стабильности N = 184](../claims/22b-nuclear-magic-shells-and-island-184.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

Вычисление полиномиальных ветвей в $d = 3$ даёт стандартный ряд ядерных магических чисел:


$$
\frac{m(m + 1)(m + 2)}{3}\Big|_{m = 1, 2, 3} = \{2, 8, 20\}, \qquad
\frac{k(k^2 + 5)}{3}\Big|_{k = 4, 5, 6, 7} = \{28, 50, 82, 126\}.
$$


По решению задачи [числа узлов координационной сферы кубооктаэдра](../problems/cuboctahedron-shell-capacity-10k2-2.md "") первые три сферы имеют ёмкости $S_1 = 12$, $S_2 = 42$, $S_3 = 92$. В ядре $^{238}_{92}\mathrm{U}_{146}$ число протонов равно $S_3 = 92$, а число нейтронов равно сумме первых трёх сфер $N(^{238}\mathrm{U}) = 12 + 42 + 92 = 146$.


При двухсферном слиянии двух ядер $^{238}_{92}\mathrm{U}_{146}$ сброс двух внутренних нейтронных сфер $2(S_1 + S_2) = 2(12 + 42) = 108$ оставляет:


$$
N_{\mathrm{island}} = 2 \cdot 146 - 108 = 292 - 108 = 184 = 2\,S_3(3).
$$
