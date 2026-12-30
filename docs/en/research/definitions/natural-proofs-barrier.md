# Барьер естественных доказательств (Razborov–Rudich)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`

## Prerequisites

- [Физическая машина Тьюринга ФМТ (сорт M)](turing-machine-m.md)
- [Линейная динамика ФМТ в классе P и необратимость макропроекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](../claims/post-completeness-and-3sat-channel-branching.md)

- **В классической теории сложности (АМТ):** свойство булевых функций называется *естественным*, если оно (1) выполняется для заметной доли всех случайных функций (*largeness*) и (2) эффективно проверяется по таблице истинности (*constructivity*). При существовании криптографически стойких односторонних функций / псевдослучайных генераторов естественное свойство не может доказать суперполиномиальные нижние оценки.
- **В двусортной модели (ФМТ):** односторонняя проекция $\mathcal{M} \to \mathcal{T}$ (склейка $5184^{N^3}$ микросостояний, [необратимость проекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)) и ветвление прообразов Канала $2$ ($7^T$, [3-SAT и $7^T$](../claims/post-completeness-and-3sat-channel-branching.md)) встроены в саму архитектуру. Следовательно, разделяющее свойство обязано быть *редким и структурным*, а не свойством типичной случайной таблицы.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
