# Текстовое доказательство изотропии моментов O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
    - **Вид доказательства:** `TextProof`
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. Орбита $O_1(3)$ (окрестность фон Неймана, $6$ осевых соседей $(\pm 1,0,0)$) даёт нулевое межосевое сцепление в $4$-м моменте (кубическая анизотропия) и не позволяет поворачивать за $1$ такт без внешней памяти.
2. Орбита $O_2(3)$ ($12$ вершин $\pm\mathbf{e}_i \pm \mathbf{e}_j$, $\|e\|_1 = 2$) даёт скалярный $2$-й момент и ненулевые смешанные $4$-е моменты ($\alpha \ne \beta$):

    $$
    \sum_{\mathbf{e} \in O_2(3)} e_\alpha e_\beta = 8\,\delta_{\alpha\beta} \propto I_3, \qquad \sum_{\mathbf{e} \in O_2(3)} e_\alpha^2 e_\beta^2 = 4 \quad (\alpha \ne \beta),
    $$

    обеспечивая изотропный дискретный лапласиан без выделенных направлений.
3. Среди всех $7$ непустых $O_h$-инвариантных объединений орбит $O_1, O_2, O_3$ в окрестности Мура только $(0,1,0) \mapsto O_2(3)$ ($z = 12$) удовлетворяет условию делимости фазового бюджета и изотропии:

    $$
    (1 + z) \mid \bigl(512 + (1 + z) + 8\bigr).
    $$
