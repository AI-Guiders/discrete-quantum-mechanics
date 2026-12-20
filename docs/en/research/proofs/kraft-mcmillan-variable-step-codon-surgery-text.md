# Вывод сохранения четверичной меры Крафта K_1024 = 1024, биекции на окнах Z_4^5 и критерия Октета I Румера

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `genetics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Префиксные перестройки Крафта–Макмиллана для переменного шага чтения кодона (2, 3, 4, 5) на Z_4^* и критерий Октета I Румера](../claims/kraft-mcmillan-variable-step-codon-surgery.md)
    - **Proof kind:** `Text`
    - **File:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Раскрытие линейной комбинации даёт $1024 - 64 m_2 - 16 k_4 - 16 k_5 + 64 m_2 + 16 k_4 - 4 q_5 + 16 k_5 + 4 q_5 \equiv 1024$. Каждому кодовому слову $c \in \mathbb{Z}_4^{\Delta L}$ сопоставляется подмножество его продолжений $S(c) = c \cdot \mathbb{Z}_4^{5 - \Delta L} \subset \mathbb{Z}_4^5$ мощности $|S(c)| = 4^{5 - \Delta L}$.
2.  Беспрефиксность словаря $\mathcal{C}$ эквивалентна попарной непересекаемости множеств $\{S(c)\}_{c \in \mathcal{C}}$. Поскольку сумма их мощностей равна $\sum_{c \in \mathcal{C}} |S(c)| = \mathcal{K}_{1024}(\mathcal{C}) = 1024 = |\mathbb{Z}_4^5|$, семейство $\{S(c)\}_{c \in \mathcal{C}}$ образует точное разбиение $\mathbb{Z}_4^5$: каждое $5$-буквенное окно попадает ровно в одно $S(c)$, однозначно задавая длину шага $\Delta L(c) \in \{2, 3, 4, 5\}$ и сохраняя обратимость разбора потока.
3.  Факторизация отображения $\Phi: \mathbb{Z}_4^3 \to \mathcal{A}$ через проекцию $(b_1, b_2, b_3) \mapsto (b_1, b_2)$ существует для стебля $s = (b_1, b_2)$ тогда и только тогда, когда $|\{\Phi(s, b_3) : b_3 \in \mathbb{Z}_4\}| = 1$, что по определению выделяет в точности $8$ четырёхкратно вырожденных стеблей Октета I Румера (`UC, CU, CC, CG, AC, GU, GC, GG`), тогда как на всех $8$ стеблях Октета II $|\{\Phi(s, b_3)\}| \ge 2$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
