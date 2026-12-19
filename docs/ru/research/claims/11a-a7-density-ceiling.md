# 11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)

## Утверждение

Полярная плотность состояния в ячейке ограничена сверху потолком четверть-диска $\rho_q \le K_P^2 = 4096$ ($A_7$).

## Доказательство (`Machine`): [Машинное доказательство A7 в Lean 4 (PolarVerletParabola.lean)](../proofs/11a-a7-density-ceiling-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)

В `lean/MtCarrier/PolarVerletParabola.lean` теорема `a7_quarter_disk_step_invariant` формально доказывает инвариантность ограничения четверть-диска $\mu_0^2 + \mu_1^2 \le K_P^2 = 4096$ на каждом шаге эволюции.

## Доказательство (`Text`): [Текстовое доказательство потолка плотности четверть-диска A7](../proofs/11a-a7-density-ceiling-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Из разбиения $9$-битного регистра ($3 + 6$ бит, [04a](../claims/04a-z512-phase-ring.md)) дробная мантисса амплитуды ограничена $K_P = 2^6 = 64$.
2. По [09b](../claims/09b-a3-unitarity.md) амплитуды $\mu_c$ сохраняются при эволюции, поэтому потолок четверть-диска инвариантен во времени:

    $$
    \rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 4096.
    $$

## Следствия (где используется)

- [11e. Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [16. Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](16-zigzag-mass-mechanism.md)
- [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](19a-navier-stokes-and-vortex-regularization.md)
- [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md) | [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md) →
