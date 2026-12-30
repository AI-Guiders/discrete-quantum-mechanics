# Текстовое доказательство разрядности регистра m = 9

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Следствие: разрядность локального регистра ячейки m = 9 бит](../claims/04d-cell-register-bitwidth.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1.  По утверждению [02b](../claims/02b-finite-cell-register.md) состояние каждой элементарной ячейки носителя $\mathcal{M}$ хранится в конечном двоичном регистре ширины $m \in \mathbb{N}_+$ бит, что задаёт фазовое кольцо размера $N_{\mathrm{ring}} = 2^m$.

2.  По теореме [03](../claims/03-catalan-equation.md) диофантово условие замыкания $1 + 2^d = d^2$ (частный случай уравнения Каталана–Михайлеску) имеет единственное решение в натуральных числах:
    
    - при $d = 1$: $1 + 2 = 3 \ne 1$;
    - при $d = 2$: $1 + 4 = 5 \ne 4$;
    - при $d = 3$: $1 + 8 = 9 = 3^2$;
    - при $d \ge 4$: показательная функция $2^d$ строго обгоняет $d^2 - 1$ (индукция: при $d = 4$ имеем $17 > 16$, и шаг $2^{d+1} = 2 \cdot 2^d \ge 2 d^2 > (d+1)^2 - 1$ при $d \ge 3$).

3.  Связь разрядности с размерностью пространства $m = d^2$ и числом граней кубооктаэдра $1 + |\triangle(d)| = 1 + 2^d$ при $d = 3$ однозначно фиксирует:
    $$m = d^2 = 1 + 2^d = 3^2 = 9, \qquad N_{\mathrm{ring}} = 2^9 = 512.$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
