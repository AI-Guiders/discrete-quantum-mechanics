---
type: Claim
title: "04a. Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)"
description: "Локальный 9-битный фазовый регистр образует циклическую аддитивную группу сдвигов Z/512Z мощности N_ring = 512, где все состояния задействованы в динамике."
status: stable
tags: [claim, corollary, z512, phase-ring, dqm]
domain: foundations
sort: M
osn_kind: Corollary
depends_on:
  - claims/04d-cell-register-bitwidth.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T15:30:00Z"
---

# 04a. Следствие: мощность фазовой группы $N_{\mathrm{ring}} = 512$ ($\mathbb{Z}/512\mathbb{Z}$)

## Утверждение

Локальный 9-битный фазовый регистр ячейки образует циклическую аддитивную группу фазовых сдвигов $\mathbb{Z}/512\mathbb{Z}$ мощности

$$
N_{\mathrm{ring}} = 512,
$$

в которой все $512$ состояний задействованы в динамике (без неиспользуемых состояний), а кольцевая и матричная алгебра строятся поверх этого дискретного носителя.
