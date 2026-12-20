# Калибровочная связность (сорт T)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `electrodynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Калибровочная связность](../entities/gauge-connection.md)
    - **Paired sort (M):** [Калибровочная связность (сорт M)](gauge-connection-m.md)
    - **Wikidata / References:** [векторный потенциал (`Q521126`)](https://www.wikidata.org/wiki/Q521126) · [MathWorld](https://mathworld.wolfram.com/VectorPotential.html)

## Prerequisites

- [Калибровочная связность (сорт M)](gauge-connection-m.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

**Калибровочная связность в сорте $\mathcal{T}$** — $1$-форма (калибровочный $4$-потенциал) $A_\mu(x)$ в $\mathrm{U}(1)$-калибровочной теории, задающая правило параллельного переноса фазы при локальном преобразовании $A_\mu \mapsto A_\mu + \partial_\mu \chi$.


Является макрообразом рёберной $1$-коцепи $A_e$ при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$ с оператором усреднения $\mathcal{B}_N$: временная разность $-\Delta_t A_e$ даёт электрическое поле $\mathbf{E}$, а внешняя производная $\mathrm{d}A$ — магнитное поле $\mathbf{B} = \nabla \times \mathbf{A}$.


Прообраз в дискретном сорте $\mathcal{M}$: [Калибровочная связность (сорт $\mathcal{M}$)](gauge-connection-m.md "").

## Dependents

- [Голономия (сорт T)](holonomy-t.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
