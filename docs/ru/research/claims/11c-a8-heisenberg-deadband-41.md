# 11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

## Утверждение

Полный фазовый бюджет $13$-узлового ядра $B_1(3)$ задаёт целочисленный порог дискретности $\Delta\varphi_{\mathrm{disc}}(3) = 41$: движение с $|\Phi| < 41$ бездиссипативно, а при $|\Phi| \ge 41$ реализуется линейный макропредел ($A_8$).

## Доказательство (`Machine`): [Машинное доказательство A8 и единственности делимости 41 в Lean 4](../proofs/11c-a8-heisenberg-deadband-41-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)

- `heisenberg_divisibility_d3` и `heisenberg_divisibility_lock_unique_d3_up_to_8` (`lean/MtCarrier/Spec.lean`) — доказательство того, что целочисленная делимость `(2^(1+2^d) + (1+2d(d-1)) + 2^d) mod (1+2d(d-1)) = 0` однозначно выделяет $d = 3$ и даёт $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
- `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41` (`lean/MtCarrier/WorldTrajectory.lean`) — формализация затвора $|\Phi| < 41 \implies \widehat{n}_E = 0$.

## Доказательство (`Text`): [Текстовое доказательство порога дискретности 41 (A8)](../proofs/11c-a8-heisenberg-deadband-41-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Сумма ёмкости кольца, размера локального ядра и октантного веса ($512 + 13 + 8 = 533$) делится на $N_\phi(3) = 13$ без остатка:

    $$
    \Delta\varphi_{\mathrm{disc}}(3) = \frac{533}{13} = 41, \qquad \Phi = 0 \;\lor\; |\Phi| \ge 41.
    $$

2. Подпороговые флуктуации ($|\Phi| < 41$) не пересекают затвор дискретности ($\widehat{n}_E = 0$), обеспечивая бездиссипативную мёртвую зону, тогда как сверхпороговые сдвиги дают линейную макродинамику.

## Следствия (где используется)

- [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [16a. Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [18a. Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [19c. Туннелирование на решётке и пороговое происхождение правила Борна](19c-lattice-tunneling-and-born-rule.md)
- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md) | [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md) →
