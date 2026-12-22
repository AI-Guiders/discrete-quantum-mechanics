# Теорема A7: потолок плотности четверть-диска rho_q <= 4096

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `21/187` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)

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

## Следствия

- [Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](16-zigzag-mass-mechanism.md)
- [Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](20-incompressible-traceless-wave-lemma.md)
- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [Киральный фазовый храповик целочисленного округления и контраст просветления барьера (25, 587, 833)](chiral-floor-phase-ratchet-and-plaquette-accumulator.md)
- [Происхождение континуального анализа из биномиального окна прибора (11.13A)](continuum-emergence-from-z.md)
- [11.13B: континуальные сингулярности и критерии при конечном шаге dh > 0](continuum-open-problems-as-artifacts.md)
- [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](nonsingular-pauli-black-hole-core.md)
- [Алгебра Клиффорда–Паули на полярной ячейке](pauli-clifford-algebra-polar-cell.md)
- [Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z](rotator-electrical-load-line-and-graetz-rectifier.md)
- [Снятие вихревой сингулярности на решётке O_2(3)](vortex-singularity-regularization.md)
- [Полупорог плотности Паули P_Pauli(3) = 2048](../definitions/pauli-density-threshold.md)
- [Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)](../next-steps/24a-hydrogen-bond-and-life-windows.md)
- [Оболочечные зарядовые замыкания сверхпроводников и сплавов](../next-steps/superconductor-stoichiometric-shells.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
