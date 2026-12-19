# 11e. Теорема A16: стационарность фермионного запрета Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [Принцип Паули (`Q131594`)](https://www.wikidata.org/wiki/Q131594) · [nLab](https://ncatlab.org/nlab/show/Pauli%20exclusion%20principle) · [БРЭ](https://bigenc.ru/c/printsip-pauli-c24b81)

## Предпосылки (сгенерировано из `depends_on`)

- [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

## Утверждение

Фермионный предикат запрета Паули стационарен вдоль траекторий эволюции и вносит постоянный сдвиг полуоборота $\Phi_{\mathrm{Pauli}} = 256$ тиков ($A_{16}$).

## Доказательство (`Machine`): [Машинное доказательство A16 в Lean 4 (PolarVerletParabola.lean)](../proofs/11e-a16-pauli-exclusion-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `pauli_predicate_time_invariant`

Формальная верификация инвариантности фермионного предиката Паули вдоль траекторий эволюции (без аксиомы выбора и `sorry`).

## Доказательство (`Text`): [Текстовое доказательство стационарности запрета Паули A16](../proofs/11e-a16-pauli-exclusion-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В полярном регистре амплитуды $\mu_0, \mu_1$ и разность фаз $\varphi_1 - \varphi_0$ являются инвариантами времени ([09b](../claims/09b-a3-unitarity.md), [09c](../claims/09c-a4-spinor-coherence.md)).
2. Поэтому предикат Паули ($\mu_0^2, \mu_1^2 > 2048,\ |\varphi_1 - \varphi_0| < 41$) стационарен и при совпадении состояний добавляет полупериод $\Phi_{\mathrm{Pauli}} = 256$ тиков ($\pi$ рад, $e^{i\pi} = -1$).

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md) | [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md) →
