# Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `102/201` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)

1.  На решётке кубооктаэдра $O_2(3)$ со сферами $S_k(3) = 10k^2 + 2$ ([07b](07b-cuboctahedron-spheres-and-surface.md)) кумулятивная мощность трёхсферного шара с центральным узлом при замке Каталана $d = 3$ ([03](03-catalan-equation.md)) равна:
    
    $$
    B_3(3) = \mu_{\mathrm{vac}}(3) + S_1(3) + S_2(3) + S_3(3) = 1 + 12 + 42 + 92 = 147 = d\bigl(|\triangle(d)| - 1\bigr)^2\big|_{d=3} = 3 \cdot 7^2.
    $$

2.  Для любого $k \in \mathbb{N}$ мощность оболочки $S_k(3) = 10k^2 + 2$ сравнима с $2$ по модулю $10$, тогда как $B_3(3) = 147 \equiv 7 \pmod{10}$, откуда следует строгое диофантово несовпадение:
    
    $$
    10k^2 + 2 \ne 147 \qquad \forall\,k \in \mathbb{N}.
    $$

## Доказательство (`Text`): [Вывод диофантова несовпадения B_3(3) = 147 с оболочками 10k^2 + 2](../proofs/caspar-klug-capsid-mismatch-text.md)

*Источник:* [`docs/ru/making-of/vol6-biology/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol6-biology/ch05.md)

1.  **Уравнение совпадения:** предположим, что для некоторого натурального $k \in \mathbb{N}$ ёмкость икосаэдрической оболочки Каспара–Клуга $S_k = 10 k^2 + 2$ равна мощности трёхсферного шара кубооктаэдра $B_3(3) = 147$:
    $$10 k^2 + 2 = 147 \quad \Longleftrightarrow \quad 10 k^2 = 145.$$

2.  **Несовпадение остатков по модулю $10$:**
    
    - левая часть: $10 k^2 \equiv 0 \pmod{10}$ (равносильно $(10 k^2 + 2) \bmod 10 = 2$);
    - правая часть: $145 \equiv 5 \pmod{10}$ (равносильно $147 \bmod 10 = 7$).
        Поскольку $2 \ne 7$ (эквивалентно $0 \ne 5$), равенство невозможно ни при каком $k \in \mathbb{N}$.

3.  **Прямая численная вилка (ближайшие значения):**
    
    - при $k = 3$: $S_3 = 10 \cdot 9 + 2 = 92 < 147$ (недостача $55$);
    - при $k = 4$: $S_4 = 10 \cdot 16 + 2 = 162 > 147$ (избыток $15$).
        Таким образом, плотноупакованный шар $B_3(3) = 147$ строго разделён с семейством полых оболочек $10 k^2 + 2$.

## Доказательство (`Machine`): [Формальная верификация шара B_3 = 147 в Lean 4](../proofs/chromatin-nucleosome-ball-147-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`

## Доказательство (`Text`): [Вывод мощности трёхсферного шара B_3(3) = 147](../proofs/chromatin-nucleosome-ball-147-text.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean)

1.  **Мощность координационных сфер ГЦК:** для $k \ge 1$ число узлов на $k$-й оболочке кубооктаэдра задаётся формулой $S_k(3) = 10 k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)), а центральный узел ($k = 0$) даёт $S_0(3) = 1$.

2.  **Подстановка для $k = 0, 1, 2, 3$:**
    
    - $S_0(3) = 1$ (центр);
    - $S_1(3) = 10 \cdot 1^2 + 2 = 12$ (первая координационная сфера $O_2(3)$);
    - $S_2(3) = 10 \cdot 2^2 + 2 = 42$ (вторая сфера);
    - $S_3(3) = 10 \cdot 3^2 + 2 = 92$ (третья сфера).

3.  **Пошаговое суммирование объёма шара $B_3(3)$:**
    $$B_1(3) = 1 + 12 = 13 = N_\phi, \qquad B_2(3) = 13 + 42 = 55, \qquad B_3(3) = 55 + 92 = 147.$$

4.  **Факторизация:** $147 = 3 \cdot 49 = 3 \cdot 7^2$, причём остаток $147 \bmod 10 = 7$ отличает его от любой одиночной оболочки $10 k^2 + 2$ (см. `caspar-klug-capsid-mismatch-text.md`). Машинная проверка: `lean/MtCarrier/OntogenyMutagenesis.lean`.

## Следствия

- [Эйлеровы инварианты трёх клеточных комплексов {2, 0, 41} и аналитический правый обратный компилятор](cellular-complex-euler-invariants-and-inverse-compiler.md)
- [Несовпадение нуклеосомного шара 147 с капсидами Каспара–Клуга](../next-steps/caspar-klug-capsid-mismatch.md)
- [Трёхсферный шар кубооктаэдра B_3(3) = 147 и нуклеосома хроматина](../next-steps/chromatin-nucleosome-ball-147.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
