# 06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)
    - **Wikidata / Справочники:** [кубооктаэдр (`Q847941`)](https://www.wikidata.org/wiki/Q847941) · [MathWorld](https://mathworld.wolfram.com/Cuboctahedron.html)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

Только в размерности $d = 3$ число независимых двухосевых плоскостей кубооктаэдра $O_2(3)$ совпадает с самой размерностью пространства: $\dim\mathrm{SO}(3) = 3$.

## Доказательство (`TextProof`): [Текстовое доказательство совпадения числа плоскостей O_2(3) с d = 3](../proofs/06-cuboctahedron-so3-dimension-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. В [определении кубооктаэдра](../definitions/cuboctahedron-o2-3.md) каждая четвёрка вершин $\pm\mathbf{e}_i \pm \mathbf{e}_j$ лежит в одной из $\binom{d}{2}$ координатных плоскостей вращения.
2. Уравнение $\binom{d}{2} = d$ на $\mathbb{N}_{\ge 2}$ имеет единственное решение $d = 3$:

    $$
    \dim\mathrm{SO}(3) = \binom{3}{2} = 3,
    $$

    что позволяет представлять бивектор вращения (ротор) обычным вектором вдоль ортогональной оси без внешней памяти.

## Следствия (где используется)

- [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [05. Шаг эволюции строго по ближайшему двухосевому ребру](05-nearest-edge-step.md) | [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md) →
