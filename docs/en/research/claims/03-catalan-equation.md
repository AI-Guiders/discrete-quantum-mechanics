# 03. Физическое происхождение уравнения Каталана и единственность d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)
    - **Wikidata / Справочники:** [Гипотеза Каталана (`Q174955`)](https://www.wikidata.org/wiki/Q174955) · [MathWorld](https://mathworld.wolfram.com/CatalansConjecture.html)

## Предпосылки (сгенерировано из `depends_on`)

- [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)

## Утверждение

Согласование состояний ветвления неделимой ячейки с базисом осевых переходов в $d$-мерном пространстве без внешней памяти фиксирует диофантово уравнение Каталана

$$
1 + 2^d = d^2,
$$

единственным натуральным решением которого является $d = 3$.

## Доказательство (`MachineProof`): [Конструктивное доказательство единственности d = 3 в Lean 4 (MtCarrier/Spec.lean)](../proofs/03-catalan-equation-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

В первом контуре (`lean/MtCarrier/Spec.lean`, без `Classical.choice` и без `sorry`, под аудитом `AxiomGuard.lean`) уравнение Каталана формализовано через мощности бинарных состояний ветвления и переходов осей:

- `catalan_lock_eq_branching_axis_cardinalities (d : Nat)` — равенство мощностей множеств ветвления и осевых переходов эквивалентно `CatalanLock d` (`1 + 2^d = d * d`);
- `catalan_lock_iff_d3 (d : Nat)` и `eq_three_of_catalan_lock (d : Nat)` — конструктивное доказательство импликации `CatalanLock d → d = 3` для всех натуральных $d \in \mathbb{N}$ и цепного правила `CatalanLaw`.

## Доказательство (`MachineProof`): [Доказательство через Mathlib в Lean 4 (CatalanBridge.lean)](../proofs/03-catalan-equation-mathlib.md)

*Lean 4:* [`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MathlibBridge/MathlibBridge/CatalanBridge.lean)

Во втором контуре (`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`) выполнена независимая проверка стандартной библиотекой `Mathlib`:

- `catalan_pow_eq_iff (d : Nat) : 1 + 2 ^ d = d * d ↔ d = 3` — перебор случаев $d < 6$ (`interval_cases d`) и индуктивная оценка `(k + 6)^2 < 1 + 2^(k + 6)` (`nlinarith`) для $d \ge 6$;
- `catalanLock_iff_three (d : Nat) : MtCarrier.CatalanLock d ↔ d = 3` — мост к определению первого контура `MtCarrier.CatalanLock`.

## Доказательство (`TextProof`): [Текстовое доказательство уравнения Каталана 1 + 2^d = d^2](../proofs/03-catalan-equation-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. **Неделимость элементарного объёма (слагаемое $1$):** возбуждение занимает элементарный объём ячейки $\mathcal{S}_{\mathrm{cell}}$ целиком без частичной занятости, что даёт ровно одно неделимое состояние собственной занятости центра $\mathbf{0} = (0,\dots,0)^{\mathsf{T}}$.
2. **Плотное заполнение без пустот (слагаемое $2^d$):** ячейки сомкнуты вплотную без зазоров, поэтому вдоль каждой из $d$ ортогональных осей есть ровно два противоположных направления ($\pm$). Их произведение образует $2^d$ знаковых октантов, и мощность множества неделимых состояний ветвления ячейки равна $|\mathcal{B}_{\mathrm{cell}}(d)| = 1 + 2^d$.
3. **Базис матрицы осевых переходов (правая часть $d^2$):** передача состояния внутри ячейки между $d$ ортогональными осями задаётся множеством всех упорядоченных пар осей — базисом матричной алгебры $M_d(\mathbb{Q})$, размерность которого равна $\dim M_d(\mathbb{Q}) = d^2 = d + d(d-1)$.
4. **Замыкание без внешней памяти:** взаимно-однозначное кодирование состояний ветвления элементами матрицы переходов без информационного дефицита ($d < 3$) и без висячих неадресуемых октантов ($d \ge 4$, где $2^d > d^2$) требует равенства $1 + 2^d = d^2$. Единственное решение в натуральных числах — **$d = 3$**.

## Следствия (где используется)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](../diary/2026-12-19-02-catalan-equation-d3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [02c. Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md) | [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md) →
