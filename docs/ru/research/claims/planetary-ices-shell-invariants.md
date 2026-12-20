# Зарядовые инварианты планетарных льдов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `draft` · **Порядок в DAG:** `120/136` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

Суммарные атомные заряды основных планетарных льдов совпадают с зарядами замкнутых оболочек неона и кремния:


$$
Z(\mathrm{CH}_4) = Z(\mathrm{NH}_3) = Z(\mathrm{H}_2\mathrm{O}) = Z(\mathrm{Ne}) = 10, \qquad
Z(\mathrm{N}_2) = Z(\mathrm{CO}) = Z(\mathrm{Si}) = 14.
$$


*Открытый шаг:* проверена только зарядовая арифметика `clusterChargeSumOp`; динамический вывод устойчивости этих фаз из $g$ и $D(x)$ отсутствует.

## Доказательство (`Machine`): [Формальная верификация зарядовых инвариантов планетарных льдов в Lean 4](../proofs/planetary-ices-shell-invariants-lean4.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean) · `planetogenesis_all_planetary_cores_and_mantle_invariants_operator`

## Доказательство (`Text`): [Вывод зарядовых инвариантов планетарных льдов](../proofs/planetary-ices-shell-invariants-text.md)

*Lean 4:* [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

Прямое суммирование атомных номеров даёт $Z(\mathrm{CH}_4) = 6 + 4 = 10$, $Z(\mathrm{NH}_3) = 7 + 3 = 10$, $Z(\mathrm{H}_2\mathrm{O}) = 2 + 8 = 10 = Z(\mathrm{Ne})$ и $Z(\mathrm{N}_2) = 14$, $Z(\mathrm{CO}) = 6 + 8 = 14 = Z(\mathrm{Si})$.

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
