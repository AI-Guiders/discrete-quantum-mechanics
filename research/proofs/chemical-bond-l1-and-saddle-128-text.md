---
type: Proof
title: "Вывод L1-закона сохранения связи и седла 128"
description: "Следствие из леммы 04c и вычисление седловой точки при A = 128."
status: stable
tags: [proof, text-proof, chemistry, chemical-bond, transition-state, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/chemical-bond-l1-and-saddle-128.md"
file: "lean/MtCarrier/ChemicalBonding.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
---

По лемме [04c](../claims/04c-square-face-l1-identity.md) $|C(A)| + |S(A)| = 128$ для любого $A \in \mathbb{Z}$. Умножение на $b\,\mu_x\mu_y > 0$ даёт $|\mathcal{E}_{\mathrm{bond}}(A)| + |\mathcal{J}_{\mathrm{rxn}}(A)| = 128\,b\,\mu_x\mu_y$, причём $C(A) > 0$ при $|A| < 128$, $C(128) = 0$ ($S(128) = 128$) в седле и $C(A) < 0$ при $|A| \in (128, 256]$.
