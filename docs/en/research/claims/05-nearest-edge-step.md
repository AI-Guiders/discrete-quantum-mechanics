# 05. Шаг эволюции строго по ближайшему двухосевому ребру

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)

## Утверждение

За один элементарный такт $\tau$ возбуждение переходит только к непосредственному соседу вдоль ребра $\mathbf{e} = \pm\mathbf{e}_i \pm \mathbf{e}_j$ ($i < j$).

## Доказательство (`TextProof`): [Текстовое доказательство шага по ближайшему двухосевому ребру](../proofs/05-nearest-edge-step-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. В силу неделимости элементарного объёма ([02b](../claims/02b-finite-cell-register.md)) промежуточных дробных положений между ячейками не существует.
2. В силу локальности причинного взаимодействия за $1$ такт состояние передаётся только непосредственному соседу без перескока через узел.
3. На чисто осевой кубической сетке ($\pm\mathbf{e}_i$) поворот на ортогональную ось требует $2$ тактов, и промежуточный узел был бы вынужден помнить ось прихода во внешней памяти, что запрещено утверждением [02b](../claims/02b-finite-cell-register.md). Следовательно, каждый элементарный переход обязан иметь ненулевые проекции на две ортогональные оси сразу.

## Следствия (где используется)

- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md) | [06. Совпадение числа плоскостей вращения O_2(3) с размерностью d = 3](06-cuboctahedron-so3-dimension.md) →
