# Зарядовые инварианты планетарных льдов

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `cosmology` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`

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

1.  **Изоэлектронная десятка ($Z = 10 = Z(\mathrm{Ne})$ — завершённый второй период):**
    
    - метан $\mathrm{CH}_4$: $Z(\mathrm{C}) + 4\,Z(\mathrm{H}) = 6 + 4 \cdot 1 = 10$;
    - аммиак $\mathrm{NH}_3$: $Z(\mathrm{N}) + 3\,Z(\mathrm{H}) = 7 + 3 \cdot 1 = 10$;
    - вода $\mathrm{H}_2\mathrm{O}$: $2\,Z(\mathrm{H}) + Z(\mathrm{O}) = 2 \cdot 1 + 8 = 10$.
        Все три основных гидридных льда несут по $10$ электронов, совпадая с закрытой оболочкой неона $Z(\mathrm{Ne}) = 10$ ($2 + 8$).

2.  **Изоэлектронная четвёрка-десятка ($Z = 14 = Z(\mathrm{Si})$):**
    
    - азот $\mathrm{N}_2$: $2\,Z(\mathrm{N}) = 2 \cdot 7 = 14$;
    - угарный газ $\mathrm{CO}$: $Z(\mathrm{C}) + Z(\mathrm{O}) = 6 + 8 = 14$.
        Оба основных двухатомных летучих компонента внешних областей имеют одинаковое полное число электронов $14 = 2 \cdot 7 = Z(\mathrm{Si})$.

3.  **Статус (`draft`):** арифметические совпадения точны и проверены в `lean/MtCarrier/PlanetogenesisAllometry.lean`; термодинамические линии конденсации (снеговые линии) и межмолекулярные взаимодействия в данной карточке не выведены.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
