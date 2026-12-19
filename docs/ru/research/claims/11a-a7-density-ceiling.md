# 11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04. Девятибитный регистр Z_512 и вакуумный квант mu_vac = 1](../claims/04-z512-phase-ring.md)
- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](../claims/09b-a3-unitarity.md)

## Утверждение

Полярная плотность состояния в ячейке ограничена сверху потолком четверть-диска $\rho_q \le K_P^2 = 4096$ ($A_7$).

## Доказательство (`TextProof`)

1. Из разбиения $9$-битного регистра ($3 + 6$ бит, [04](04-z512-phase-ring.md)) дробная мантисса амплитуды ограничена $K_P = 2^6 = 64$.
2. По [09b](09b-a3-unitarity.md) амплитуды $\mu_c$ сохраняются при эволюции, поэтому потолок четверть-диска инвариантен во времени:

    $$
    \rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 4096.
    $$

## Следствия (где используется)

- [11e. Теорема A16: стационарность фермионного запрета Паули](../claims/11e-a16-pauli-exclusion.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [10. Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md) | [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](../claims/11b-a6-pauli-ceiling-mixing.md) →
