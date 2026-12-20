---
type: Claim
title: "04c. Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128"
description: "Для любого целого фазового сдвига A ∈ Z проекции квадратной грани C(A) = 128 - |wrap_512(A)| и S(A) = C(A - 128) удовлетворяют точному тождеству |C(A)| + |S(A)| = 128."
status: stable
tags: [claim, lemma, face-algebra, l1-identity, z512, dqm]
domain: foundations
sort: M
osn_kind: Lemma
depends_on:
  - claims/04a-z512-phase-ring.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T06:50:00Z"
---

# 04c. Лемма: $\ell_1$-тождество квадратной грани $|C(A)| + |S(A)| = 128$

## Утверждение

На $9$-битном фазовом кольце $\mathbb{Z}_{512}$ ([04a](04a-z512-phase-ring.md)) со стороной квадранта $Q_\square = 128$ для свёрнутого в $(-256, +256]$ представителя $\mathrm{wrap}_{512}(A) := 256 - ((256 - A) \bmod 512)$ и проекций

$$
C(A) := 128 - |\mathrm{wrap}_{512}(A)|, \qquad S(A) := C(A - 128)
$$

для всякого целого $A \in \mathbb{Z}$ выполняется точное $\ell_1$-тождество:

$$
|C(A)| + |S(A)| = 128.
$$
