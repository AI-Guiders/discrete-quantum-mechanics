---
type: Proof
title: "Машинная проверка CKM и моментов нуклонов (ParticleSpectrum.lean)"
description: "Формальная верификация рациональных соотношений ckmLambdaRatOp, ckmARatOp, ckmRhoBarRatOp, ckmEtaBarRatOp, protonMagMomentRatOp, neutronMagMomentAbsRatOp."
status: stable
tags: [proof, machine-proof, lean4, ckm, nucleon, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Machine
prover: "Lean 4"
file: "lean/MtCarrier/ParticleSpectrum.lean"
theorem: "elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator"
proves: "claims/17c-baryon-clique-k3-and-ckm.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T04:20:00Z"
---

Формальная проверка гауссовой нормы `dInSquare^2 + (modBits d)^2 = mHat d` (`4^2 + 9^2 = 97`), параметров Вольфенштейна (`35/156`, `5/6`, `(4+9i)/26`) и моментов нуклонов (`67/24`, `23/12`, сумма `7/8`).
