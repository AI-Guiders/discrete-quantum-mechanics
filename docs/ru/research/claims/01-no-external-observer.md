# 01. Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Axiom`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

## Утверждение

Внешнего наблюдателя за пределами физической природы $\mathfrak{U}$ не существует: любой наблюдатель, прибор и носитель сигнала сам состоит из элементов $\mathfrak{U}$ и взаимодействует внутри неё.

## Доказательство (`MachineProof`): [Формальное доказательство в Lean 4 (Spec.lean / HardwarePhotovoltaics.lean)](../proofs/01-no-external-observer-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean)

- `internal_observer_no_outside_lattice_and_sat_semantic_isomorphism_operator` (`lean/MtCarrier/HardwarePhotovoltaics.lean`) — формализация невозможности внешнего наблюдателя вне решётки в рамках конструктивного контура `MtCarrier`.
- `d1_d0_zero` и `discrete_gauss_law_cube_zero` (`lean/MtCarrier/HolonomyMaxwell.lean`) — машинная проверка точной нильпотентности кограничных операторов $d_1 \circ d_0 = 0$ и $d_2 \circ d_1 = 0$.

## Доказательство (`TextProof`): [Текстовое доказательство отсутствия внешнего наблюдателя](../proofs/01-no-external-observer-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1. Пусть совокупная физическая природа $\mathfrak{U}$ определена как множество всех физически взаимодействующих подсистем (замкнутый по взаимодействиям граф).
2. Предположим, что существует некоторая внешняя сущность $\mathcal{E}_{\mathrm{ext}}$, способная наблюдать систему (считывать её состояние) или воздействовать на её эволюцию. Любой такой обмен информацией представляет собой физическое причинное взаимодействие, следовательно, $\mathcal{E}_{\mathrm{ext}} \in \mathfrak{U}$ вопреки допущению «вне $\mathfrak{U}$».
3. Напротив, если $\mathcal{E}_{\mathrm{ext}}$ не вступает в физическое взаимодействие с $\mathfrak{U}$, она лежит в ядре проекции $\ker\Pi$. В силу кограничной нильпотентности разностных операторов на решётке:

    $$
    D_1 D_0 = 0, \qquad D_2 D_1 = 0,
    $$

    любая степень свободы из $\ker\Pi$ даёт тождественно нулевой вклад во все наблюдаемые физические потоки.

Следовательно, описание системы обязано строиться строго изнутри $\mathfrak{U}$, без обращения к внешнему наблюдателю или внешнему оракулу.

## Следствия (где используется)

- [02a. Отсутствие внешней памяти у физической природы](02a-no-external-memory.md)
- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр](../diary/2026-12-19-01-descent-from-continuum-to-nodes.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

[02a. Отсутствие внешней памяти у физической природы](02a-no-external-memory.md) →
