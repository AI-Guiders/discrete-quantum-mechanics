---
type: Claim
title: "19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера"
description: "Глобальная U(1)-симметрия и насыщающая фаза при rho_E << K_P задают функционал свободной энергии F_GL и обратимое НУШ на медленном поле Phi = B_N z, а необратимость B_N добавляет вязкость nu_CA без изменения закона g."
status: stable
tags: [claim, theorem, ginzburg-landau, nlse, schrodinger, macro-limit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/11d-a14-u1-cpt-symmetry.md
  - claims/14-measurement-commutativity-bn.md
  - operators/measurement-operator-bn.md
book_ref: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T23:35:00Z"
---

# 19b. Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера

## Утверждение

В длинноволновом пределе для медленного макрополя $\Phi = \mathcal{B}_N z$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)):

1. глобальная $\mathrm{U}(1)$-инвариантность $\Phi \mapsto \Phi e^{i\theta}$ и малость градиентов фиксируют функционал свободной энергии Гинзбурга–Ландау и обратимую динамику нелинейного уравнения Шрёдингера:

    $$
    i\hbar\,\frac{\partial\Phi}{\partial t} = \frac{\delta\mathcal{F}_{\mathrm{GL}}}{\delta\Phi^*} = \alpha\,\Phi - \frac{\hbar^2}{2m}\,\nabla^2\Phi + \beta\,|\Phi|^2\Phi;
    $$

2. необратимость крупномасштабного осреднения $\mathcal{B}_N$ добавляет в макроскопическое уравнение диссипативный член $\nu_{\mathrm{CA}}\nabla^2\Phi$ без введения диссипации в обратимый закон $g$ сорта $\mathcal{M}$.

## Доказательство (`TextProof`)

1. В силу калибровочной $\mathrm{U}(1)$-симметрии ([11d](11d-a14-u1-cpt-symmetry.md)) плотность свободной энергии $\mathcal{F}_{\mathrm{GL}}[\Phi]$ может зависеть только от $\mathrm{U}(1)$-инвариантов $|\Phi|^2$, $|\Phi|^4$ (от нелинейности насыщающей фазы при $\rho_E \ll K_P$) и первого градиента $|\nabla\Phi|^2$ (старшие производные подавлены после усреднения $\mathcal{B}_N$).
2. Вариация $\delta\mathcal{F}_{\mathrm{GL}}/\delta\Phi^*$ задаёт консервативную часть эволюции на $\mathcal{T}$ (уравнение Гросса–Питаевского / НУШ). Поскольку $\mathcal{B}_N$ отбрасывает мелкомасштабные моды (теряет инъективность на $\mathcal{T}$ при сохранении биективности $g$ на $\mathcal{M}$), проекция в $\mathcal{T}$ получает эффективную кинематическую вязкость $\nu_{\mathrm{CA}}\nabla^2\Phi$.
