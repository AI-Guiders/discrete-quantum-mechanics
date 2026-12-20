# 03. Физическое происхождение уравнения Каталана и единственность d = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Гипотеза Каталана (`Q174955`)](https://www.wikidata.org/wiki/Q174955) · [MathWorld](https://mathworld.wolfram.com/CatalansConjecture.html)

## Предпосылки (сгенерировано из `depends_on`)

- [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)

## Утверждение

Согласование состояний ветвления неделимой ячейки с базисом осевых переходов в $d$-мерном пространстве без внешней памяти фиксирует диофантово уравнение Каталана

$$
1 + 2^d = d^2,
$$

единственным натуральным решением которого является $d = 3$.

## Доказательство (`External`): [Теорема Михайлеску (бывшая гипотеза Каталана)](../proofs/03-catalan-equation-external.md)

*Публикация:* Mihăilescu, P. (2004). Primary Cyclotomic Units and a Proof of Catalan's Conjecture. J. Reine Angew. Math. (Crelle), 572, 167–195. ([источник](https://mathworld.wolfram.com/CatalansConjecture.html))

**Формулировка (теорема Михайлеску, 2002):** уравнение в натуральных числах

$$
x^p - y^q = 1 \qquad (x, y > 0,\;\; p, q > 1)
$$

имеет единственное решение $x = 3,\ p = 2,\ y = 2,\ q = 3$ ($3^2 - 2^3 = 1$).

В частности, для $1 + 2^d = d^2$ это гарантирует, что $d = 3$ остаётся единственным решением даже при отказе от фиксации показателей $(p, q) = (2, d)$ в классе всех совершенных степеней.

## Доказательство (`Machine`): [Конструктивное доказательство единственности d = 3 в Lean 4 (MtCarrier/Spec.lean)](../proofs/03-catalan-equation-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `catalan_lock_iff_d3, eq_three_of_catalan_lock`

В первом контуре (`lean/MtCarrier/Spec.lean`, без `Classical.choice` и без `sorry`, под аудитом `AxiomGuard.lean`) уравнение Каталана формализовано через мощности бинарных состояний ветвления и переходов осей:

- `catalan_lock_eq_branching_axis_cardinalities (d : Nat)` — равенство мощностей множеств ветвления и осевых переходов эквивалентно `CatalanLock d` (`1 + 2^d = d * d`);
- `catalan_lock_iff_d3 (d : Nat)` и `eq_three_of_catalan_lock (d : Nat)` — конструктивное доказательство импликации `CatalanLock d → d = 3` для всех натуральных $d \in \mathbb{N}$ и цепного правила `CatalanLaw`.

## Доказательство (`Machine`): [Доказательство через Mathlib в Lean 4 (CatalanBridge.lean)](../proofs/03-catalan-equation-mathlib.md)

*Lean 4 (Mathlib):* [`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MathlibBridge/MathlibBridge/CatalanBridge.lean) · `catalan_pow_eq_iff, catalanLock_iff_three`

Во втором контуре (`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`) выполнена независимая проверка стандартной библиотекой `Mathlib`:

- `catalan_pow_eq_iff (d : Nat) : 1 + 2 ^ d = d * d ↔ d = 3` — перебор случаев $d < 6$ (`interval_cases d`) и индуктивная оценка `(k + 6)^2 < 1 + 2^(k + 6)` (`nlinarith`) для $d \ge 6$;
- `catalanLock_iff_three (d : Nat) : MtCarrier.CatalanLock d ↔ d = 3` — мост к определению первого контура `MtCarrier.CatalanLock`.

## Доказательство (`Text`): [Вывод уравнения Каталана 1 + 2^d = d^2 и единственности d = 3](../proofs/03-catalan-equation-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. **Происхождение левой и правой частей:**
    - **Неделимость элементарного объёма (слагаемое $1$):** возбуждение занимает элементарный объём ячейки целиком, что даёт $1$ состояние собственной занятости центра $\mathbf{0}$.
    - **Плотное заполнение без пустот (слагаемое $2^d$):** вдоль каждой из $d$ ортогональных осей имеются два противоположных направления ($\pm$), что даёт $2^d$ знаковых октантов; итого $|\mathcal{B}_{\mathrm{cell}}(d)| = 1 + 2^d$.
    - **Базис осевых переходов (правая часть $d^2$):** упорядоченные пары осей образуют базис матричной алгебры $M_d(\mathbb{Q})$ размерности $d^2 = d + d(d-1)$.
    - Взаимно-однозначная адресация без внешней памяти требует равенства $1 + 2^d = d^2$.

2. **Проверка малых $d \in \{1, 2, 3, 4, 5\}$:**
    - $d = 1$: $1 + 2 = 3 \ne 1$;
    - $d = 2$: $1 + 4 = 5 \ne 4$;
    - $d = 3$: $1 + 8 = 9 = 3^2$ (решение);
    - $d = 4$: $1 + 16 = 17 \ne 16$;
    - $d = 5$: $1 + 32 = 33 > 25$.

3. **Отсутствие решений при $d \ge 5$ (индукция):** докажем, что $1 + 2^d > d^2$ для всех целых $d \ge 5$:
    - *База ($d = 5$):* $33 > 25$.
    - *Шаг ($d \to d + 1$ при $d \ge 5$):* заметим, что при $d \ge 5$ имеем $d^2 - 2d - 1 = (d - 1)^2 - 2 \ge 14 > 0$, откуда $(d + 1)^2 = d^2 + 2d + 1 < 2\,d^2$. По предположению индукции $2^d \ge d^2$ (так как $1 + 2^d > d^2 \implies 2^d \ge d^2$), следовательно:

    $$
    1 + 2^{d+1} = 1 + 2 \cdot 2^d \ge 1 + 2\,d^2 > 2\,d^2 > (d + 1)^2.
    $$

Таким образом, $d = 3$ — единственное натуральное решение уравнения $1 + 2^d = d^2$.

## Следствия (где используется)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](../diary/2026-12-19-02-catalan-equation-d3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [02c. Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md) | [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md) →
