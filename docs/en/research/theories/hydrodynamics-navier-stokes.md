# Гидродинамика (уравнения Навье–Стокса и Эйлера)

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `quantum-dynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [гидроаэродинамика (`Q216320`)](https://www.wikidata.org/wiki/Q216320) · [ProofWiki](https://proofwiki.org/wiki/Definition:Fluid_Dynamics)
    - **Precondition `{P}`:** Длинноволновый режим chi = (dx / lambda)^2 << 1, макроскопическое осреднение B_N (N >> 1), отсутствие вихревого сжатия до шага решетки
    - **Postcondition `{Q}`:** Классические уравнения Эйлера и Навье–Стокса с эффективной вязкостью nu_CA и локальным балансом импульса

## Prerequisites

- [Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](../claims/19-bohm-pressure-lemma.md)
- [Гидродинамический предел Навье–Стокса в сорте T](../claims/navier-stokes-hydrodynamic-limit.md)
- [Снятие вихревой сингулярности на решётке O_2(3)](../claims/vortex-singularity-regularization.md)
- [Закон сохранения импульса](../claims/21b-conservation-of-momentum.md)

Классическая гидродинамика Навье–Стокса является длинноволновым пределом [DQM](dqm.md "") в сорте $\mathcal{T}$, когда квантовое давление Бома подавлено как $O(\eta\chi)$:


-  **Где работает:** при $\chi = (\Delta x/\lambda)^2 \ll 1$ ведущим описанием становятся уравнения Эйлера / Навье–Стокса с эффективной вязкостью $\nu_{\mathrm{CA}}$ от неинъективного осреднения $\mathcal{B}_N$.
-  **Где ломается (границы $\mathcal{M}$):** при сжатии вихря к шагу решётки ($\chi \to 1$) асимптотика нарушается, и четыре барьера сорта $\mathcal{M}$ останавливают сингулярность $|\mathbf{v}| \to \infty$ на радиусе $R_{\min} \ge \Delta x$.

*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
