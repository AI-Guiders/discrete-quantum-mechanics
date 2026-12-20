# Квадратура с треугольным ядром Грина, парабола Верле с периодом 1024 и тетраэдральное действие

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `178/190` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)](../operators/verlet-lagrangian-hamiltonian-operators.md)

Для двухтактовой схемы Верле на кольце $\mathbb{Z}/512\mathbb{Z}$ при старте из состояния покоя:


1.  фаза на такте $t$ выражается замкнутой квадратурой с треугольным ядром Грина:


$$
\varphi^{(t)}(\mathbf{x}) = \left(\varphi^{(0)}(\mathbf{x}) + \sum_{\tau=0}^{t-1}(t - \tau)\,\Phi_{\mathrm{field}}^{(\tau)}(\mathbf{x})\right) \bmod 512;
$$


2.  при постоянном нечётном импульсе ворот $\Phi_0$ траектория сворачивается в параболу $\varphi(t) = \bigl(\varphi(0) + \frac{t(t+1)}{2}\Phi_0\bigr) \bmod 512$ с сохранением гамильтониана $T(t) + U(t) = 0$, первым возвратом фазы на такте $1023$ и полным двухтактовым периодом состояния $T_{\mathrm{spinor}} = 2 N_{\mathrm{ring}}(3) = 1024$, а интеграл действия пропорционален тетраэдральному числу $\frac{t(t+1)(t+2)}{6}$.

## Доказательство (`Machine`): [Формальная верификация параболы Верле, периода 1024 и тетраэдрального действия в Lean 4](../proofs/verlet-parabola-period-1024-and-action-lean4.md)

*Lean 4:* [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean) · `parabola_doubled_hamiltonian_zero_all_t, tetrahedral_action_sum_exact`

## Доказательство (`Text`): [Вывод квадратуры Верле с треугольным ядром, периода 1024 и тетраэдрального действия](../proofs/verlet-parabola-period-1024-and-action-text.md)

*Lean 4:* [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean)

1.  Суммирование скорости $v_+(\tau) = \sum_{s=0}^{\tau} \Phi_{\mathrm{field}}^{(s)}$ по $\tau = 0\dots t-1$ и перестановка порядка суммирования даёт треугольное ядро $(t - \tau)\,\Phi_{\mathrm{field}}^{(\tau)}$.
2.  При постоянном $\Phi_0$ имеем $\sum_{\tau=0}^{t-1}(t-\tau) = \frac{t(t+1)}{2}$, суммирование по $t$ даёт тетраэдральное число $\frac{t(t+1)(t+2)}{6}$, а делимость $512 \mid \frac{t(t+1)}{2}$ эквивалентна $1024 \mid t(t+1)$ — наименьшее положительное решение $t = 1023$ (первый возврат фазы) и $t = 1024$ (полный возврат пары состояний).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
