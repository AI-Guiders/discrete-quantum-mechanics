# Теорема A11: топологическая устойчивость вихрей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `27/187` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Вихрь (сорт M)](../definitions/vortex-m.md)

## Утверждение

Вихревые трубки с ненулевым числом намотки $n_f \in \mathbb{Z}$ топологически устойчивы и не могут «размазываться» непрерывной деформацией ($A_{11}$).

## Доказательство (`Machine`): [Машинное доказательство A11 (HolonomyMaxwell.lean)](../proofs/12b-a11-vortex-stability-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `shared_edge_charge_conservation`

## Доказательство (`Text`): [Текстовое доказательство топологической устойчивости вихрей A11](../proofs/12b-a11-vortex-stability-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Дискретность числа намотки:** по [12a](../claims/12a-a10-flux-quantization.md) плакетный поток связности $A_e \in (-256, +256]$ принимает только квантованные значения:
    
    $$
    B_f = (d_1 A)_f = 512\,n_f, \qquad n_f = -(d_1 k)_f \in \mathbb{Z}.
    $$
    
    Поскольку $\mathbb{Z}$ дискретно, при любом возмущении фаз $\varphi(x)$, не выводящем разности фаз $(d_0\varphi)_e$ за границы интервала ветви $(-256, +256]$, целые частные $k_e$ не меняются, и число намотки $n_f$ сохраняется тождественно. «Размазывание» вихря на дробные значения $n_f \notin \mathbb{Z}$ невозможно по определению.

2.  **Неразрывность вихревых трубок ($\operatorname{div}_{\mathrm{cube}} n_f \equiv 0$):** для любого элементарного $3$-клеточного объёма $V$ (куба или оболочки $O_2(3)$) из [12a](../claims/12a-a10-flux-quantization.md) следует $(d_2 B)_V = 512\sum_{f \in \partial V} n_f = 0$, то есть суммарное число намотки через границу любого $3$-объёма равно нулю:
    
    $$
    \sum_{f \in \partial V} n_f = 0.
    $$
    
    Суммируя это равенство по произвольному связному $3$-комплексу $\Omega$, получаем баланс потока на его границе $\partial\Omega$: вихревая трубка ($n_f \ne 0$) не может оборваться внутри решётки — она либо замыкается в петлю, либо выходит на границу $\partial\Omega$.

3.  **Дискретный перенос при скачке ветви:** изменение $n_f$ возможно только при пересечении фазой разреза $\pm 256$ на некотором ребре $e$, когда $k_e \mapsto k_e \pm 1$. Это одновременно меняет $n_f$ на $\mp 1$ на всех плакетах звезды ребра $e$, сдвигая или пересоединяя вихревую трубку целиком с сохранением суммарного топологического инварианта.

## Следствия

- [Основное состояние занятой ячейки (n_E = 0 при b = 1 и |n| = 1)](floor0-occupied-cell-ground-state.md)
- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](../diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
