# Мировая линия (траектория)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [Мировая линия (`Q856292`)](https://www.wikidata.org/wiki/Q856292)

## Предпосылки (сгенерировано из `depends_on`)

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Световой конус](light-cone.md)
- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)

**Мировая линия** — кривая или последовательность событий в пространстве-времени, описывающая историю положения и состояния физического объекта во времени; для всякой каузальной системы мировая линия в каждой точке лежит внутри [светового конуса](light-cone.md).

В двусортной модели $\langle \mathcal{M}, \mathcal{T} \rangle$ ([определение](two-sorted-maltsev-model.md)) это понятие представляется в обоих сортах:

## 1. В дискретном сорте $\mathcal{M}$

1. **Глобальная траектория (орбита):** последовательность конфигураций, порождённая оператором эволюции $g$ ([оператор $g$](../operators/evolution-law-g.md)):

    $$
    \mathcal{O}(\Psi^0) = \bigl\{\, \Psi^t = g^t(\Psi^0) \;\big|\; t \in \mathbb{Z} \,\bigr\}.
    $$

2. **Локализованная мировая трубка:** траектория носителя топологического заряда $n_f(x, t) \ne 0$ на плакетах решётки $\Lambda_{\mathrm{FCC}}$, шаг центра которой за такт не превосходит $1$ ребро $O_2(3)$ ($d_{\mathrm{FCC}}(x_{t+1}, x_t) \le 1$).

## 2. В сорте макроприбора $\mathcal{T}$

При применении оператора макроизмерения $\mathcal{B}_N$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)) дискретная мировая трубка переходит в гладкую параметризованную кривую $\mathbf{x}(t)$ со скоростью $\|\dot{\mathbf{x}}(t)\|_2 \le c_0$ и интервалом $\mathrm{d}s^2 \ge 0$.

## Следствия (где используется)

- [13. Сохранение информации, периодичность и возврат Пуанкаре](../claims/13-bijection-and-poincare-recurrence.md)
