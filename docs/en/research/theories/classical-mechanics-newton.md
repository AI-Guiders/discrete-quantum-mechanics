# Классическая (ньютоновская) механика

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `quantum-dynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [классическая механика (`Q11397`)](https://www.wikidata.org/wiki/Q11397) · [ProofWiki](https://proofwiki.org/wiki/Definition:Classical_Mechanics) · [nLab](<https://ncatlab.org/nlab/show/classical mechanics>)
    - **Precondition `{P}`:** Макроосреднение B_N (N >> 1), скорости v << c, амплитуды ниже потолка rho_q << 4096 и малые сдвиги в коридоре Гука (< 41)
    - **Postcondition `{Q}`:** Законы динамики Ньютона, сохранение энергии, импульса, углового момента (теорема Нётер) и линейная упругость Гука

## Prerequisites

- [Закон сохранения энергии](../claims/21a-conservation-of-energy.md)
- [Закон сохранения импульса](../claims/21b-conservation-of-momentum.md)
- [Закон сохранения момента импульса](../claims/21c-conservation-of-angular-momentum.md)
- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](../claims/21d-discrete-noether-theorem.md)
- [Бездиссипативный коридор Гука ниже порога 41](../claims/hooke-lossless-corridor-41.md)
- [Полевые плотности Лагранжиана и Гамильтониана на решётке FCC](../claims/world-field-lagrangian-hamiltonian.md)

Классическая ньютоновская механика (включая аналитическую механику Лагранжа–Гамильтона и линейную упругость Гука) является низкоскоростным макроскопическим пределом [DQM](dqm.md "") в сорте $\mathcal{T}$:


-  **Где работает:** законы сохранения энергии ($21a$), импульса ($21b$), углового момента ($21c$), дискретная теорема Нётер ($21d$), полевые плотности Лагранжиана/Гамильтониана и линейный коридор упругости Гука ($0 \le d\varphi < 41$).
-  **Где ломается (границы $\mathcal{M}$):** при релятивистских скоростях $v \to c$, в неупругом и пост-пиковом режимах упругости ($d\varphi \ge 41$ до предела Паули $256$) и в квантовом подпороговом/интерференционном секторе.

*[DQM]: Discrete Quantum Mechanics
*[FCC]: Face-Centered Cubic lattice
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
