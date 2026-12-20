---
type: Proof
title: "Машинное доказательство изотропии и единственности O_2(3) в Lean 4"
description: "Теоремы cuboctahedron_unique_isotropic_shell_d3 (Spec.lean) и cuboctahedron_second_moment_isotropy_tensor (ContinuumPhysics.lean)."
status: stable
tags: [proof, machine-proof, lean4, isotropy, cuboctahedron, dqm]
domain: lattice-geometry
sort: M
osn_kind: Proof
kind: Machine
prover: "Lean 4"
proves: "claims/07-cuboctahedron-laplacian-isotropy.md"
file: "lean/MtCarrier/Spec.lean"
theorem: "cuboctahedron_unique_isotropic_shell_d3"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:30:00Z"
---

# Машинное доказательство изотропии и единственности $O_2(3)$ в Lean 4

- `cuboctahedron_unique_isotropic_shell_d3` (`lean/MtCarrier/Spec.lean`) — исчерпывающая проверка всех $7$ непустых объединений орбит $(b_1, b_2, b_3)$ окрестности Мура, доказывающая единственность оболочки `O_2(3)` ($z = 12$) при условии изотропии и делимости бюджета фазы.
- `cuboctahedron_second_moment_isotropy_tensor` (`lean/MtCarrier/ContinuumPhysics.lean`) — формальное доказательство скалярной изотропии тензора второго момента на `O_2(d)` по `CatalanLaw`.
