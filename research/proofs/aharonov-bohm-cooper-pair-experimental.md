---
type: Proof
title: "CE-M-05: проверка эффекта Ааронова–Бома для 1e и 2e на сиде VACUUM_BOIL"
description: "Численная проверка интерференции фазы Ааронова–Бома: 1e (нуль на 256, возврат на 512) и куперовская пара 2e (нуль на 128, возврат на 256)."
status: stable
tags: [proof, computational, critical-experiment, ce-m-05, aharonov-bohm, cooper-pair, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Computational
proves: "claims/cooper-pair-2e-rotator.md"
plan: "plans/ce-m-05-cqm-boundaries-plan.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
seed: "VACUUM_BOIL"
run_parameters: "python verify_principles.py --suite qm"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:02:00Z"
---

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены кривые Ааронова–Бома:
- одиночный заряд $1e$: $I(0) = I(512) = 52$, $I(256) = 0$;
- куперовская пара $2e$: $I(128) = 0$, $I(256) = 52$ (`PASS`).
