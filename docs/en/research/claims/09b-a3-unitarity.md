# 09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)

## Утверждение

Действие одного $9$-битного слова $\Phi \in \mathbb{Z}_{512}$ на полярное состояние ячейки сохраняет квадратичную норму $\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2$ ($A_3$).

## Доказательство (`Machine`): [Машинное доказательство A3 и A4 в Lean 4 (PolarVerletParabola.lean)](../proofs/09b-a3-unitarity-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)

В `lean/MtCarrier/PolarVerletParabola.lean` теорема `a3_a4_from_single_9bit_catalan_word_action` формально доказывает сохранение квадратичной нормы $\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2$ при действии $9$-битного слова $\Phi \in \mathbb{Z}_{512}$.

## Доказательство (`Text`): [Текстовое доказательство дискретной унитарности A3](../proofs/09b-a3-unitarity-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. По замку Каталана $1 + 2^3 = 3^2 = 9$ динамический канал ячейки за один такт переносит одно групповое слово $\Phi \in \mathbb{Z}_{512}$.
2. Групповой сдвиг на $\mathbb{Z}_{512}$ при вакуумном поле [09a](../claims/09a-a5-vacuum-floor.md) оставляет амплитуды $\mu_0, \mu_1$ инвариантными ($\mu_0' = \mu_0,\ \mu_1' = \mu_1$), откуда:

    $$
    \mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
    $$

## Следствия (где используется)

- [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md) | [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md) →
