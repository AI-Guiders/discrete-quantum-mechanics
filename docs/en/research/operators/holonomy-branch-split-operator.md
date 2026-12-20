# Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)

!!! info "OKF / OSN Passport"
    - **Type:** `Operator` (`Operator`) · **Domain:** `electrodynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Signature:** `Z -> Z x (-256, 256]`
    - **Files:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Prerequisites

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](coboundary-operators.md)

**Оператор евклидова расщепления голономии** $\mathcal{Q}_{512} : \mathbb{Z} \to \mathbb{Z} \times (-256, +256]$ сопоставляет целочисленной когранице фазы $\delta_e = (d_0 \varphi)_e = \varphi(y) - \varphi(x)$ ([оператор $d_0$](coboundary-operators.md)) на ориентированном ребре $e = (x \to y)$ единственную пару $(k_e, A_e)$ сдвинутого деления на период кольца $N_{\mathrm{ring}} = 512$ ([04a](../claims/04a-z512-phase-ring.md)):

$$
\delta_e = 512\,k_e + A_e, \qquad
k_e = \left\lfloor \frac{\delta_e + 255}{512} \right\rfloor \in \mathbb{Z}, \qquad
A_e = \delta_e - 512\,k_e \in (-256, +256].
$$

## Два сопряжённых физических канала

1.  **Волновой остаток $A_e$ (`edgeConnection`):** кратчайшая ориентированная дуга на циферблате $\mathbb{Z}/512\mathbb{Z}$, инвариантная относительно калибровочного сдвига $\varphi \mapsto \varphi + c$ и антисимметричная при обращении ребра ($A_{-e} = -A_e$ при $|A_e| < 256$).
2.  **Частное переноса ветви $k_e$ (`branchQuotient`):** целочисленный счётчик пересечений полуоборота Паули $|A_e| = 256$ ($k_e \in \{-1, 0, +1\}$ для однооборотных разностей $\delta_e \in (-512, 512)$), кограница которого на плакете $(d_1 A)_f = -512\,(d_1 k)_f = 512\,n_f$ задаёт неделимые топологические кванты магнитного потока и заряда.

## Dependents

- [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
- [Двудольный перенос голономии между квадратными и треугольными гранями кубооктаэдра O_2(3) и точный потолок |Q_top| <= 6](../claims/cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6.md)
- [Корпускулярно-волновой дуализм из сдвинутого деления на 512](../claims/wave-particle-duality-quotient-remainder.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
