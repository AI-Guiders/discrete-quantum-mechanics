# Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Corollary`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `7/202` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)

## Утверждение

Локальный 9-битный фазовый регистр ячейки образует циклическую аддитивную группу фазовых сдвигов $\mathbb{Z}/512\mathbb{Z}$ мощности

$$
N_{\mathrm{ring}} = 512.
$$

## Доказательство (`Machine`): [Формальное доказательство канонических констант Z_512 в Lean 4](../proofs/04a-z512-phase-ring-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `canonical_d3_constants`

## Доказательство (`Text`): [Текстовое доказательство мощности фазовой группы N_ring = 512](../proofs/04a-z512-phase-ring-text.md)

*Источник:* [`books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book1-monograph/ru/sections/ch02/s03_derivation_of_d3_z512_and_cuboctahedron.tex)

1.  **Число состояний конечного регистра:** каждая двоичная ячейка имеет разрядность $m = d^2 = 3^2 = 9$ бит ([04d](../claims/04d-cell-register-bitwidth.md)), следовательно, множество всех двоичных слов длины $9$ имеет мощность:
    $$N_{\mathrm{ring}} = 2^m = 2^9 = 512.$$

2.  **Групповая операция:** локальная эволюция переводит состояние $a \in \{0, \dots, 511\}$ в $(a + b) \bmod 512$. Эта операция:
    
    - замкнута на множестве размера $512$, ассоциативна и коммутативна;
    - имеет единицу $0$ и единственный обратный элемент $(-a) \bmod 512$ для каждого $a$.

3.  **Запрет внутреннего умножения:** тем самым фазовое пространство каждой ячейки несёт структуру **циклической аддитивной группы** $(\mathbb{Z}/512\mathbb{Z}, +)$ без введения кольцевого умножения на самом регистре (нелинейность возникает лишь при переносе через пороги `41` и `256`).

## Следствия

- [Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Теорема M_hat = 97: полное число каналов кулоновской силы](15a-coulomb-force-channels-m97.md)
- [Целочисленные знаменатели слабых распадов без фактора pi^3](17e-weak-decay-channels-without-pi3.md)
- [Сбалансированный троичный 4-тритный кодек в коридоре Гейзенберга [-40, +40], бабочка Грея и запорный экран 833](balanced-ternary-4trit-subthreshold-codec-and-shield-833.md)
- [Астрофизические биосигнатуры трёх окон и реперные частоты SETI](chem-biosignatures-seti.md)
- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)
- [Происхождение континуального анализа из биномиального окна прибора (11.13A)](continuum-emergence-from-z.md)
- [Континуальный предел прибора: T-CR и T-CL](continuum-limit-t-cr-t-cl.md)
- [11.13B: континуальные сингулярности и критерии при конечном шаге dh > 0](continuum-open-problems-as-artifacts.md)
- [Двудольный перенос голономии между квадратными и треугольными гранями кубооктаэдра O_2(3) и точный потолок |Q_top| <= 6](cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6.md)
- [Синдромная телепортация на синглете Паули, бескоординатная ФАПЧ и компенсация джиттера каскада](pauli-singlet-syndrome-teleportation-and-pll-jitter-cancellation.md)
- [Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z](rotator-electrical-load-line-and-graetz-rectifier.md)
- [Квадратура с треугольным ядром Грина, парабола Верле с периодом 1024 и тетраэдральное действие](verlet-parabola-period-1024-and-action.md)
- [Корпускулярно-волновой дуализм из сдвинутого деления на 512](wave-particle-duality-quotient-remainder.md)
- [Бинарная занятость ячейки b(x) ∈ {0, 1}](../definitions/binary-occupancy.md)
- [Постоянная тонкой структуры α_fs (сорт M)](../definitions/fine-structure-constant-m.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)](../definitions/natural-coordinates.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)
- [Двухбитный регистр основания на Z_4](../definitions/z4-base-register-and-rumer-octets.md)
- [2026-12-19: Уравнение Каталана 1 + 2^d = d^2 и рождение Z_512](../diary/2026-12-19-02-catalan-equation-d3.md)
- [Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512](../next-steps/22c-gold-197-bezout-lock.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E](../operators/heisenberg-pauli-gate-and-energy-operator.md)
- [Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)](../operators/holonomy-branch-split-operator.md)
- [Оператор расщепления фазового пространства Вейля–Швингера на Z_512 <-> Z_8 x Z_64](../operators/weyl-schwinger-phase-space-operator.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
