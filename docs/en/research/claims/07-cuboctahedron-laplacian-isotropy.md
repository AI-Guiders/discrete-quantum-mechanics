# 07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)
    - **Wikidata / Справочники:** [дискретный оператор Лапласа (`Q451881`)](https://www.wikidata.org/wiki/Q451881)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](06-cuboctahedron-so3-dimension.md)

## Утверждение

Среди всех орбит окрестности Мура $\{-1,0,+1\}^3 \setminus \{\mathbf{0}\}$ ($O_1(3)$ — $6$ соседей окрестности фон Неймана, $O_2(3)$ — $12$ вершин кубооктаэдра, $O_3(3)$ — $8$ угловых соседей) только $O_2(3)$ обладает скалярным изотропным тензором второго момента $\propto I_3$ и ненулевым межосевым сцеплением четвёртого момента, точно воспроизводящим непрерывный оператор Лапласа $\Delta$.

## Доказательство (`MachineProof`): [Машинное доказательство изотропии и единственности O_2(3) в Lean 4](../proofs/07-cuboctahedron-laplacian-isotropy-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

- `cuboctahedron_unique_isotropic_shell_d3` (`lean/MtCarrier/Spec.lean`) — исчерпывающая проверка всех $7$ непустых объединений орбит $(b_1, b_2, b_3)$ окрестности Мура, доказывающая единственность оболочки `O_2(3)` ($z = 12$) при условии изотропии и делимости бюджета фазы.
- `cuboctahedron_second_moment_isotropy_tensor` (`lean/MtCarrier/ContinuumPhysics.lean`) — формальное доказательство скалярной изотропии тензора второго момента на `O_2(d)` по `CatalanLaw`.

## Доказательство (`TextProof`): [Текстовое доказательство изотропии моментов O_2(3)](../proofs/07-cuboctahedron-laplacian-isotropy-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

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

## Следствия (где используется)

- [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md)
- [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](../diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [Оператор Лапласа (Delta_{O_2} / nabla^2)](../operators/laplace-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](06-cuboctahedron-so3-dimension.md) | [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md) →
