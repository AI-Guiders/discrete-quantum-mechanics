# Теорема A4: спинорная когерентность U(1) x SU(2)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `19/166` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)

## Утверждение

Эволюция одним $9$-битным словом $\Phi \in \mathbb{Z}_{512}$ сохраняет пропорцию амплитуд и разность фаз между компонентами [спинора](../definitions/spinor-m.md "") ($A_4$).

## Доказательство (`Machine`): [Машинное доказательство спинорной когерентности A4 в Lean 4 (PolarVerletParabola.lean)](../proofs/09c-a4-spinor-coherence-lean4.md)

*Lean 4:* [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean) · `a4_spinor_coherence_from_single_9bit_word`

## Доказательство (`Text`): [Текстовое доказательство спинорной когерентности A4](../proofs/09c-a4-spinor-coherence-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  В [09b](../claims/09b-a3-unitarity.md "") обе компоненты полярного регистра сдвигаются одним и тем же элементом $\Phi \in \mathbb{Z}_{512}$, что даёт:
   
       $$
       \mu_0' \mu_1 = \mu_1' \mu_0, \qquad \varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}.
       $$
2.  Обратно, в $\mathbb{Z}^4$ при $\mu_c, \mu_c' \ge 1$ система из [09b](../claims/09b-a3-unitarity.md "") и этих двух равенств однозначно фиксирует полярный шаг без амплитудного дрейфа ($\mu_0'=\mu_0,\ \mu_1'=\mu_1,\ \Delta\varphi_0 \equiv \Delta\varphi_1 \equiv \Phi \pmod{512}$).

## Доказательство (`Computational`): [CE-M-05: проверка опыта Штерна–Герлаха и двойного накрытия SU(2)](../proofs/stern-gerlach-su2-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*План эксперимента:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Параметры:* сид `VACUUM_BOIL` · параметры `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены двухканальное расщепление $\pm p_{\mathrm{floor}}(K)$ ($p_{\mathrm{floor}}(K)\,h_L(K) = s_0$) и спинорное двойное накрытие: $|\psi(2\pi) + \psi| < 10^{-7}$, $|\psi(4\pi) - \psi| < 2 \times 10^{-7}$ (`PASS`).

## Следствия

- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [Энергия Ферми и давление вырождения в длинноволновом пределе сорта T](fermi-energy-and-degeneracy-pressure.md)
- [Основное состояние занятой ячейки (n_E = 0 при b = 1 и |n| = 1)](floor0-occupied-cell-ground-state.md)
- [Алгебра Клиффорда–Паули на полярной ячейке](pauli-clifford-algebra-polar-cell.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
