# Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `102/199` · **Язык:** `ru-RU`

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

Для любого $k \in \mathbb{N}$ последняя десятичная цифра числа $S_k = 10k^2 + 2$ равна $2$, тогда как у $B_3(3) = 147$ она равна $7$, поэтому $(10k^2 + 2) \bmod 10 = 2 \ne 7 = 147 \bmod 10$ и равенство $10k^2 + 2 = 147$ невозможно.

## Доказательство (`Machine`): [Формальная верификация шара B_3 = 147 в Lean 4](../proofs/chromatin-nucleosome-ball-147-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`

## Доказательство (`Text`): [Вывод мощности трёхсферного шара B_3(3) = 147](../proofs/chromatin-nucleosome-ball-147-text.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean)

По формуле ёмкости координационной сферы ГЦК $S_k(3) = 10k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)) имеем $S_1 = 12$, $S_2 = 42$, $S_3 = 92$. Суммирование центрального узла и первых трёх сфер даёт $B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2$.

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
