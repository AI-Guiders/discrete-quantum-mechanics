# 10. Теорема A13: единственность двухшагового симплектического закона Верле

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [Интегрирование Верле (`Q2984997`)](https://www.wikidata.org/wiki/Q2984997)

## Предпосылки (сгенерировано из `depends_on`)

- [02c. Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)
- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)

## Утверждение

Двухтактовая рекурсия $(q, p) \mapsto (\alpha q + \beta p + \Phi, q)$ на $\mathbb{Z}_{512}^2$ обратима и сохраняет фазовый объём тогда и только тогда, когда $(\alpha, \beta) = (2, -1)$ ($A_{13}$).

## Доказательство (`Machine`): [Машинное доказательство единственности шага Верле A13 в Lean 4](../proofs/10-symplectic-verlet-a13-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)

В `lean/MtCarrier/PolarVerletParabola.lean` доказаны:
- `verlet_coefficients_uniqueness_from_a13` — единственность $(\alpha, \beta) = (2, -1)$ из $\alpha + \beta = 1$ и $-\beta = 1$;
- `a13_verlet_from_clock_shift_and_unit_symplectic_det` — точная обратимость шага Верле в целых числах без вещественных вычислений.

## Доказательство (`Text`): [Текстовое доказательство единственности шага Верле A13](../proofs/10-symplectic-verlet-a13-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В силу [02c](../claims/02c-reversible-two-step-evolution.md) эволюция без внешней памяти локально двухтактова и обратима во времени.
2. Отсутствие выделенного абсолютного нуля на циклическом кольце $\mathbb{Z}_{512}$ (сдвиговая инвариантность $(q+1, p+1) \mapsto q'+1$) даёт:

    $$
    \alpha + \beta = 1.
    $$

3. Сохранение ориентированного числа состояний на фазовом торе $\mathbb{Z}_{512}^2$ (единичный симплектический определитель матрицы перехода) даёт:

    $$
    \det \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix} = -\beta = 1 \quad\Longrightarrow\quad \beta = -1,\quad \alpha = 2.
    $$

4. При $(\alpha, \beta) = (2, -1)$ шаг Верле

    $$
    \varphi(t+1) \equiv 2\varphi(t) - \varphi(t-1) + \Phi \pmod{512}
    $$

    обладает точной инволютивной обратимостью.

## Следствия (где используется)

- [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [13. Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md) | [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md) →
