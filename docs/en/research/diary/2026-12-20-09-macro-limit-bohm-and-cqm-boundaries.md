# 2026-12-20: Макропредел, законы сохранения и границы применимости CQM

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Note` (`Observation`) · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [19. Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](../claims/19-bohm-pressure-lemma.md)
- [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](../claims/19a-navier-stokes-and-vortex-regularization.md)
- [19c. Туннелирование на решётке и пороговое происхождение правила Борна](../claims/19c-lattice-tunneling-and-born-rule.md)
- [21d. Дискретная теорема Нётер на решётке O_2(3) x Z_512](../claims/21d-discrete-noether-theorem.md)
- [25a. Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)

Переход $\mathcal{M} \to \mathcal{T}$ потребовал аккуратного отделения микродинамики от континуальных уравнений. В длинноволновом режиме ($\chi = (\Delta x/\lambda)^2 \ll 1$) квантовое давление Бома подавляется как $O(\eta\chi)$ ([19](../claims/19-bohm-pressure-lemma.md "")), выводя уравнения Навье–Стокса и Гинзбурга–Ландау с эффективной вязкостью $\nu_{\mathrm{CA}}$ от неинъективного осреднения $\mathcal{B}_N$ ([19a](../claims/19a-navier-stokes-and-vortex-regularization.md ""), [19b](../claims/19b-ginzburg-landau-and-nlse.md "")). А при сжатии вихря к шагу решётки четыре барьера сорта $\mathcal{M}$ останавливают раздувание скорости $|v| \to \infty$.


Здесь же закрылся давний концептуальный узел с непрерывной квантовой механикой (CQM): вместо спора интерпретаций в духе «дискретное против непрерывного» CQM была оформлена как отдельная предельная теория со своей тройкой Хоара $\{P_{\mathrm{CQM}}\}\,\mathrm{CQM}\,\{Q_{\mathrm{CQM}}\}$ ([25a](../claims/25a-cqm-applicability-hoare-triple.md "")), а параллельно в граф вошли явные законы сохранения энергии, импульса, момента, дискретная теорема Нётер и второе/третье начала термодинамики ([21a](../claims/21a-conservation-of-energy.md "")–[21e](../claims/21e-second-and-third-laws-of-thermodynamics.md "")).
