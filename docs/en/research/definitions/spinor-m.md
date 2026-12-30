# Спинор (сорт M)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Entity:** [Спинор](../entities/spinor.md)
    - **Paired sort (T):** [Спинор (сорт T)](spinor-t.md)

## Prerequisites

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)

**Спинор в сорте $\mathcal{M}$** — элемент локального состояния ячейки на $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)), задаваемый парой полярных дорожек:

$$
\psi_{\mathcal{M}} = \bigl((\mu_0, \varphi_0),\; (\mu_1, \varphi_1)\bigr), \qquad \mu_0, \mu_1 \in \mathbb{Z}_{\ge 1}, \quad \varphi_0, \varphi_1 \in \mathbb{Z}_{512},
$$

где полуоборот $\Phi_{\mathrm{Pauli}} = 256$ тиков соответствует инволюции знака ($-1$), а в кольцевых декартовых дорожках $u, v \in \mathbb{Z}_{2^b}$ инвариантом поворота служит кольцевой квадрат $q(z) := (u^2 + v^2) \bmod 2^b$.

Проекция в сорт макроприбора: [Спинор (сорт $\mathcal{T}$)](spinor-t.md).

## Dependents

- [Теорема A4: спинорная когерентность U(1) x SU(2)](../claims/09c-a4-spinor-coherence.md)
- [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](../claims/16a-floor0-energy-ladder-ne.md)
- [Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](../claims/17b-electron-rotor-1-1-4-7.md)
- [Кольцевой квадрат q: функция класса и границы инвариантности](../claims/q-ring-square-class-function.md)
- [Спинор (сорт T)](spinor-t.md)
- [Электрон](../entities/electron.md)
- [Спинорный оператор поворота U(θ)](../operators/spinor-rotation-operator.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
