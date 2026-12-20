# 11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

## Утверждение

Полный фазовый бюджет $13$-узлового ядра $B_1(3)$ задаёт целочисленный порог дискретности $\Delta\varphi_{\mathrm{disc}}(3) = 41$: движение с $|\Phi| < 41$ бездиссипативно, а при $|\Phi| \ge 41$ реализуется линейный макропредел ($A_8$).

## Доказательство (`Machine`): [Машинное доказательство A8 и единственности делимости 41 в Lean 4](../proofs/11c-a8-heisenberg-deadband-41-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `a8_heisenberg_deadband_41`

- `heisenberg_divisibility_d3` и `heisenberg_divisibility_lock_unique_d3_up_to_8` (`lean/MtCarrier/Spec.lean`) — доказательство того, что целочисленная делимость `(2^(1+2^d) + (1+2d(d-1)) + 2^d) mod (1+2d(d-1)) = 0` однозначно выделяет $d = 3$ и даёт $\Delta\varphi_{\mathrm{disc}}(3) = 41$.
- `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41` (`lean/MtCarrier/WorldTrajectory.lean`) — формализация затвора $|\Phi| < 41 \implies \widehat{n}_E = 0$.

## Доказательство (`Text`): [Доказательство порога дискретности 41 и мёртвой зоны Гейзенберга A8](../proofs/11c-a8-heisenberg-deadband-41-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. **Происхождение числа $533$ и порога $41$:** в $d = 3$ полный однотактовый бюджет складывается из мощности фазового кольца $N_{\mathrm{ring}} = 512$ ([04a](../claims/04a-z512-phase-ring.md)), числа узлов локального ядра $N_\varphi(3) = 1 + 12 = 13$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md)) и числа октантов плотного заполнения $2^3 = 8$:

    $$
    512 + 13 + 8 = 533 = 13 \times 41.
    $$

    Равномерное распределение этого бюджета по $N_\varphi(3) = 13$ узлам ядра $B_1(3)$ даёт точный целочисленный квант порога $\Delta\varphi_{\mathrm{disc}}(3) = 533 / 13 = 41$ тик.

2. **Действие затвора дискретности:** пусть $\Phi_0 \in (-256, 256]$ — свёрнутый фазовый импульс шага. Затвор дискретности определяет число пороговых квантов $\widehat{n}_E := \lfloor |\Phi_0| / 41 \rfloor$ и выходной сдвиг:

    $$
    \Phi = \mathbf{1}_{\widehat{n}_E \ge 1} \cdot \Phi_0.
    $$

    - При $|\Phi_0| < 41$ имеем $\widehat{n}_E = 0$, откуда $\Phi = 0$: подпороговые флуктуации не вызывают сдвига фазы на кольце (бездиссипативная мёртвая зона).
    - При $|\Phi_0| \ge 41$ имеем $\widehat{n}_E \ge 1$, откуда $\Phi = \Phi_0$, что переводит узел в линейный надпороговый режим эволюции.

## Следствия (где используется)

- [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [16a. Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](16a-floor0-energy-ladder-ne.md)
- [18a. Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [19c. Туннелирование на решётке и пороговое происхождение правила Борна](19c-lattice-tunneling-and-born-rule.md)
- [21e. Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md) | [11d. Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md) →
