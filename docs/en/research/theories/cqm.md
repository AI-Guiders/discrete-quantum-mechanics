# Continuous Quantum Mechanics (CQM): эффективная предельная теория

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `model-theory` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`

## Prerequisites

- [Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](../claims/19b-ginzburg-landau-and-nlse.md)
- [Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u](../claims/lattice-tunneling-arccosh.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](../claims/threshold-born-rule.md)
- [Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)
- [Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa](../claims/25b-tsirelson-bound-2sqrt2-from-kappa.md)

В стандарте Open Science Network (OSN) непрерывная квантовая механика (НКМ / CQM) оформлена как континуальная эффективная теория (`CarrierType: Continuum`, сорт $\mathcal{T}$), являющаяся асимптотическим пределом [единой дискретной теории (DQM)](dqm.md) на области применимости, заданной тройкой Хоара $\{P_{\mathrm{CQM}}\}\,\mathrm{CQM}\,\{Q_{\mathrm{CQM}}\}$ ([25a](../claims/25a-cqm-applicability-hoare-triple.md)):

- **Предусловие $P_{\mathrm{CQM}}$:** длинноволновый режим $\chi = (\Delta x/\lambda)^2 \ll 1$, надпороговые импульсы $|\Phi| \ge 41$, плотность ниже потолка $\rho_q \ll 4096$ и макроскопическое осреднение $\mathcal{B}_N$ ($N \gg 1$).
- **Постусловие $Q_{\mathrm{CQM}}$:** линейное уравнение Шрёдингера / Гинзбурга–Ландау ([19b](../claims/19b-ginzburg-landau-and-nlse.md)), квадратичное правило Борна ([пороговое правило](../claims/threshold-born-rule.md)), туннелирование ВКБ ([решёточное туннелирование](../claims/lattice-tunneling-arccosh.md)) и предел Цирельсона $2\sqrt{2}$ ([25b](../claims/25b-tsirelson-bound-2sqrt2-from-kappa.md)).

## Dependents

- [Метод функционала плотности (DFT Кон–Шэма)](kohn-sham-dft.md)
- [Теория возмущений (квантовая механика)](perturbation-theory.md)
- [Квантовая теория поля и Стандартная модель (КТП / QFT)](quantum-field-theory.md)
- [Квантовая механика](quantum-mechanics.md)

*[CQM]: Continuous Quantum Mechanics
*[DFT]: Density Functional Theory
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
