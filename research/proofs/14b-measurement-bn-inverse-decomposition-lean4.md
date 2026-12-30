---
type: Proof
title: "Машинное доказательство необратимости и пяти смыслов обращения B_N (MeasurementInverseBN.lean)"
description: "Формальное конструктивное доказательство в Lean 4 (0 Mathlib, 0 Classical.choice, 0 sorryAx) 12 теорем в lean/MtCarrier/MeasurementInverseBN.lean: границы, полугруппа, инвариантность ядра, нулевая линия, самосопряжённость, расщепление Мура-Пенроуза, усиление 9^N, лестница 9^M < 9^{N+M}, Тихонов/AM-GM и монотонность потери."
status: stable
tags: [proof, lean4, constructive, measurement, inverse, regularization, dqm]
domain: model-theory
sort: M->T
osn_kind: Proof
kind: Lean4
proves: "claims/14b-measurement-bn-inverse-decomposition.md"
file: "lean/MtCarrier/MeasurementInverseBN.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T12:00:00Z"
---

# Машинное доказательство в Lean 4 (`MtCarrier/MeasurementInverseBN.lean`)

Файл: `lean/MtCarrier/MeasurementInverseBN.lean` (зарегистрирован в `lean/MtCarrier.lean`, чистый контур 1B: `0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

Проверка сборкой: `lake -d lean build MtCarrier.MeasurementInverseBN` — **`Build completed successfully (3 jobs)`**, 0 предупреждений.

## Доказанные теоремы и аксиомный аудит

| Теорема | Что доказывает | Аксиомы |
|---|---|---|
| `kNum_bounds_discrete` | $-1 \le c_x c_y + c_y c_z + c_z c_x \le 3$ на $\{-1,0,1\}^3$ | — |
| `bn_psd_contraction` | $0 \le s^{2N} \le 9^N$ при $-1 \le s \le 3$ | `[propext, Quot.sound]` |
| `bn_semigroup` | $s^{2(N+M)} = s^{2N} s^{2M}$ и $9^{N+M} = 9^N 9^M$ | `[propext]` |
| `bn_kernel_invariance` | $s^{2N} = 0 \iff s = 0$ для всех $N \ge 1$ | `[propext, Quot.sound]` |
| `bn_nodal_line_annihilated` | $k = (\pi/2, \pi/2, k_z)$ зануляется при любом $N \ge 1$ | `[propext, Quot.sound]` |
| `bn_checkerboard_sublattice_invariant` | $k = (\pi,\pi,\pi)$ даёт $\widehat{W}_N = 1$ на $\mathbb{Z}^3$ | `[propext, Quot.sound]` |
| `bn_self_adjoint` | $\langle \mathcal{B}_N f, g \rangle = \langle f, \mathcal{B}_N g \rangle$ | `[propext]` |
| `bn_moore_penrose_energy_split` | $\|P_{\mathrm{vis}} F\|^2 + \|P_{\ker} F\|^2 = \|F\|^2$ | `[propext, Quot.sound]` |
| `bn_corner_amplification_exact` | в углу $(\pi,0,0)$ числитель $1$, знаменатель $9^N$ | `[propext]` |
| `bn_relative_deconvolution_strictly_easier` | $9^M < 9^{N+M}$ при $N \ge 1$ | `[propext, Quot.sound]` |
| `tikhonov_partition_and_kernel` | $R\cdot(w/d) + \Pi = 1$; при $w=0$: $R=0, \Pi=1$ | `[propext, Quot.sound]` |
| `tikhonov_uniform_stability_amgm` | $4AB \le (A+B)^2$ (равномерная оценка Тихонова) | `[propext, Quot.sound]` |
| `tikhonov_loss_monotone_in_damping` | $0 \le w_1 \le w_2 \implies \Pi(w_2) \le \Pi(w_1)$ | `[propext, Quot.sound]` |
