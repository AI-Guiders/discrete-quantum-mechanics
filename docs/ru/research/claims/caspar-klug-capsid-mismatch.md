# Несовпадение нуклеосомного шара 147 с капсидами Каспара–Клуга

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `biology` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `91/136` · **Язык:** `ru-RU`

## Предпосылки

- [Трёхсферный шар кубооктаэдра B_3(3) = 147 и нуклеосома хроматина](chromatin-nucleosome-ball-147.md)

Ёмкости икосаэдрических вирусных капсидов Каспара–Клуга $S_k = 10k^2 + 2$ ($k \in \mathbb{N}$) никогда не совпадают с мощностью трёхсферного шара $B_3(3) = 147$:


$$
10k^2 + 2 \ne 147 \qquad \forall\,k \in \mathbb{N}.
$$

## Доказательство (`Text`): [Вывод несовпадения B_3(3) = 147 с капсидами Каспара–Клуга](../proofs/caspar-klug-capsid-mismatch-text.md)

*Источник:* [`docs/ru/making-of/vol6-biology/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol6-biology/ch05.md)

Для любого $k \in \mathbb{N}$ последняя десятичная цифра числа $S_k = 10k^2 + 2$ равна $2$, тогда как у $B_3(3) = 147$ она равна $7$, поэтому $(10k^2 + 2) \bmod 10 = 2 \ne 7 = 147 \bmod 10$ и равенство $10k^2 + 2 = 147$ невозможно.

## Следствия

- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
