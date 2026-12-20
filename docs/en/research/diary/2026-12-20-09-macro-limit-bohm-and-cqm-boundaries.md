# 2026-12-20: Макропредел, законы сохранения и границы применимости CQM

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

## Prerequisites

- [Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](../claims/19-bohm-pressure-lemma.md)
- [Гидродинамический предел Навье–Стокса в сорте T](../claims/navier-stokes-hydrodynamic-limit.md)
- [Снятие вихревой сингулярности на решётке O_2(3)](../claims/vortex-singularity-regularization.md)
- [Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u](../claims/lattice-tunneling-arccosh.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](../claims/threshold-born-rule.md)
- [Дискретная теорема Нётер на решётке O_2(3) x Z_512](../claims/21d-discrete-noether-theorem.md)
- [Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)

Переход $\mathcal{M} \to \mathcal{T}$ потребовал аккуратного отделения микродинамики от континуальных уравнений. В длинноволновом режиме ($\chi = (\Delta x/\lambda)^2 \ll 1$) квантовое давление Бома подавляется как $O(\eta\chi)$ ([19](../claims/19-bohm-pressure-lemma.md "")), выводя уравнения Навье–Стокса и Гинзбурга–Ландау с эффективной вязкостью $\nu_{\mathrm{CA}}$ от неинъективного осреднения $\mathcal{B}_N$ ([предел Навье–Стокса](../claims/navier-stokes-hydrodynamic-limit.md ""), [снятие сингулярности](../claims/vortex-singularity-regularization.md ""), [19b](../claims/19b-ginzburg-landau-and-nlse.md "")). А при сжатии вихря к шагу решётки четыре барьера сорта $\mathcal{M}$ останавливают раздувание скорости $|v| \to \infty$.


Здесь же закрылся давний концептуальный узел с непрерывной квантовой механикой (CQM): вместо спора интерпретаций в духе «дискретное против непрерывного» CQM была оформлена как отдельная предельная теория со своей тройкой Хоара $\{P_{\mathrm{CQM}}\}\,\mathrm{CQM}\,\{Q_{\mathrm{CQM}}\}$ ([25a](../claims/25a-cqm-applicability-hoare-triple.md "")), а параллельно в граф вошли явные законы сохранения энергии, импульса, момента, дискретная теорема Нётер и второе/третье начала термодинамики ([21a](../claims/21a-conservation-of-energy.md "")–[21e](../claims/21e-second-and-third-laws-of-thermodynamics.md "")).

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
