---
type: Proof
title: "CE-M-05: воспроизведение двухщелевой интерференции на сиде VACUUM_BOIL"
description: "Численная проверка порогового (0 vs 2116) и дифракционного (1849, 4096, 0) режимов и гашения полос детектором пути в suite qm."
status: stable
tags: [proof, computational, critical-experiment, ce-m-05, double-slit, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Computational
proves: "claims/double-slit-interference-threshold.md"
plan: "plans/ce-m-05-cqm-boundaries-plan.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
seed: "VACUUM_BOIL"
run_parameters: "python verify_principles.py --suite qm"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:02:00Z"
---

На каноническом $3\mathrm{D}$-сиде `VACUUM_BOIL` (`python verify_principles.py --suite qm`, табл. `exp-ce-m-05`):

- **Пороговый режим:** $I_1^{\mathrm{th}} = I_2^{\mathrm{th}} = 0$, $I_{12}^{\mathrm{th}} = 2116$ (`PASS`);
- **Дифракционный режим:** $I_1^{\mathrm{diff}} = 1849$, $I_{12}^{(0)} = 4096$, $I_{12}^{(\pi)} = 0$ (`PASS`);
- **Пробник пути:** подпороговый пробник ($< 41$ тик) сохраняет полосы, надпороговый детектор пути гасит пик (`PASS`).
