# Световой конус (сорт T)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `quantum-dynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Световой конус](../entities/light-cone.md)
    - **Paired sort (M):** [Световой конус (сорт M)](light-cone-m.md)
    - **Wikidata / References:** [световой конус (`Q1137903`)](https://www.wikidata.org/wiki/Q1137903) · [MathWorld](https://mathworld.wolfram.com/LightCone.html) · [nLab](<https://ncatlab.org/nlab/show/light cone>)

## Prerequisites

- [Световой конус (сорт M)](light-cone-m.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](two-sorted-maltsev-model.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

**Световой конус в сорте $\mathcal{T}$** — гиперповерхность и область причинного влияния события $(\mathbf{x}_0, t_0)$ в пространстве-времени макроприбора с предельной скоростью света $c_0 = \Delta x / \Delta t$:


$$
\mathcal{C}^\pm_{\mathcal{T}}(\mathbf{x}_0, t_0) = \bigl\{\, (\mathbf{x}, t) \in \mathcal{T} \;\big|\; \pm(t - t_0) \ge 0,\;\; \|\mathbf{x} - \mathbf{x}_0\|_2 \le c_0\,|t - t_0| \,\bigr\},
$$


с квадратом интервала $\mathrm{d}s^2 = c_0^2\,\mathrm{d}t^2 - \|\mathrm{d}\mathbf{x}\|^2$: светоподобная граница ($\mathrm{d}s^2 = 0$), внутренность конуса ($\mathrm{d}s^2 > 0$) и внешняя область ($\mathrm{d}s^2 < 0$).


Прообраз в дискретном сорте $\mathcal{M}$: [Световой конус (сорт $\mathcal{M}$)](light-cone-m.md "") при проекции $\pi_{\mathcal{M}\to\mathcal{T}}$.

## Dependents

- [Мировая линия (сорт T)](world-line-t.md)
- [Специальная теория относительности (СТО)](../theories/special-relativity.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
