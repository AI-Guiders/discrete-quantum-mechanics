# Доказательство комплекса де Рама и обращения нильпотентных матриц

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](../claims/26g-de-rham-cohomology-and-nilpotent-inversion.md)
    - **Proof kind:** `Text`
    - **File:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

1.  **Нильпотентность $D_1 D_0 = 0$ (градиент-ротор):** для любого ориентированного плакета (грани) $f$ с циклом вершин $(v_0 \to v_1 \to \dots \to v_{k-1} \to v_0)$ строка матрицы $D_1 D_0$ на паре $(f, v)$ есть сумма коэффициентов рёбер $e = (v_i \to v_{i+1})$, инцидентных $v$:
    
    - каждая вершина $v_i$ цикла входит ровно в **два** ребра границы — один раз как конец (`+1`) и один раз как начало (`-1`);
    - следовательно, $(D_1 D_0)_{f, v} = (+1) + (-1) = 0$ для всех $(f, v)$, т. е. $D_1 D_0 = 0$.

2.  **Нильпотентность $D_2 D_1 = 0$ (ротор-дивергенция):** для любой ориентированной $3$-клетки $c$ каждое внутреннее $2$-ребро $e$ её замкнутой границы разделяет ровно **две** соседние грани $f_1, f_2 \subset \partial c$ с противоположными индуцированными ориентациями. Сумма вкладов по всем граням $\partial c$ даёт $(D_2 D_1)_{c, e} = (+1) + (-1) = 0$, т. е. $D_2 D_1 = 0$.

3.  **Конечный ряд Неймана в $M_n(\mathbb{Z})$ без деления:** пусть $N_{\mathrm{nil}} \in M_n(\mathbb{Z})$ удовлетворяет $N_{\mathrm{nil}}^3 = 0$. Прямое раскрытие скобок даёт:
    $$(I_n + N_{\mathrm{nil}})(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2) = I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2 + N_{\mathrm{nil}} - N_{\mathrm{nil}}^2 + N_{\mathrm{nil}}^3 = I_n + 0 = I_n.$$
    Аналогично проверяется умножение слева: $(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2)(I_n + N_{\mathrm{nil}}) = I_n + N_{\mathrm{nil}}^3 = I_n$. Все коэффициенты лежат в $\mathbb{Z}$, деление не требуется. Машинная проверка: `lean/Constructive/LogicCohomology.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
