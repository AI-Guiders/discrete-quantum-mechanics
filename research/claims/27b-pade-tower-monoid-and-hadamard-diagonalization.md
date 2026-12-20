---
type: Claim
title: "27b. Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара"
description: "Симметричные матрицы этажей башни Паде T_r образуют коммутативный моноид в M_2(Z) и одновременно диагонализуются в базисе Адамара e_+ = (1,1)^T, e_- = (1,-1)^T."
status: stable
tags: [claim, theorem, pade-tower, hadamard, monoid, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/27a-sl2z-isotropic-cone-and-jordan-triptych.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для симметричных матриц этажей башни аппроксимантов Паде $T_r = \begin{pmatrix} 1 & r - 1 \\ r - 1 & 1 \end{pmatrix} \in M_2(\mathbb{Z})$ и произведения $T_{\mathcal{R}} = T_{r_M}\cdots T_{r_1}$, действующего на вектор $(U, V)^{\mathsf{T}}$ с разностью $C = U - V$:

1. Конкатенация списков этажей задаёт гомоморфизм моноидов $T_{\mathcal{R}_1 \mathbin{+\!+} \mathcal{R}_2} = T_{\mathcal{R}_2}\,T_{\mathcal{R}_1}$.
2. Все матрицы $T_r$ коммутируют и имеют общий собственный базис Адамара $\mathbf{e}_+ = (1, 1)^{\mathsf{T}}$, $\mathbf{e}_- = (1, -1)^{\mathsf{T}}$ с собственными значениями $r$ и $2 - r$, откуда:

$$
P_{\mathcal{R}}(U, V) + Q_{\mathcal{R}}(U, V) \equiv \Pi_+(\mathcal{R})\,(U + V), \qquad
P_{\mathcal{R}}(U, V) - Q_{\mathcal{R}}(U, V) \equiv \Pi_-(\mathcal{R})\,C.
$$
