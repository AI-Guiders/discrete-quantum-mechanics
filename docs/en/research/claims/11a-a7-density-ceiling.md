# 11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Следствие: мощность фазового кольца N_ring = 512 (Z_512)](04a-z512-phase-ring.md)
- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)

## Утверждение

Полярная плотность состояния в ячейке ограничена сверху потолком четверть-диска $\rho_q \le K_P^2 = 4096$ ($A_7$).

## Доказательство (`Machine`): [Машинное доказательство A7 в Lean 4 (PolarVerletParabola.lean)](../proofs/11a-a7-density-ceiling-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `a7_quarter_disk_step_invariant`



## Доказательство (`Text`): [Текстовое доказательство потолка плотности четверть-диска A7](../proofs/11a-a7-density-ceiling-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

Из разбиения $9$-битного регистра ячейки на $3$ старших октантных бита и $6$ младших битов мантиссы ([04a](../claims/04a-z512-phase-ring.md)) максимальная амплитуда одной компоненты ограничена ёмкостью $6$-битной мантиссы:

$$
K_P = 2^6 = 64, \qquad 1 \le \mu_c \le K_P.
$$

По теореме унитарности $A_3$ ([09b](../claims/09b-a3-unitarity.md)) сумма квадратов амплитуд сохраняется при каждом такте эволюции. Поскольку две полярные компоненты ячейки удовлетворяют суммарному ограничению четверть-диска $\mu_0^2 + \mu_1^2 \le K_P^2$, получаем инвариантный во времени потолок плотности:

$$
\rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 64^2 = 4096.
$$

## Следствия (где используется)

- [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [16. Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](16-zigzag-mass-mechanism.md)
- [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](19a-navier-stokes-and-vortex-regularization.md)
- [20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)
- [22e. Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [24a. Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](24a-hydrogen-bond-and-life-windows.md)
- [25a. Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md) | [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md) →
