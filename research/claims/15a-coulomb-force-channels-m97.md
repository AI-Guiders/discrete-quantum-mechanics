---
type: Claim
title: "15a. Теорема M_hat = 97: полное число каналов кулоновской силы"
description: "Полное число независимых каналов распределения силового импульса в однотактовом кластере O_2(3) x Z_512 равно M_hat = 1 + 12 * 8 = 97, что задаёт ведущее приближение alpha_0^-1 = 97*sqrt(2) ≈ 137.179."
status: stable
tags: [claim, theorem, m-hat-97, coulomb, alpha, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - definitions/cuboctahedron-o2-3.md
  - definitions/fine-structure-constant-m.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:00:00Z"
---

# 15a. Теорема $\hat M = 97$: полное число каналов кулоновской силы

## Утверждение

Полное число независимых каналов распределения силового импульса в однотактовом кластере решётки $\Lambda_{\mathrm{FCC}}$ определяется координационным числом кубооктаэдра $z = |O_2(3)|$ и отношением сфер $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}}$ ($\kappa^{-6} = |\triangle| = \mathrm{mod\_bits} - 1$):

$$
\hat M = 1 + z\,(\mathrm{mod\_bits} - 1) = 1 + z\,|\triangle| = 1 + \frac{z}{\kappa^6}.
$$

В $d = 3$ ($z = 12$, $\kappa = 1/\sqrt{2}$, $|\triangle| = 8$) это даёт $\hat M = 1 + 12 \times 8 = 97$.
