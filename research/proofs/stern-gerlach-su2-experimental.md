---
type: Proof
title: "CE-M-05: проверка опыта Штерна–Герлаха и двойного накрытия SU(2)"
description: "Численная проверка двухканального расщепления +-p_floor(K) и спинорной монодромии 2pi -> -1, 4pi -> +1 в suite qm."
status: stable
tags: [proof, computational, critical-experiment, ce-m-05, stern-gerlach, su2, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Computational
proves: "claims/09c-a4-spinor-coherence.md"
plan: "plans/ce-m-05-cqm-boundaries-plan.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
seed: "VACUUM_BOIL"
run_parameters: "python verify_principles.py --suite qm"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:02:00Z"
---

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены двухканальное расщепление $\pm p_{\mathrm{floor}}(K)$ ($p_{\mathrm{floor}}(K)\,h_L(K) = s_0$) и спинорное двойное накрытие: $|\psi(2\pi) + \psi| < 10^{-7}$, $|\psi(4\pi) - \psi| < 2 \times 10^{-7}$ (`PASS`).
