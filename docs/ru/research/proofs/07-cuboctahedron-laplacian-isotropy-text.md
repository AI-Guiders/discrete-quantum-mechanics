# Вывод изотропии моментов и единственности O_2(3) среди орбит Мура

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

Множество $26$ ненулевых векторов окрестности Мура $\{-1, 0, +1\}^3 \setminus \{\mathbf{0}\}$ распадается на три $O_h$-орбиты: $O_1(3)$ ($6$ осевых векторов, $\|e\|_1 = 1$), $O_2(3)$ ($12$ двухосевых векторов, $\|e\|_1 = 2$) и $O_3(3)$ ($8$ диагональных векторов, $\|e\|_1 = 3$).


В силу нечётности по каждой координате смешанные вторые моменты $\sum e_\alpha e_\beta = 0$ ($\alpha \ne \beta$) обращаются в нуль на всех трёх орбитах, а диагональные суммы равны $\sum_{O_1} e_\alpha^2 = 2$, $\sum_{O_2} e_\alpha^2 = 8$, $\sum_{O_3} e_\alpha^2 = 8$, поэтому второй момент каждой орбиты пропорционален $I_3$. В четвёртом моменте для $\alpha \ne \beta$:


$$
\sum_{\mathbf{e} \in O_1(3)} e_\alpha^2 e_\beta^2 = 0, \qquad
\sum_{\mathbf{e} \in O_2(3)} e_\alpha^2 e_\beta^2 = 4, \qquad
\sum_{\mathbf{e} \in O_3(3)} e_\alpha^2 e_\beta^2 = 8.
$$


На $O_1(3)$ межосевое сцепление отсутствует (кубическая анизотропия), а поворот на $90^\circ$ невозможен за один шаг без внешней памяти ([05](../claims/05-nearest-edge-step.md "")).


Отбор допустимых непустых объединений орбит $(b_1, b_2, b_3)$ с $z = 6b_1 + 12b_2 + 8b_3$ по условию равномерного распределения фазового бюджета $\bigl(512 + (1 + z) + 8\bigr) \equiv 0 \pmod{1 + z}$ выполнен в задаче [отбора орбит Мура по делимости](../problems/moore-orbits-isotropy-divisibility.md ""): среди всех $7$ комбинаций делимость $(1 + z) \mid 520$ выполняется единственным образом при $1 + z = 13$, то есть для чистой орбиты кубооктаэдра $O_2(3)$ ($z = 12$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
