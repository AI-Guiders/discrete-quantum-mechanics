---
type: Theory
title: "Continuous Quantum Mechanics (CQM): эффективная предельная теория"
description: "Непрерывная квантовая механика как континуальная предельная теория в сорте T с явно заданной тройкой Хоара {P} CQM {Q} из 25a."
status: stable
tags: [theory, cqm, continuum, hoare-triple, dqm]
domain: model-theory
sort: T
osn_kind: Theory
abbr:
  CQM: "Continuous Quantum Mechanics (непрерывная квантовая механика)"
  НКМ: "Непрерывная квантовая механика"
  ВКБ: "Приближение Вентцеля–Крамерса–Бриллюэна"
  WKB: "Wentzel–Kramers–Brillouin approximation"
depends_on:
  - claims/19b-ginzburg-landau-and-nlse.md
  - claims/lattice-tunneling-arccosh.md
  - claims/threshold-born-rule.md
  - claims/25a-cqm-applicability-hoare-triple.md
  - claims/25b-tsirelson-bound-2sqrt2-from-kappa.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:20:00Z"
---

# Continuous Quantum Mechanics (CQM / НКМ)

В стандарте Open Science Network (OSN) непрерывная квантовая механика (НКМ / CQM) оформлена как континуальная эффективная теория (`CarrierType: Continuum`, сорт $\mathcal{T}$), являющаяся асимптотическим пределом [единой дискретной теории (DQM)](dqm.md) на области применимости, заданной тройкой Хоара $\{P_{\mathrm{CQM}}\}\,\mathrm{CQM}\,\{Q_{\mathrm{CQM}}\}$ ([25a](../claims/25a-cqm-applicability-hoare-triple.md)):

- **Предусловие $P_{\mathrm{CQM}}$:** длинноволновый режим $\chi = (\Delta x/\lambda)^2 \ll 1$, надпороговые импульсы $|\Phi| \ge 41$, плотность ниже потолка $\rho_q \ll 4096$ и макроскопическое осреднение $\mathcal{B}_N$ ($N \gg 1$).
- **Постусловие $Q_{\mathrm{CQM}}$:** линейное уравнение Шрёдингера / Гинзбурга–Ландау ([19b](../claims/19b-ginzburg-landau-and-nlse.md)), квадратичное правило Борна ([пороговое правило](../claims/threshold-born-rule.md)), туннелирование ВКБ ([решёточное туннелирование](../claims/lattice-tunneling-arccosh.md)) и предел Цирельсона $2\sqrt{2}$ ([25b](../claims/25b-tsirelson-bound-2sqrt2-from-kappa.md)).
