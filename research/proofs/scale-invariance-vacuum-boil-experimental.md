---
type: Proof
title: "CE-M-05: побитовая инвариантность траекторий на 5 этажах масштаба K"
description: "Численная проверка побитового совпадения траектории Z_512[i]^2 и кванта действия s_floor(K) = s_0 на этажах planck, star_2, compton, bohr, lyman."
status: stable
tags: [proof, computational, critical-experiment, ce-m-05, scale-invariance, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Computational
proves: "claims/scale-invariance-action-and-cuboctahedron.md"
plan: "plans/ce-m-05-cqm-boundaries-plan.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
seed: "VACUUM_BOIL"
run_parameters: "python verify_principles.py --suite qm; K in [1, 8.97e26]"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:02:00Z"
---

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждено побитовое совпадение траекторий автомата $\mathbb{Z}_{512}[i]^2$ и равенство $s_{\mathrm{floor}}(K) = s_0$ на всех пяти этажах масштаба (`planck`, `star_2`, `compton`, `bohr`, `lyman`) при $K \in [1,\, 8{,}97 \times 10^{26}]$ (`PASS`).
