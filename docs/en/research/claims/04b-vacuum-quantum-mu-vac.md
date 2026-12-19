# 04b. Вакуумный квант сдвига mu_vac = 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [03. Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)

## Утверждение

Арифметическая единица $9$-битного фазового кольца $\mathbb{Z}_{512}$ — минимальный ненулевой квант сдвига — равна $\mu_{\mathrm{vac}} = 1$.

## Доказательство (`MachineProof`): [Формальное доказательство mu_vac = 1 в Lean 4 (Spec.lean)](../proofs/04b-vacuum-quantum-mu-vac-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

В `lean/MtCarrier/Spec.lean` теоремы `canonical_d3_constants` и `star_boolean_density_lock_iff_d3` фиксируют минимальный вакуумный квант `muVac d = 1` в ядре регистра при $d = 3$.

## Доказательство (`TextProof`): [Текстовое доказательство вакуумного кванта mu_vac = 1](../proofs/04b-vacuum-quantum-mu-vac-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. В [03](../claims/03-catalan-equation.md) уравнение Каталана $1 + 2^d = d^2$ при $d = 3$ связывает $8$-битный октантный регистр $2^3$ с полным $9$-битным словом $3^2$ ([04a](../claims/04a-z512-phase-ring.md)).
2. Разность между числом бит полного слова и числом бит октантных ячеек задаёт неделимый вакуумный квант:

    $$
    \mu_{\mathrm{vac}} = d^2 - 2^d = 9 - 8 = 1.
    $$

## Следствия (где используется)

- [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](../diary/2026-12-19-02-catalan-equation-d3.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md) | [05. Шаг эволюции строго по ближайшему двухосевому ребру](05-nearest-edge-step.md) →
