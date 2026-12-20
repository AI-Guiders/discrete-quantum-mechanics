# Вывод квадратуры Верле с треугольным ядром, периода 1024 и тетраэдрального действия

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Квадратура с треугольным ядром Грина, парабола Верле с периодом 1024 и тетраэдральное действие](../claims/verlet-parabola-period-1024-and-action.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/LagrangianHamiltonian.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/LagrangianHamiltonian.lean)

1.  Суммирование скорости $v_+(\tau) = \sum_{s=0}^{\tau} \Phi_{\mathrm{field}}^{(s)}$ по $\tau = 0\dots t-1$ и перестановка порядка суммирования даёт треугольное ядро $(t - \tau)\,\Phi_{\mathrm{field}}^{(\tau)}$.
2.  При постоянном $\Phi_0$ имеем $\sum_{\tau=0}^{t-1}(t-\tau) = \frac{t(t+1)}{2}$, суммирование по $t$ даёт тетраэдральное число $\frac{t(t+1)(t+2)}{6}$, а делимость $512 \mid \frac{t(t+1)}{2}$ эквивалентна $1024 \mid t(t+1)$ — наименьшее положительное решение $t = 1023$ (первый возврат фазы) и $t = 1024$ (полный возврат пары состояний).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
