# Текстовое доказательство разрядности Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [04a. Девятибитный регистр Z_512](../claims/04a-z512-phase-ring.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

По [02b](../claims/02b-finite-cell-register.md) локальный регистр ячейки имеет конечную разрядность $m$ ($2^m$ состояний) без внешней памяти.

По [03](../claims/03-catalan-equation.md) единственное решение уравнения Каталана $1 + 2^d = d^2$ даёт размерность $d = 3$ и число бит $m = d^2 = 1 + 2^3 = 9$, откуда мощность кольца вычетов равна:

$$
N_{\mathrm{ring}} = 2^{d^2} = 2^9 = 512.
$$
