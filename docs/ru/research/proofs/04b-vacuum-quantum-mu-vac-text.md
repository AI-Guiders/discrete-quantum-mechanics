# Текстовое доказательство вакуумного кванта mu_vac = 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Вакуумный квант сдвига mu_vac = 1](../claims/04b-vacuum-quantum-mu-vac.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1.  **Единственность $d = 3$:** по утверждению [03](../claims/03-catalan-equation.md) диофантово уравнение Каталана $1 + 2^d = d^2$ имеет единственное натуральное решение $d = 3$ ($1 + 8 = 9$).

2.  **Сравнение полного регистра и октантного блока:** при $d = 3$ полное слово ячейки содержит $m = d^2 = 9$ бит ([04a](../claims/04a-z512-phase-ring.md), [04d](../claims/04d-cell-register-bitwidth.md)), тогда как октантное подмножество знаковых направлений в $\mathbb{R}^3$ имеет мощность $2^d = 2^3 = 8$.

3.  **Вакуумный квант:** переписывая уравнение $1 + 2^d = d^2$ как разность, получаем минимальный неделимый целочисленный квант вакуума (пол $A_5$):
    $$\mu_{\mathrm{vac}} = d^2 - 2^d = 9 - 8 = 1.$$
    Поскольку при любом $d \ne 3$ разность $d^2 - 2^d$ либо отрицательна ($d = 1$: $-1$; $d \ge 4$: $2^d > d^2$), либо равна нулю ($d = 2$: $4 - 4 = 0$), единичный положительный пол $\mu_{\mathrm{vac}} = 1$ выделяется однозначно.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
