# 04a. Девятибитный регистр Z_512 и три его разложения

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [02b. Неделимость ячейки и конечность локального регистра Z_{2^m}](02b-finite-cell-register.md)
- [03. Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)

## Утверждение

При $d = 3$ однооборотный локальный регистр ячейки имеет разрядность $m = d^2 = 9$ бит, то есть образует кольцо вычетов $\mathbb{Z}_{512}$, в котором все $9$ бит задействованы в динамике (без неиспользуемых разрядов).

## Доказательство (`Machine`): [Формальное доказательство канонических констант Z_512 в Lean 4 (Spec.lean)](../proofs/04a-z512-phase-ring-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `canonical_d3_constants`

В `Spec.lean` (строки 237–250) теорема `canonical_d3_constants (d : Nat)` доказывает для произвольного `d : Nat` эквивалентность `CatalanLaw` с системой операторных тождеств:

- `modBits d = d * d`
- `nRing d = dInSquare * qSquare d`
- `nRing d = 2 * phiPauli d`
- `2 ^ (nNeighbors d) = (kP d) ^ 2`
- `epsDenom d = kP d * qSquare d`

В сочетании с `eq_three_of_catalan_lock : CatalanLock d → d = 3` (строка 253) при `d = 3` это даёт `modBits 3 = 9`, `nRing 3 = 512`, `phiPauli 3 = 256`, `qSquare 3 = 128`, `kP 3 = 64` (конструктивно, без `Classical.choice` и `sorryAx`).

## Доказательство (`Text`): [Текстовое доказательство разрядности Z_512 и трёх разложений](../proofs/04a-z512-phase-ring-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1. Из [02b](../claims/02b-finite-cell-register.md) локальный регистр ячейки конечен ($2^m$ состояний).
2. Из [03](../claims/03-catalan-equation.md) число независимых бит в базисе осевых переходов при $d = 3$ равно $m = d^2 = 1 + 2^3 = 9$, откуда мощность кольца вычетов:

    $$
    N_{\mathrm{ring}} = 2^{d^2} = 2^9 = 512.
    $$

3. В $9$-битном регистре Каталана работают три согласованных разложения:
    - по занятости и октантам ($1 + 8$): $1$ старший бит собственной занятости центра ($\Phi_{\mathrm{Pauli}} = 256$) и $8$ битовых уровней октантов;
    - по осям и мантиссе ($3 + 6$): $d = 3$ старших бита октантного уровня и $9 - 3 = 6$ младших бит дробной мантиссы ($K_P = 2^6 = 64$);
    - по квадрантам грани ($2 + 7$): $2$ бита квадранта ($4$ четверти) и $7$-битная мантисса внутри четверти $Q_\square = 128$.

## Следствия (где используется)

- [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [11b. Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [15a. Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)
- [17e. Целочисленные знаменатели слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md)
- [18d. Эталон секунды дискретной модели без атома цезия-133 и G](18d-second-without-cesium.md)
- [Бинарная занятость ячейки b(x) ∈ {0, 1}](../definitions/binary-occupancy.md)
- [Постоянная тонкой структуры α_fs (сорт M)](../definitions/fine-structure-constant-m.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)
- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](../diary/2026-12-19-02-catalan-equation-d3.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [03. Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md) | [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md) →
