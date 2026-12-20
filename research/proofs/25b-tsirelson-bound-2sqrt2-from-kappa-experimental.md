---
type: Proof
title: "CE-M-05: проверка лестницы Белла–Цирельсона на сиде VACUUM_BOIL"
description: "Численная проверка геометрической лестницы sqrt(2) -> 2 -> 2 sqrt(2) на осях граней □_6 и вершин V_12 в suite qm."
status: stable
tags: [proof, computational, critical-experiment, ce-m-05, bell, tsirelson, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Computational
proves: "claims/25b-tsirelson-bound-2sqrt2-from-kappa.md"
plan: "plans/ce-m-05-cqm-boundaries-plan.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
seed: "VACUUM_BOIL"
run_parameters: "python verify_principles.py --suite qm"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:02:00Z"
---

В сьюте `qm` (`python verify_principles.py --suite qm`) на осях граней $\square_6$ и вершин $V_{12}$ кубооктаэдра $O_2(3)$ подтверждена трёхступенчатая лестница: $S_{\mathrm{prod}} = \sqrt{2} \to S_{\mathrm{LHV}} = 2 \to S_{\mathrm{QM}} = 4\kappa = 2\sqrt{2}$ (`PASS`).
