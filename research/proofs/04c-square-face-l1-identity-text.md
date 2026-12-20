---
type: Proof
title: "Поквадрантный вывод |C(A)| + |S(A)| = 128 на Z_512"
description: "Разбор всех четырёх квадрантов интервала (-256, +256] для целых фаз A ∈ Z."
status: stable
tags: [proof, face-algebra, l1-identity, z512, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/04c-square-face-l1-identity.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T06:50:00Z"
---

В силу $512$-периодичности $\mathrm{wrap}_{512}(A)$ достаточно рассмотреть главный интервал $a := \mathrm{wrap}_{512}(A) \in (-256, 256]$ по четырём квадрантам:

1. **$a \in [0, 128]$:** $C(a) = 128 - a \ge 0$, $a - 128 \in [-128, 0] \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a \ge 0$, откуда $|C(a)| + |S(a)| = (128 - a) + a = 128$.
2. **$a \in (128, 256]$:** $C(a) = 128 - a < 0$ ($|C| = a - 128$), $a - 128 \in (0, 128] \implies S(a) = 128 - (a - 128) = 256 - a \ge 0$, откуда $|C(a)| + |S(a)| = (a - 128) + (256 - a) = 128$.
3. **$a \in (-128, 0)$:** $C(a) = 128 + a > 0$, $a - 128 \in (-256, -128) \subset (-256, 256] \implies S(a) = 128 - (128 - a) = a < 0$ ($|S| = -a$), откуда $|C(a)| + |S(a)| = (128 + a) + (-a) = 128$.
4. **$a \in (-256, -128]$:** $C(a) = 128 + a \le 0$ ($|C| = -a - 128$). При $a = -128$ имеем $\mathrm{wrap}_{512}(-256) = 256 \implies S(-128) = -128$ ($0 + 128 = 128$). При $a < -128$ имеем $a - 128 \in (-384, -256) \implies \mathrm{wrap}_{512}(a - 128) = a + 384 \in (128, 256) \implies S(a) = 128 - (a + 384) = -256 - a < 0$ ($|S| = 256 + a$), откуда $|C(a)| + |S(a)| = (-a - 128) + (256 + a) = 128$.

Во всех случаях $|C(A)| + |S(A)| = 128$.
