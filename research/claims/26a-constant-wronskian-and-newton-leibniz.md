---
type: Claim
title: "26a. Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница"
description: "Для любого Q >= 1 дискретный вронскиан соседних состояний ротатора тождественно равен Q во всех точках кольца Z_4Q, а конечный интеграл первой разности телескопически точен."
status: stable
tags: [claim, theorem, wronskian, newton-leibniz, z4q, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - definitions/polar-rotator-zq.md
  - claims/04c-square-face-l1-identity.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

$$
\forall Q \in \mathbb{N}_+,\ \forall \varphi \in \mathbb{Z}_{4Q}: \quad
\mathcal{W}_Q(\varphi) := \det\bigl[\mathbf{u}_Q(\varphi),\; \mathbf{u}_Q(\varphi + 1)\bigr] = \mathbf{u}_Q(\varphi)^{\mathsf{T}} J^{\mathsf{T}} \Delta\mathbf{u}_Q(\varphi) \equiv Q,
$$

$$
\forall F : \mathbb{Z} \to \mathbb{Z},\ \forall a \in \mathbb{Z},\ \forall N \in \mathbb{N}: \quad
\sum_{k=0}^{N-1} \bigl(F(a + k + 1) - F(a + k)\bigr) \equiv F(a + N) - F(a).
$$
