# Голономия (сорт M)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `electrodynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Голономия](../entities/holonomy.md)
    - **Paired sort (T):** [Голономия (сорт T)](holonomy-t.md)

## Prerequisites

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](cuboctahedron-o2-3.md)
- [Калибровочная связность (сорт M)](gauge-connection-m.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

**Голономия в сорте $\mathcal{M}$** — локальная калибровочно-инвариантная характеристика фазового набега на решётке $\Lambda_{\mathrm{FCC}}$, выступающая в двух согласованных формах:


1.  **Голономия координационной звезды $\zeta(x)$:** для комплексного поля узла $z(x) = \mu(x)e^{i\varphi(x)}$ и $12$-вершинной оболочки $O_2(3)$ ([определение](cuboctahedron-o2-3.md "")):
   
       $$
       \zeta(x) = \sum_{y \in N(x)} z(y)\,z^*(x) = \zeta_{\mathrm{real}}(x) + i\,\zeta_{\mathrm{imag}}(x),
       $$
   
       где чётный дефицит $\delta\zeta_{\mathrm{real}}(x) = |N|\,\mu^2(x) - \zeta_{\mathrm{real}}(x) \ge 0$ задаёт угловую частоту фазы, а нечётная часть $\zeta_{\mathrm{imag}}(x)$ — дивергенцию антисимметричного рёберного потока $J(x \to y)$.
2.  **Плакетная голономия (магнитный поток) $B_f$:** кограница связности $A_e$ ([определение](gauge-connection-m.md "")) вдоль границы $\partial f$ ориентированной грани $f \in 8\triangle \cup 6\square$:
   
       $$
       B_f := (d_1 A)_f = \sum_{e \in \partial f} A_e = 512\,n_f.
       $$


Проекция в сорт макроприбора: [Голономия (сорт $\mathcal{T}$)](holonomy-t.md "").

## Dependents

- [Дискретный закон Фарадея на гранях решётки](../claims/12e-discrete-faraday-law.md)
- [Голономия (сорт T)](holonomy-t.md)
- [Вихрь (сорт M)](vortex-m.md)

*[FCC]: Face-Centered Cubic lattice
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
