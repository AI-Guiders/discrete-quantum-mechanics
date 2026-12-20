---
type: Claim
title: "Постоянный разностный вронскиан химической связи на Z/512Z"
description: "Разностный вронскиан связывающей энергии и реакционного тока единичной связи тождественно равен четверти кольца Q_□ = 128 во всех точках Z/512Z."
status: stable
tags: [claim, theorem, chemistry, wronskian, chemical-bond, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/22d-chemical-bond-saddle-128-and-hess-law.md
  - claims/26a-constant-wronskian-and-newton-leibniz.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:00:00Z"
---

Для единичной химической связи ($b = \mu_x = \mu_y = 1$) со связывающей энергией $\mathcal{E}_{\mathrm{bond}}(\varphi) = C(\varphi)$ и реакционным током $\mathcal{J}_{\mathrm{rxn}}(\varphi) = S(\varphi)$ разностный вронскиан тождественно постоянен на всём кольце $\mathbb{Z}/512\mathbb{Z}$:

$$
\forall \varphi \in \mathbb{Z}/512\mathbb{Z}: \quad
\mathcal{E}_{\mathrm{bond}}(\varphi)\,\mathcal{J}_{\mathrm{rxn}}(\varphi+1) - \mathcal{J}_{\mathrm{rxn}}(\varphi)\,\mathcal{E}_{\mathrm{bond}}(\varphi+1) \equiv Q_\square = 128.
$$
