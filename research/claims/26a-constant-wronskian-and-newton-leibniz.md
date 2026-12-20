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

Для любого положительного четверть-периода $Q \in \mathbb{N}_+$ на циклическом кольце $\mathbb{Z}_{4Q}$ дискретный вронскиан единичного шага ротатора $\mathbf{u}_Q(\varphi)$ тождественно постоянен в каждой точке кольца (включая угловые вершины смены наклона):

$$
\mathcal{W}_Q(\varphi) := \det\bigl[\mathbf{u}_Q(\varphi),\; \mathbf{u}_Q(\varphi + 1)\bigr] = \mathbf{u}_Q(\varphi)^{\mathsf{T}} J^{\mathsf{T}} \Delta\mathbf{u}_Q(\varphi) \equiv Q,
$$

а конечная сумма первой разности любой целочисленной функции $F : \mathbb{Z} \to \mathbb{Z}$ удовлетворяет точной формуле Ньютона–Лейбница:

$$
\sum_{k=0}^{N-1} \bigl(F(a + k + 1) - F(a + k)\bigr) \equiv F(a + N) - F(a).
$$
