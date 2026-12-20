# Вывод оценки T_fold(L) <= 3L и параметров alpha-спирали и beta-листа Полинга–Кори

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `biology` · **Sort:** `M->T` · **Status:** `draft` · **Language:** `ru-RU`
    - **Proves:** [Ко-трансляционная укладка белка за линейное время O(L) и геометрия вторичных структур Полинга–Кори](../next-steps/cotranslational-linear-protein-folding-and-pauling-corey.md)
    - **Proof kind:** `Text`
    - **File:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Пептидная плоскость жёстко лежит в гексагональном сечении $O_2(3)$, а у каждого тетраэдрического $\mathrm{C}_\alpha$-узла остаются ровно $3$ дискретных слота $K_4$ ($\alpha$-поворот с водородным мостом $i \to i+4$, плоский $\beta$-зигзаг и $\gamma$-разворот петли). Поскольку оценка локальной голономии на $12$ соседях занимает $O(1)$ операций на остаток, последовательная укладка цепи длины $L$ требует не более $3L$ пробных шагов.
2.  Внутримолекулярный мост $i \to i+4$ замыкает $13$-членный цикл ($N_\varphi(3) = 13$), а отношение суммы $|O_2(3)| + |\square(3)| = 18$ к внешнему рёберному рангу $d_{\mathrm{out}}(E) = 5$ даёт $n_\alpha = 18/5 = 3{,}6$ остатка на виток. Умножение $r_{\mathrm{cov}}(\mathrm{H}) = \kappa a_0$ на $4$, $72/5$, $72$ (пять полных витков $5 \cdot 3{,}6 = 18$ остатков) и $9 + 1/3 = 28/3$ даёт $h_\alpha, P_\alpha, L_{\mathrm{TM}}$ и $h_\beta$ (`Теорема 7.3(1–2)` в `book1-monograph/ch07.md`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
