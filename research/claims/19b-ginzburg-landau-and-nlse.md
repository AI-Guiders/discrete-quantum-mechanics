---
type: Claim
title: "Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера"
description: "Глобальная U(1)-симметрия и насыщающая фаза при rho_E << K_P задают функционал свободной энергии F_GL и обратимое НУШ на медленном поле Phi = B_N z, а необратимость B_N добавляет вязкость nu_CA без изменения закона g."
status: stable
tags: [claim, theorem, ginzburg-landau, nlse, schrodinger, macro-limit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
abbr:
  НУШ: "Нелинейное уравнение Шрёдингера"
  NLSE: "Nonlinear Schrödinger Equation"
depends_on:
  - claims/11d-a14-u1-cpt-symmetry.md
  - claims/14-measurement-commutativity-bn.md
  - operators/measurement-operator-bn.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:35:00Z"
---

# Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера

## Утверждение

В длинноволновом пределе для медленного макрополя $\Phi = \mathcal{B}_N z$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)):

1. глобальная $\mathrm{U}(1)$-инвариантность $\Phi \mapsto \Phi e^{i\theta}$ и малость градиентов фиксируют функционал свободной энергии Гинзбурга–Ландау и обратимую динамику нелинейного уравнения Шрёдингера:

    $$
    i\hbar\,\frac{\partial\Phi}{\partial t} = \frac{\delta\mathcal{F}_{\mathrm{GL}}}{\delta\Phi^*} = \alpha\,\Phi - \frac{\hbar^2}{2m}\,\nabla^2\Phi + \beta\,|\Phi|^2\Phi;
    $$

2. необратимость крупномасштабного осреднения $\mathcal{B}_N$ добавляет в макроскопическое уравнение диссипативный член $\nu_{\mathrm{CA}}\nabla^2\Phi$ без введения диссипации в обратимый закон $g$ сорта $\mathcal{M}$.
