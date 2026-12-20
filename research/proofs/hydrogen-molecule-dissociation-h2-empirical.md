---
type: Proof
title: "Эмпирическая сверка параметров молекулы H_2 с NIST"
description: "Сравнение расчётных R_e(H_2) = 0.7484 A и D_0(H_2) = 4.535 эВ со справочником NIST (0.7414 A и 4.478 эВ)."
status: stable
tags: [proof, empirical, nist, chemistry, hydrogen, h2, dqm]
domain: chemistry
sort: M->T
osn_kind: Proof
kind: Empirical
proves: "claims/hydrogen-molecule-dissociation-h2.md"
plan: "plans/nist-quantum-chemistry-benchmark-plan.md"
dataset: "NIST Chemistry WebBook (H2 bond length and dissociation energy)"
uncertainty: "R_e +0.94%, D_0 +1.28%"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T03:12:00Z"
---

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $R_e(\mathrm{H}_2)$ | $\sqrt{2}\,a_0$ | $0{,}7484\text{ \AA}$ | $0{,}7414\text{ \AA}$ | $+0{,}94\%$ |
| $D_0(\mathrm{H}_2)$ | $\mathrm{BE}_{\mathrm{H}} / 3$ | $4{,}535\text{ эВ}$ | $4{,}478\text{ эВ}$ | $+1{,}28\%$ |
