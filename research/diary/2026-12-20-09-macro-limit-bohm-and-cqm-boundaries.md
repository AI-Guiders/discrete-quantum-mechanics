---
type: Note
title: "2026-12-20: Макропредел, законы сохранения и границы применимости CQM"
description: "Как лемма Бома открыла предел Навье–Стокса и сняла вихревую сингулярность, собрались законы сохранения и оформилась тройка Хоара для непрерывной квантовой механики."
status: stable
tags: [diary, research-diary, macro-limit, conservation-laws, cqm, hoare-triple, dqm]
osn_kind: Observation
depends_on:
  - claims/19-bohm-pressure-lemma.md
  - claims/navier-stokes-hydrodynamic-limit.md
  - claims/vortex-singularity-regularization.md
  - claims/lattice-tunneling-arccosh.md
  - claims/threshold-born-rule.md
  - claims/21d-discrete-noether-theorem.md
  - claims/25a-cqm-applicability-hoare-triple.md
file: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T19:00:00Z"
---

# Макропредел, законы сохранения и границы применимости CQM

Переход $\mathcal{M} \to \mathcal{T}$ потребовал аккуратного отделения микродинамики от континуальных уравнений. В длинноволновом режиме ($\chi = (\Delta x/\lambda)^2 \ll 1$) квантовое давление Бома подавляется как $O(\eta\chi)$ ([19](../claims/19-bohm-pressure-lemma.md)), выводя уравнения Навье–Стокса и Гинзбурга–Ландау с эффективной вязкостью $\nu_{\mathrm{CA}}$ от неинъективного осреднения $\mathcal{B}_N$ ([предел Навье–Стокса](../claims/navier-stokes-hydrodynamic-limit.md), [снятие сингулярности](../claims/vortex-singularity-regularization.md), [19b](../claims/19b-ginzburg-landau-and-nlse.md)). А при сжатии вихря к шагу решётки четыре барьера сорта $\mathcal{M}$ останавливают раздувание скорости $|v| \to \infty$.

Здесь же закрылся давний концептуальный узел с непрерывной квантовой механикой (CQM): вместо спора интерпретаций в духе «дискретное против непрерывного» CQM была оформлена как отдельная предельная теория со своей тройкой Хоара $\{P_{\mathrm{CQM}}\}\,\mathrm{CQM}\,\{Q_{\mathrm{CQM}}\}$ ([25a](../claims/25a-cqm-applicability-hoare-triple.md)), а параллельно в граф вошли явные законы сохранения энергии, импульса, момента, дискретная теорема Нётер и второе/третье начала термодинамики ([21a](../claims/21a-conservation-of-energy.md)–[21e](../claims/21e-second-and-third-laws-of-thermodynamics.md)).
