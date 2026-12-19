# 11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

## Утверждение

На кольце $\mathbb{Z}_{512}$ направленный фазовый сдвиг ограничен полупериодом $\Phi_{\mathrm{Pauli}}(3) = 256$, выше которого наступает фазовое перемешивание при сохранении обратимости ($A_6$).

## Доказательство (`Machine`): [Машинное доказательство A6 в Lean 4 (WorldTrajectory.lean)](../proofs/11b-a6-pauli-ceiling-mixing-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)

В `lean/MtCarrier/WorldTrajectory.lean` теорема `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41` формально устанавливает потолок Паули $\Phi_{\mathrm{Pauli}}(3) = 256$ на затворе фазового кольца.

## Доказательство (`Text`): [Текстовое доказательство полупериода Паули A6 (256 тиков)](../proofs/11b-a6-pauli-ceiling-mixing-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. На циклическом кольце длины $512$ старший бит ($2^8 = 256$) задаёт границу направленного сдвига со знаком:

    $$
    |\Phi| \le \Phi_{\mathrm{Pauli}}(3) = 256.
    $$

2. В связке с обратимым шагом Верле [10](../claims/10-symplectic-verlet-a13.md) сверхпороговые сдвиги закручивают фазу по всему кольцу $\mathbb{Z}_{512}$, порождая обратимое фазовое перемешивание без потери информации.

## Следствия (где используется)

- [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md) | [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md) →
