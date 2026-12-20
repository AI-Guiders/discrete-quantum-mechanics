# Голономия (сорт T)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `electrodynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Голономия](../entities/holonomy.md)
    - **Paired sort (M):** [Голономия (сорт M)](holonomy-m.md)
    - **Wikidata / References:** [голономия (`Q907926`)](https://www.wikidata.org/wiki/Q907926) · [MathWorld](https://mathworld.wolfram.com/Holonomy.html) · [ProofWiki](https://proofwiki.org/wiki/Definition:Holonomy) · [nLab](https://ncatlab.org/nlab/show/holonomy)

## Prerequisites

- [Голономия (сорт M)](holonomy-m.md)
- [Калибровочная связность (сорт T)](gauge-connection-t.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

**Голономия в сорте $\mathcal{T}$** — элемент калибровочной группы (или фазовый набег), возникающий при параллельном переносе состояния вдоль замкнутого контура $\gamma = \partial\Sigma$:


$$
\Phi_B(\Sigma) = \oint_{\partial\Sigma} \mathbf{A}\cdot d\mathbf{l} = \iint_\Sigma \mathbf{B}\cdot d\mathbf{S},
$$


а соответствующий фазовый фактор $e^{i\Phi_B/\Phi_0}$ воспроизводит калибровочно-инвариантный эффект Ааронова — Бома.


Прообраз в дискретном сорте $\mathcal{M}$: [Голономия (сорт $\mathcal{M}$)](holonomy-m.md "") при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
