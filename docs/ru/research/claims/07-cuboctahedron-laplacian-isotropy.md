# 07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [дискретный оператор Лапласа (`Q451881`)](https://www.wikidata.org/wiki/Q451881)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](06-cuboctahedron-so3-dimension.md)

## Утверждение

Среди всех орбит окрестности Мура $\{-1,0,+1\}^3 \setminus \{\mathbf{0}\}$ ($O_1(3)$ — $6$ соседей окрестности фон Неймана, $O_2(3)$ — $12$ вершин кубооктаэдра, $O_3(3)$ — $8$ угловых соседей) только $O_2(3)$ обладает скалярным изотропным тензором второго момента $\propto I_3$ и ненулевым межосевым сцеплением четвёртого момента, точно воспроизводящим непрерывный оператор Лапласа $\Delta$.

## Доказательство (`Machine`): [Машинное доказательство изотропии и единственности O_2(3) в Lean 4](../proofs/07-cuboctahedron-laplacian-isotropy-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `cuboctahedron_unique_isotropic_shell_d3`

- `cuboctahedron_unique_isotropic_shell_d3` (`lean/MtCarrier/Spec.lean`) — исчерпывающая проверка всех $7$ непустых объединений орбит $(b_1, b_2, b_3)$ окрестности Мура, доказывающая единственность оболочки `O_2(3)` ($z = 12$) при условии изотропии и делимости бюджета фазы.
- `cuboctahedron_second_moment_isotropy_tensor` (`lean/MtCarrier/ContinuumPhysics.lean`) — формальное доказательство скалярной изотропии тензора второго момента на `O_2(d)` по `CatalanLaw`.

## Доказательство (`Text`): [Вывод изотропии моментов и единственности O_2(3) среди орбит Мура](../proofs/07-cuboctahedron-laplacian-isotropy-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. **Моменты орбит окрестности Мура:** $26$ ненулевых векторов $\{-1, 0, +1\}^3 \setminus \{\mathbf{0}\}$ распадаются на три $O_h$-орбиты: $O_1(3)$ ($6$ осевых векторов, $\|e\|_1 = 1$), $O_2(3)$ ($12$ двухосевых векторов, $\|e\|_1 = 2$) и $O_3(3)$ ($8$ диагональных векторов, $\|e\|_1 = 3$).
    - В силу нечётности по каждой координате $\sum e_\alpha e_\beta = 0$ при $\alpha \ne \beta$ для всех трёх орбит, а диагональные суммы равны $\sum_{O_1} e_\alpha^2 = 2$, $\sum_{O_2} e_\alpha^2 = 8$, $\sum_{O_3} e_\alpha^2 = 8$, то есть второй момент $\propto I_3$.
    - В четвёртом моменте для $\alpha \ne \beta$:

        $$
        \sum_{\mathbf{e} \in O_1(3)} e_\alpha^2 e_\beta^2 = 0, \qquad
        \sum_{\mathbf{e} \in O_2(3)} e_\alpha^2 e_\beta^2 = 4, \qquad
        \sum_{\mathbf{e} \in O_3(3)} e_\alpha^2 e_\beta^2 = 8.
        $$

        На $O_1(3)$ межосевое сцепление равно нулю (кубическая анизотропия) и поворот на $90^\circ$ невозможен за $1$ такт без внешней памяти ([05](../claims/05-nearest-edge-step.md)).

2. **Исчерпывающий отбор по делимости фазового бюджета:** для $7$ непустых объединений орбит $(b_1, b_2, b_3) \in \{0, 1\}^3 \setminus \{(0,0,0)\}$ с числом соседей $z = 6b_1 + 12b_2 + 8b_3$ условие равномерного распределения $(512 + (1 + z) + 8) \equiv 0 \pmod{1 + z}$ сводится к $(1 + z) \mid 520$:
    - $520 = 2^3 \cdot 5 \cdot 13$;
    - возможные значения $(1 + z)$ для $7$ объединений: $7$ ($O_1$), $9$ ($O_3$), $13$ ($O_2$), $15$ ($O_1 \cup O_3$), $19$ ($O_1 \cup O_2$), $21$ ($O_2 \cup O_3$), $27$ ($O_1 \cup O_2 \cup O_3$);
    - из этого списка ровно одно число делит $520$: $1 + z = 13 \iff z = 12$, что однозначно выбирает $O_2(3)$.

## Следствия (где используется)

- [12d. Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md)
- [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md)
- [21c. Закон сохранения момента импульса](21c-conservation-of-angular-momentum.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](../diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [Оператор Лапласа (Delta_{O_2} / nabla^2)](../operators/laplace-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](06-cuboctahedron-so3-dimension.md) | [07b. Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md) →
