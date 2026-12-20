# 06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [кубооктаэдр (`Q847941`)](https://www.wikidata.org/wiki/Q847941) · [MathWorld](https://mathworld.wolfram.com/Cuboctahedron.html)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

Только в размерности $d = 3$ число независимых двухосевых плоскостей кубооктаэдра $O_2(3)$ совпадает с самой размерностью пространства: $\dim\mathrm{SO}(3) = 3$.

## Доказательство (`Text`): [Единственность совпадения числа плоскостей вращения O_2(d) с d = 3](../proofs/06-cuboctahedron-so3-dimension-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. В $d$-мерном пространстве ([определение кубооктаэдра](../definitions/cuboctahedron-o2-3.md)) двухосевые вершины $\pm\mathbf{e}_i \pm \mathbf{e}_j$ ($1 \le i < j \le d$) лежат по четвёркам в координатных плоскостях $(e_i, e_j)$. Число таких независимых плоскостей вращения совпадает с размерностью алгебры Ли $\mathfrak{so}(d)$ и равно биномиальному коэффициенту $\binom{d}{2} = \frac{d(d - 1)}{2}$.
2. Условие представимости бивектора вращения (ротора) обычным вектором того же $d$-мерного пространства требует равенства числа плоскостей числу осей:

    $$
    \frac{d(d - 1)}{2} = d \quad\Longleftrightarrow\quad d(d - 3) = 0.
    $$

3. При $d \ge 2$ это уравнение имеет единственное решение $d = 3$, где $\dim\mathrm{SO}(3) = \binom{3}{2} = 3$.

## Следствия (где используется)

- [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [05. Шаг эволюции строго по ближайшему двухосевому ребру](05-nearest-edge-step.md) | [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md) →
