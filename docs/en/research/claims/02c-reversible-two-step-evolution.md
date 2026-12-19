# 02c. Обратимость и двухтактовость локальной эволюции

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02a. Отсутствие внешней памяти у физической природы](02a-no-external-memory.md)
- [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)

## Утверждение

Локальный закон эволюции на конечном регистре $\mathbb{Z}_{2^m}$ без внешнего стока информации обязан быть взаимно-однозначным (обратимым во времени) и двухтактовым (второго порядка).

## Доказательство (`MachineProof`): [Формальное доказательство обратимости без тепловыделения Ландауэра в Lean 4](../proofs/02c-reversible-two-step-evolution-lean4.md)

*Lean 4:* [`lean/MtCarrier/ReversibleComputing.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ReversibleComputing.lean)

В `lean/MtCarrier/ReversibleComputing.lean` теорема `reversible_computing_zero_landauer_heat_and_paradox_resolutions_operator` формализует обратимость дискретной динамики без стирания информации и без диссипации Ландауэра для произвольного $d$ по `CatalanLaw`.

## Доказательство (`TextProof`): [Текстовое доказательство обратимости и двухтактовости эволюции](../proofs/02c-reversible-two-step-evolution-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1. В силу [02b](../claims/02b-finite-cell-register.md) число состояний ячейки конечно. Необратимое схлопывание двух различных состояний в одно требует стирания минимум одного бита информации.
2. По [02a](../claims/02a-no-external-memory.md) внешнего резервуара для сброса стёртых битов не существует; следовательно, шаг эволюции является биекцией на пространстве состояний и точно обратим во времени.
3. Поскольку состояние одного такта фиксирует лишь текущую фазу, для задания скорости (разности фаз) без обращения к внешней памяти необходимы и достаточны два последовательных такта $(t - 1, t)$.

## Следствия (где используется)

- [08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр](../diary/2026-12-19-01-descent-from-continuum-to-nodes.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md) | [03. Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md) →
