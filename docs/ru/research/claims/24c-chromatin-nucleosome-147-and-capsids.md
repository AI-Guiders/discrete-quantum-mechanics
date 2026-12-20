# 24c. Нуклеосома хроматина B_3 = 147 и несовпадение с капсидами Каспара–Клуга

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `biology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

## Утверждение

1. Мощность трёхсферного шара кубооктаэдра равна:

    $$
    B_3(3) = 1 + S_1(3) + S_2(3) + S_3(3) = 1 + 12 + 42 + 92 = 147 = d\,(|\triangle| - 1)^2,
    $$

    что совпадает с канонической длиной ДНК в нуклеосоме хроматина ($147$ пар оснований).
2. Ёмкости икосаэдрических вирусных капсидов Каспара–Клуга $S_k = 10k^2 + 2$ ($k \in \mathbb{N}$) никогда не совпадают с $B_3(3) = 147$:

    $$
    10k^2 + 2 \ne 147 \qquad \forall\,k \in \mathbb{N}.
    $$

## Доказательство (`Machine`): [Формальная верификация шара B_3 = 147 и морфогенеза в Lean 4](../proofs/24c-chromatin-nucleosome-147-and-capsids-lean4.md)

*Lean 4:* [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · `closed_form_organism_genesis_in_environment_operator`



## Доказательство (`Text`): [Доказательство мощности нуклеосомы B_3 = 147 и несовпадения с 10k^2 + 2](../proofs/24c-chromatin-nucleosome-147-and-capsids-text.md)

*Источник:* [`book/sources/chapters/course/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/06-stage6-biology.tex)

По решению задачи [числа узлов координационной сферы кубооктаэдра](../problems/cuboctahedron-shell-capacity-10k2-2.md) ёмкость $k$-й оболочки равна $S_k(3) = 10k^2 + 2$ ($S_1 = 12$, $S_2 = 42$, $S_3 = 92$). Суммирование по центральному узлу и первым трём сферам даёт:

$$
B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2.
$$

Для любого натурального $k \in \mathbb{N}$ последняя десятичная цифра числа $S_k = 10k^2 + 2$ равна $2$, тогда как у $B_3(3) = 147$ она равна $7$:

$$
(10k^2 + 2) \bmod 10 = 2 \ne 7 = 147 \bmod 10.
$$

Следовательно, ни при каком $k \in \mathbb{N}$ оболочка вирусного капсида Каспара–Клуга не совпадает с $147$.

## Следствия (где используется)

- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [24b. Автономный отбор шести биометаллов в тетрапиррольной клетке N_4](24b-tetrapyrrole-biometal-selection.md) | [24d. Аллометрическая лестница (k - 1)/k для режимов метаболизма](24d-allometry-scaling-ladder.md) →
