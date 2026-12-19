# 11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [CPT-инвариантность (`Q260060`)](https://www.wikidata.org/wiki/Q260060) · [nLab](https://ncatlab.org/nlab/show/PCT%20theorem) · [БРЭ](https://bigenc.ru/c/cpt-teorema-5d14fd)

## Предпосылки (сгенерировано из `depends_on`)

- [09c. Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

## Утверждение

Динамика на $O_2(3) \times \mathbb{Z}_{512}$ обладает глобальной калибровочной $U(1)$-инвариантностью и дискретной $C/P/T$-симметрией ($A_{14}$).

## Доказательство (`Machine`): [Машинное доказательство A14 в Lean 4 (WorldTrajectory.lean / FaceAlgebra.lean)](../proofs/11d-a14-u1-cpt-symmetry-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)

- `a14_u1_global_phase_shift_invariance` (`lean/MtCarrier/WorldTrajectory.lean`) — строгая инвариантность разностей фаз при глобальном сдвиге $\varphi \mapsto \varphi + c$.
- `projC_even_projS_odd_interior` (`lean/MtCarrier/FaceAlgebra.lean`) — чётность $C(-a) = C(a)$ и нечётность $S(-a) = -S(a)$ на квадратной грани.

## Доказательство (`Text`): [Текстовое доказательство U(1)-инвариантности и C/P/T-симметрии A14](../proofs/11d-a14-u1-cpt-symmetry-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Глобальный сдвиг фаз $\varphi \mapsto \varphi + c \pmod{512}$ оставляет разности фаз на всех рёбрах инвариантными, задавая точную $U(1)$-симметрию.
2. Чётность и нечётность проекций грани $C(-a) = C(a)$, $S(-a) = -S(a)$ вместе с точной инволютивной обратимостью закона Верле [10](../claims/10-symplectic-verlet-a13.md) обеспечивают дискретную $C/P/T$-симметрию.

## Следствия (где используется)

- [19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md) | [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md) →
