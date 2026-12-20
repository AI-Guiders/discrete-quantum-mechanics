---
type: Claim
title: "Границы применимости непрерывной квантовой механики (CQM)"
description: "Тройка Хоара {P} CQM {Q} на носителе T: непрерывная линейная НКМ асимптотически точна при chi << 1, |Phi| >= 41 и rho_q << 4096 и расходится с DQM на четырёх границах регистра."
status: stable
tags: [claim, theorem, cqm, applicability, hoare-triple, dqm]
domain: model-theory
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/11a-a7-density-ceiling.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/19-bohm-pressure-lemma.md
  - claims/19b-ginzburg-landau-and-nlse.md
  - claims/lattice-tunneling-arccosh.md
  - claims/threshold-born-rule.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:15:00Z"
---

# Границы применимости непрерывной квантовой механики (CQM)

## Утверждение

Непрерывная квантовая механика (НКМ / CQM) является асимптотически точной эффективной теорией в наблюдаемом сорте $\mathcal{T}$ ровно внутри области применимости (тройки Хоара $\{P\}\,\mathrm{CQM}\,\{Q\}$):

$$
P_{\mathrm{CQM}} \;\equiv\; \Bigl(\chi = \bigl(\tfrac{\Delta x}{\lambda}\bigr)^2 \ll 1\Bigr) \;\land\; \bigl(|\Phi| \ge 41\bigr) \;\land\; \bigl(\rho_q \ll K_P^2 = 4096\bigr) \;\land\; \bigl(N \gg 1\text{ в }\mathcal{B}_N\bigr).
$$

Нарушение любого из этих условий выводит динамику за границы CQM по четырём проверяемым каналам:

1. при $|\Phi| \le 40$ ($n_E = 0$, [11c](11c-a8-heisenberg-deadband-41.md)) включается бездиссипативная мёртвая зона без срабатывания детектора;
2. при $\rho_q \to 4096$ ([11a](11a-a7-density-ceiling.md)) наступает верхнее насыщение Бекенштейна–Паули и отклонение от линейного правила Борна;
3. при высоких барьерах ($u \gg 1$, [решёточное туннелирование](lattice-tunneling-arccosh.md)) корневой закон ВКБ $\sqrt{2u}$ сменяется логарифмическим $\ln(2u)$ на одном шаге;
4. при $\chi \to 1$ ([19](19-bohm-pressure-lemma.md)) гладкое приближение Шрёдингера–Навье–Стокса теряет силу и вступают в действие решёточные барьеры сорта $\mathcal{M}$.
