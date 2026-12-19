# 02b. Неделимость ячейки и конечность локального регистра Z_{2^m}

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02a. Отсутствие внешней памяти у физической природы](02a-no-external-memory.md)

**Постулат неделимости элементарного объёма:** элементарная ячейка $\mathcal{S}_{\mathrm{cell}}$ физически неделима — возбуждение занимает её целиком и не может размещаться в бесконечной иерархии вложенных подъячеек.

## Утверждение

Состояние элементарной ячейки на каждом такте не может кодироваться вещественным числом $x \in \mathbb{R}$ бесконечной разрядности, а хранится в конечном двоичном слове на циклическом кольце вычетов $\mathbb{Z}_{2^m}$.

## Доказательство (`TextProof`): [Текстовое доказательство конечности локального регистра Z_{2^m}](../proofs/02b-finite-cell-register-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex)

1. Запись произвольного $x \in \mathbb{R}$ требует актуально бесконечной последовательности независимых двоичных разрядов $\{b_k\}_{k=1}^\infty$.
2. Хранение и обновление этого бесконечного хвоста разрядов требовало бы либо (а) бесконечной матрёшки физически независимых подъячеек внутри $\mathcal{S}_{\mathrm{cell}}$, либо (б) выноса разрядов во внешнее хранилище за пределами $\mathfrak{U}$.
3. Вариант (а) исключён постулатом неделимости $\mathcal{S}_{\mathrm{cell}}$; вариант (б) исключён теоремой [02a](../claims/02a-no-external-memory.md). Следовательно, регистр ячейки конечен ($N = 2^m$ состояний на $\mathbb{Z}_{2^m}$).

## Следствия (где используется)

- [02c. Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)
- [03. Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [05. Шаг эволюции строго по ближайшему двухосевому ребру](05-nearest-edge-step.md)
- [Бинарная занятость ячейки b(x) ∈ {0, 1}](../definitions/binary-occupancy.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр](../diary/2026-12-19-01-descent-from-continuum-to-nodes.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [02a. Отсутствие внешней памяти у физической природы](02a-no-external-memory.md) | [02c. Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md) →
