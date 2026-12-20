# Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `quantum-dynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `C x C -> Z^{Lambda_FCC}`
    - **Файлы:** [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean) · [`lean/MtCarrier/PolarVerletParabola.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PolarVerletParabola.lean)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)
- [Оператор шага эволюции g : C -> C](evolution-law-g.md)

Вдоль траекторий глобального оператора эволюции $g$ ([оператор $g$](evolution-law-g.md "")) локальная динамика фазы и распределение энергии на $13$-узловой звезде $\mathcal{C}_{13} = \{0\} \cup O_2(3)$ решётки $\Lambda_{\mathrm{FCC}}$ задаются тройкой связанных целочисленных операторов (`verletStepOp`, `fieldLagrangianDensityOp`, `fieldHamiltonianDensityOp`).


## Определение операторов

1.  **Симплектический оператор перехода Верле ([10](../claims/10-symplectic-verlet-a13.md "")):**
   
       $$
       \mathcal{V}(\varphi_{t-1}, \varphi_t; F_t) := 2\varphi_t - \varphi_{t-1} + F_t, \qquad
       (D_t^2 \varphi)_t = \varphi_{t+1} - 2\varphi_t + \varphi_{t-1} = F_t,
       $$
   
       сохраняющий ориентированный фазовый объём ($\det = 1$) и точно обратимый перестановкой $(\varphi_{t-1}, \varphi_t) \leftrightarrow (\varphi_{t+1}, \varphi_t)$.
2.  **Кинетический и градиентно-потенциальный операторы ячейки:** при амплитудной массе $M(x)$, текущем и предыдущем фазовых полях $P(x), Q(x)$ и чётной голономии звезды $\mathcal{Z}_{\mathrm{real}}^{O_2}(x)$:
   
       $$
       \mathcal{T}_{\mathrm{time}}(x) := M(x)^2 \Bigl(128 - C\bigl((P(x) - Q(x)) \bmod 512\bigr)\Bigr) \ge 0,
       $$
   
       $$
       \mathcal{U}_{\mathrm{grad}}(x) := 128\,M(x)\,\Sigma_\mu(x) - \mathcal{Z}_{\mathrm{real}}^{O_2}(x) \ge 0.
       $$
3.  **Плотности полевого Лагранжиана и Гамильтониана:**
   
       $$
       \mathcal{L}_{\mathrm{world}}(x) := \mathcal{T}_{\mathrm{time}}(x) - \mathcal{U}_{\mathrm{grad}}(x), \qquad
       \mathcal{H}_{\mathrm{world}}(x) := \mathcal{T}_{\mathrm{time}}(x) + \mathcal{U}_{\mathrm{grad}}(x).
       $$


В сорте макроприбора $\mathcal{T}$ ([двусортная модель](../definitions/two-sorted-maltsev-model.md "")) операторы $(\mathcal{L}_{\mathrm{world}}, \mathcal{H}_{\mathrm{world}})$ переходят в непрерывные полевые плотности Лагранжиана и Гамильтониана.

## Следствия

- [Квадратура с треугольным ядром Грина, парабола Верле с периодом 1024 и тетраэдральное действие](../claims/verlet-parabola-period-1024-and-action.md)
- [Полевые плотности Лагранжиана и Гамильтониана на решётке FCC](../claims/world-field-lagrangian-hamiltonian.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
