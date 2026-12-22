---
type: Definition
title: "M-эволюция и сценарии останова и тепловой смерти (D1–D5)"
description: "Постановка M-эволюции (Ψ^{t+1} = g(Ψ^t) на счётной решётке, один такт, постоянный g) и пять сценариев: останов D1, тепловая смерть M D2, тепловая смерть T D3, замороженный такт D4, глобальная неподвижная точка D5."
status: stable
tags: [definition, heat-death, determinism, foundation, dqm]
domain: foundations
sort: M
osn_kind: Definition
language: ru-RU
depends_on:
  - claims/02c-reversible-two-step-evolution.md
file: "book/sources/chapters/02-axioms/sec-theorem-23.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T06:59:00Z"
---

# $M$-эволюция и сценарии останова и тепловой смерти

**$M$-эволюция** (постановка): $\Psi^{t+1} = g(\Psi^t)$ на счётном носителе $\Lambda$; один такт на тик; $g$ постоянен.

Сценарии «останова и тепловой смерти», отрицание которых составляет [теорему о невозможности тепловой смерти](../claims/heat-death-impossible-m-layer.md):

- **D1 · Останов** — существует такт без шага $g$, или такт $\to \infty$, или $g$ меняется / обнуляется.
- **D2 · Тепловая смерть $M$** — $\sum_x |z|^2 \to 0$, или глобально $z \equiv 0$ устойчиво, или $g(\Psi^*) = \Psi^*$ с «мёртвым» вакуумом без $A_5$-кипения.
- **D3 · Тепловая смерть $T$** — макроосреднение $\Phi = \mathcal{B}z$ теряет структуру ($\mathrm{Var}(\Phi) \to 0$) при $N \approx \mathrm{const}$ на $M$.
- **D4 · Замороженный такт** — $\lfloor \mathcal{N}(\Psi) \rfloor \equiv 0$ на всём носителе.
- **D5 · Глобальная неподвижная точка** — $g(\Psi^*) = \Psi^*$ при $(Z_t, Z_{t-1}) = (Z^*, Z^*)$; эквивалентно D4 и классифицируется как $z(x, t) \equiv c$ на торе ($c \in Z_N[i]$).

Закон $g$, к которому относится постановка, — [обратимая двухшаговая эволюция](../claims/02c-reversible-two-step-evolution.md); на $T$-слое частота исхода — [детерминизм $M$-слоя](../claims/determinism-m-layer.md).
