# Вывод ёмкостей подоболочек и атомных номеров благородных газов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [22a. Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)](../claims/22a-periodic-shells-and-noble-gases.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

В кубооктаэдре $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) число вершин равно $|O_2(3)| = 12$, число квадратных граней $|\square| = 6$, число треугольных граней $|\triangle| = 8$, мощность одетого ядра $N_\varphi = 13$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")), а разрядность регистра $m = 9$ ([04d](../claims/04d-cell-register-bitwidth.md "")).


Прямая подстановка даёт ёмкости подоболочек $2(2\ell + 1)$ ($\ell = 0, 1, 2, 3$):


$$
s = 2, \qquad p = |\square| = 6, \qquad d = 12 - 2 = 10, \qquad f = 2(8 - 1) = 14.
$$


Последовательное замыкание периодов $(2, 8, 8, 18, 18, 32, 32)$ даёт атомные номера благородных газов, выражающиеся через те же инварианты:


$$
\mathrm{He} = 2, \quad
\mathrm{Ne} = 2 + 8 = 10, \quad
\mathrm{Ar} = 12 + 6 = 18, \quad
\mathrm{Kr} = 6^2 = 36, \quad
\mathrm{Xe} = 6 \cdot 9 = 54, \quad
\mathrm{Rn} = 6 \cdot 13 + 8 = 86, \quad
\mathrm{Og} = 86 + 32 = 118.
$$
