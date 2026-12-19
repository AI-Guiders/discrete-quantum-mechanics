# 09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

На квадратной грани со стороной квадранта $Q_\square = 128$ $512$ фаз кольца $\mathbb{Z}_{512}$ не схлопываются в ноль тогда и только тогда, когда амплитуда удовлетворяет условию вакуумного пола $\mu \ge 1$ ($A_5$).

## Доказательство (`Machine`): [Машинное доказательство A5 в Lean 4 (PolarVerletParabola.lean)](../proofs/09a-a5-vacuum-floor-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)

В `lean/MtCarrier/PolarVerletParabola.lean` теорема `a5_vacuum_floor_from_ring_visibility_and_iv263` формально доказывает эквивалентность невырожденности кольца на квадратной грани и условия $\mu \ge 1$ по закону `CatalanLaw`.

## Доказательство (`Text`): [Текстовое доказательство вакуумного пола A5 (mu >= 1)](../proofs/09a-a5-vacuum-floor-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. На квадратной грани выполняется точное $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$.
2. Следовательно, $\ell_1$-норма вектора грани равна $\mu\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\mu$, что строго положительно в $\mathbb{Z}_{\ge 0}$ тогда и только тогда, когда:

    $$
    \mu \ge 1.
    $$

## Следствия (где используется)

- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [20d. Отсутствие вакуумной катастрофы (Lambda_M = 0) и горизонтная кривизна пузыря](20d-vacuum-catastrophe-cancellation-and-horizon-lambda.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md) | [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md) →
