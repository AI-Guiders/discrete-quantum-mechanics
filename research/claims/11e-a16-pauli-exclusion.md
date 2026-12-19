---
type: Claim
title: "11e. Теорема A16: стационарность фермионного запрета Паули"
description: "Предикат исключения Паули в полярном регистре инвариантен во времени и вносит постоянный полуоборот 256 тиков (A16)."
status: stable
tags: [claim, theorem, a16, pauli-exclusion, fermion, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
wikidata: "Q131594"
depends_on:
  - claims/11a-a7-density-ceiling.md
  - claims/11c-a8-heisenberg-deadband-41.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 11e. Теорема $A_{16}$: стационарность фермионного запрета Паули

## Утверждение

Фермионный предикат запрета Паули стационарен вдоль траекторий эволюции и вносит постоянный сдвиг полуоборота $\Phi_{\mathrm{Pauli}} = 256$ тиков ($A_{16}$).

## Доказательство (`TextProof`)

1. В полярном регистре амплитуды $\mu_0, \mu_1$ и разность фаз $\varphi_1 - \varphi_0$ являются инвариантами времени ([09b](09b-a3-unitarity.md), [09c](09c-a4-spinor-coherence.md)).
2. Поэтому предикат Паули ($\mu_0^2, \mu_1^2 > 2048,\ |\varphi_1 - \varphi_0| < 41$) стационарен и при совпадении состояний добавляет полупериод $\Phi_{\mathrm{Pauli}} = 256$ тиков ($\pi$ рад, $e^{i\pi} = -1$).
