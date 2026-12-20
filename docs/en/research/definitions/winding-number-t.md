# Число намотки (сорт T)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `electrodynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Число намотки](../entities/winding-number.md)
    - **Paired sort (M):** [Число намотки (сорт M)](winding-number-m.md)
    - **Wikidata / References:** [Порядок точки относительно кривой (`Q576728`)](https://www.wikidata.org/wiki/Q576728) · [nLab](<https://ncatlab.org/nlab/show/winding number>)

## Prerequisites

- [Число намотки (сорт M)](winding-number-m.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

**Число намотки в сорте $\mathcal{T}$** — целочисленный топологический инвариант $n \in \mathbb{Z}$, равный степени гладкого отображения замкнутого контура в фазовую окружность $\gamma : S^1 \to S^1$:


$$
n = \frac{1}{2\pi} \oint_{\gamma} d(\arg z) \in \mathbb{Z}.
$$


В макроописании интерпретируется как квантованный топологический (в частности, электрический) заряд $Q = n\,e_0$, охваченный контуром $\gamma$.


Прообраз в дискретном сорте $\mathcal{M}$: [Число намотки (сорт $\mathcal{M}$)](winding-number-m.md "").

## Dependents

- [Вихрь (сорт T)](vortex-t.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
