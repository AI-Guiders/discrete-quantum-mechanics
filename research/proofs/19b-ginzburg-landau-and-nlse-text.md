---
type: Proof
title: "Текстовое доказательство предела Гинзбурга–Ландау и НУШ"
description: "U(1)-инварианты медленного поля B_N z и диссипативная добавка от необратимости макрооператора B_N."
status: stable
tags: [proof, text-proof, ginzburg-landau, nlse, schrodinger, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/19b-ginzburg-landau-and-nlse.md"
file: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T05:00:00Z"
---

1. В силу калибровочной $\mathrm{U}(1)$-симметрии ([11d](../claims/11d-a14-u1-cpt-symmetry.md)) плотность свободной энергии $\mathcal{F}_{\mathrm{GL}}[\Phi]$ может зависеть только от $\mathrm{U}(1)$-инвариантов $|\Phi|^2$, $|\Phi|^4$ (от нелинейности насыщающей фазы при $\rho_E \ll K_P$) и первого градиента $|\nabla\Phi|^2$ (старшие производные подавлены после усреднения $\mathcal{B}_N$).
2. Вариация $\delta\mathcal{F}_{\mathrm{GL}}/\delta\Phi^*$ задаёт консервативную часть эволюции на $\mathcal{T}$ (уравнение Гросса–Питаевского / НУШ). Поскольку $\mathcal{B}_N$ отбрасывает мелкомасштабные моды (теряет инъективность на $\mathcal{T}$ при сохранении биективности $g$ на $\mathcal{M}$), проекция в $\mathcal{T}$ получает эффективную кинематическую вязкость $\nu_{\mathrm{CA}}\nabla^2\Phi$.
