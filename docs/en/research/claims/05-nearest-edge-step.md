# 05. Шаг эволюции строго по ближайшему двухосевому ребру

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `lattice-geometry` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02. Отсутствие внешней памяти у природы и конечность регистра ячейки](../claims/02-no-external-memory-and-finite-register.md)

## Утверждение

За один элементарный такт $\tau$ возбуждение переходит только к непосредственному соседу вдоль ребра $\mathbf{e} = \pm\mathbf{e}_i \pm \mathbf{e}_j$ ($i < j$).

## Доказательство (`TextProof`)

1. В силу неделимости элементарного объёма (`02`) промежуточных дробных положений между ячейками не существует.
2. В силу локальности причинного взаимодействия за 1 такт состояние передаётся только непосредственному соседу без перескока через узел.
3. На чисто осевой кубической сетке ($\pm\mathbf{e}_i$) поворот на ортогональную ось требует 2 тактов, и промежуточный узел был бы вынужден помнить ось прихода во внешней памяти, что запрещено утверждением [02](02-no-external-memory-and-finite-register.md). Следовательно, каждый элементарный переход обязан иметь ненулевые проекции на две ортогональные оси сразу.

## Следствия (где используется)

- [06. Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../claims/06-cuboctahedron-o2-3.md)
- [08. Теоремы A1, A2, A15: каузальность, локальность и начальный вектор IV(3) = 263](../claims/08-causal-lattice-a1-a2-a15.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](../claims/04-z512-phase-ring.md) | [06. Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../claims/06-cuboctahedron-o2-3.md) →
