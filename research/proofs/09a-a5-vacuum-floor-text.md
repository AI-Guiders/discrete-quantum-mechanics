---
type: Proof
title: "Доказательство вакуумного пола A5 (mu >= 1)"
description: "Вывод эквивалентности невырожденности l_1-нормы грани и условия mu >= 1 из леммы 04c."
status: stable
tags: [proof, a5, vacuum-floor, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/09a-a5-vacuum-floor.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T06:50:00Z"
---

1. Для произвольной фазы $\varphi \in \mathbb{Z}_{512}$ и целочисленной амплитуды $\mu \in \mathbb{Z}_{\ge 0}$ вектор проекций состояния на квадратной грани $O_2(3)$ равен $\bigl(\mu\,C(\varphi),\; \mu\,S(\varphi)\bigr)$.
2. По лемме [04c](../claims/04c-square-face-l1-identity.md) выполняется точное $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$, поэтому $\ell_1$-норма вектора грани не зависит от фазы $\varphi$ и равна:

    $$
    \bigl\|\bigl(\mu\,C(\varphi),\; \mu\,S(\varphi)\bigr)\bigr\|_1 = \mu\,\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\,\mu.
    $$

3. При $\mu \in \mathbb{Z}_{\ge 0}$ величина $128\,\mu$ отлична от нуля тогда и только тогда, когда $\mu \ge 1$. Тем самым ни одна из $512$ фаз кольца не схлопывается в ноль именно при условии вакуумного пола $\mu \ge 1$.
