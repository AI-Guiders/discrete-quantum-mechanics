# Трёхсферный шар кубооктаэдра B_3(3) = 147 и нуклеосома хроматина

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `91/183` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)

Мощность трёхсферного шара кубооктаэдра $O_2(3)$ равна:


$$
B_3(3) = 1 + S_1(3) + S_2(3) + S_3(3) = 1 + 12 + 42 + 92 = 147 = d\,(|\triangle| - 1)^2,
$$


что совпадает с канонической длиной ДНК в нуклеосоме хроматина ($147$ пар оснований).


## Открытый шаг (причина статуса `draft`)

Тождество $B_3(3) = 1 + 12 + 42 + 92 = 147$ строго доказано на решётке ГЦК, однако совпадение $147$ узлов трёхсферного шара с $147$ парами оснований ДНК на октамере гистонов требует биофизического вывода из электростатического шага нейтрализации фосфатного остова ($1{,}65$ витка B-ДНК вокруг гистонового кора радиуса $\approx 3{,}3\text{ нм}$).

## Доказательство (`Machine`): [Формальная верификация шара B_3 = 147 в Lean 4](../proofs/chromatin-nucleosome-ball-147-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`

## Доказательство (`Text`): [Вывод мощности трёхсферного шара B_3(3) = 147](../proofs/chromatin-nucleosome-ball-147-text.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean)

По формуле ёмкости координационной сферы ГЦК $S_k(3) = 10k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md "")) имеем $S_1 = 12$, $S_2 = 42$, $S_3 = 92$. Суммирование центрального узла и первых трёх сфер даёт $B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2$.

## Следствия

- [Несовпадение нуклеосомного шара 147 с капсидами Каспара–Клуга](caspar-klug-capsid-mismatch.md)
- [Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа](morphogenesis-topologies-and-cortical-column-41.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
