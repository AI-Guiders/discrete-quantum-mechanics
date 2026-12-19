# Калибровочная связность (сорт T)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `electrodynamics` · **Сорт:** `T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сущность:** [Калибровочная связность](../entities/gauge-connection.md)
    - **Парный сорт (M):** [Калибровочная связность (сорт M)](gauge-connection-m.md)
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Калибровочная связность (сорт M)](gauge-connection-m.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

**Калибровочная связность в сорте $\mathcal{T}$** — $1$-форма (калибровочный $4$-потенциал) $A_\mu(x)$ в $\mathrm{U}(1)$-калибровочной теории, задающая правило параллельного переноса фазы при локальном преобразовании $A_\mu \mapsto A_\mu + \partial_\mu \chi$.

Является макрообразом рёберной $1$-коцепи $A_e$ при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ с оператором усреднения $\mathcal{B}_N$: временная разность $-\Delta_t A_e$ даёт электрическое поле $\mathbf{E}$, а внешняя производная $\mathrm{d}A$ — магнитное поле $\mathbf{B} = \nabla \times \mathbf{A}$.

Прообраз в дискретном сорте $\mathcal{M}$: [Калибровочная связность (сорт $\mathcal{M}$)](gauge-connection-m.md).

## Следствия (где используется)

- [Голономия (сорт T)](holonomy-t.md)
