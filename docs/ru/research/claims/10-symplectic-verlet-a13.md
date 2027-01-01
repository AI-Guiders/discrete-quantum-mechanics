# Теорема A13: единственность двухшагового симплектического закона Верле

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `20/201` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [`Q2984997`](https://www.wikidata.org/wiki/Q2984997)

## Предпосылки

- [Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)

## Утверждение

Двухтактовая рекурсия $(q, p) \mapsto (\alpha q + \beta p + \Phi, q)$ на $\mathbb{Z}_{512}^2$ обратима и сохраняет фазовый объём тогда и только тогда, когда $(\alpha, \beta) = (2, -1)$ ($A_{13}$).

## Доказательство (`Machine`): [Машинное доказательство единственности шага Верле A13 в Lean 4](../proofs/10-symplectic-verlet-a13-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `verlet_coefficients_uniqueness_from_a13, a13_verlet_from_clock_shift_and_unit_symplectic_det`

## Доказательство (`Text`): [Доказательство единственности симплектического шага Верле A13](../proofs/10-symplectic-verlet-a13-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

В силу [02c](../claims/02c-reversible-two-step-evolution.md) локальная эволюция без внешней памяти имеет вид линейной двухшаговой рекурсии на фазовом торе $\mathbb{Z}_{512}^2$:

$$
\begin{pmatrix} q' \\ p' \end{pmatrix} = \begin{pmatrix} \alpha q + \beta p + \Phi \\ q \end{pmatrix} \pmod{512}.
$$

На циклическом кольце $\mathbb{Z}_{512}$ отсутствует выделенный абсолютный нуль фазы (сдвиговая инвариантность $(q + c, p + c) \mapsto q' + c$), а обратимость без потери состояний требует сохранения ориентированного фазового объёма ($\det J = +1$).

Решение полученной системы в задаче [единственности коэффициентов Верле](../problems/verlet-uniqueness-system.md) однозначно фиксирует $(\alpha, \beta) = (2, -1)$ и инволютивное обращение времени:

$$
q' \equiv 2q - p + \Phi \pmod{512}, \qquad p \equiv 2p' - q' + \Phi \pmod{512}.
$$

## Следствия

- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md)
- [Закон сохранения энергии](21a-conservation-of-energy.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)
- [Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна](brillouin-dispersion-o2-3-stability.md)
- [Несовместимость арифметики IEEE-754 с унитарностью A3 и обратимостью A13](float-arithmetic-axiom-violation.md)
- [Тепловая смерть M-слоя невозможна](heat-death-impossible-m-layer.md)
- [Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти](landauer-bypass-and-maxwell-demon-o2-3.md)
- [Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули](spinor-relative-phase-invariant.md)
- [Квадратура с треугольным ядром Грина, парабола Верле с периодом 1024 и тетраэдральное действие](verlet-parabola-period-1024-and-action.md)
- [Инвариантный баланс потенциала и знаменателя ворот вдоль эволюции поля](worldline-potential-denominator-balance.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)](../operators/verlet-lagrangian-hamiltonian-operators.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
