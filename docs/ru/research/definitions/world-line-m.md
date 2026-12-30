# Мировая линия (сорт M)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файлы:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Сущность:** [Мировая линия](../entities/world-line.md)
    - **Парный сорт (T):** [Мировая линия (сорт T)](world-line-t.md)

## Предпосылки

- [Световой конус (сорт M)](light-cone-m.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)

**Мировая линия в сорте $\mathcal{M}$** — дискретная последовательность состояний конфигурации или локализованного носителя заряда во времени $t \in \mathbb{Z}$, каузально ограниченная [световым конусом ($\mathcal{M}$)](light-cone-m.md):

1.  **Глобальная орбита:** последовательность конфигураций, порождённая оператором эволюции $g$ ([оператор $g$](../operators/evolution-law-g.md)):
    
    $$
    \mathcal{O}(\Psi^0) = \bigl\{\, \Psi^t = g^t(\Psi^0) \;\big|\; t \in \mathbb{Z} \,\bigr\}.
    $$

2.  **Локализованная мировая трубка:** траектория носителя топологического заряда $n_f(x, t) \ne 0$ на плакетах решётки $\Lambda_{\mathrm{FCC}}$, шаг центра которой за такт удовлетворяет $d_{\mathrm{FCC}}(x_{t+1}, x_t) \le 1$.

Проекция в сорт макроприбора: [Мировая линия (сорт $\mathcal{T}$)](world-line-t.md).

## Следствия

- [Сохранение информации, периодичность и возврат Пуанкаре](../claims/13-bijection-and-poincare-recurrence.md)
- [Осевая (временная) бесконечность (T -> inf)](axial-infinity-t.md)
- [Мировая линия (сорт T)](world-line-t.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
