# Изотропия второго момента и сцепление четвёртого момента на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `12/187` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [`Q451881`](https://www.wikidata.org/wiki/Q451881)

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](06-cuboctahedron-so3-dimension.md)

## Утверждение

Среди всех орбит окрестности Мура $\{-1,0,+1\}^3 \setminus \{\mathbf{0}\}$ ($O_1(3)$ — $6$ соседей окрестности фон Неймана, $O_2(3)$ — $12$ вершин кубооктаэдра, $O_3(3)$ — $8$ угловых соседей) только $O_2(3)$ обладает скалярным изотропным тензором второго момента $\propto I_3$ и ненулевым межосевым сцеплением четвёртого момента, точно воспроизводящим непрерывный оператор Лапласа $\Delta$.

## Доказательство (`Machine`): [Машинное доказательство изотропии и единственности O_2(3) в Lean 4](../proofs/07-cuboctahedron-laplacian-isotropy-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `cuboctahedron_unique_isotropic_shell_d3`

## Доказательство (`Text`): [Вывод изотропии моментов и единственности O_2(3) среди орбит Мура](../proofs/07-cuboctahedron-laplacian-isotropy-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

Множество $26$ ненулевых векторов окрестности Мура $\{-1, 0, +1\}^3 \setminus \{\mathbf{0}\}$ распадается на три $O_h$-орбиты: $O_1(3)$ ($6$ осевых векторов, $\|e\|_1 = 1$), $O_2(3)$ ($12$ двухосевых векторов, $\|e\|_1 = 2$) и $O_3(3)$ ($8$ диагональных векторов, $\|e\|_1 = 3$).

В силу нечётности по каждой координате смешанные вторые моменты $\sum e_\alpha e_\beta = 0$ ($\alpha \ne \beta$) обращаются в нуль на всех трёх орбитах, а диагональные суммы равны $\sum_{O_1} e_\alpha^2 = 2$, $\sum_{O_2} e_\alpha^2 = 8$, $\sum_{O_3} e_\alpha^2 = 8$, поэтому второй момент каждой орбиты пропорционален $I_3$. В четвёртом моменте для $\alpha \ne \beta$:

$$
\sum_{\mathbf{e} \in O_1(3)} e_\alpha^2 e_\beta^2 = 0, \qquad
\sum_{\mathbf{e} \in O_2(3)} e_\alpha^2 e_\beta^2 = 4, \qquad
\sum_{\mathbf{e} \in O_3(3)} e_\alpha^2 e_\beta^2 = 8.
$$

На $O_1(3)$ межосевое сцепление отсутствует (кубическая анизотропия), а поворот на $90^\circ$ невозможен за один шаг без внешней памяти ([05](../claims/05-nearest-edge-step.md)).

Отбор допустимых непустых объединений орбит $(b_1, b_2, b_3)$ с $z = 6b_1 + 12b_2 + 8b_3$ по условию равномерного распределения фазового бюджета $\bigl(512 + (1 + z) + 8\bigr) \equiv 0 \pmod{1 + z}$ выполнен в задаче [отбора орбит Мура по делимости](../problems/moore-orbits-isotropy-divisibility.md): среди всех $7$ комбинаций делимость $(1 + z) \mid 520$ выполняется единственным образом при $1 + z = 13$, то есть для чистой орбиты кубооктаэдра $O_2(3)$ ($z = 12$).

## Следствия

- [Теорема A12: макроизотропия дискретного лапласиана](12d-a12-macro-isotropy.md)
- [Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md)
- [Закон сохранения момента импульса](21c-conservation-of-angular-momentum.md)
- [Равномерное деление переноса по звезде: доля 1/12 на ребро](causal-star-link-share-1-12.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](../diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Оператор Лапласа (Delta_{O_2} / nabla^2)](../operators/laplace-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
