---
type: Claim
title: "28a. Ортогональный репер F_3 планетарного дифференциала и факторизация Ганкеля H_3"
description: "Трёхшахтный баланс порождает ортогональный репер F_3 с тождеством Лагранжа–Брахмагупты и матрицу моментов Ганкеля H_3 = V^T diag(A~, B~, -C~) V."
status: stable
tags: [claim, theorem, planetary-differential, hankel, vandermonde, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/27c-root-free-cubic-pade-and-adjacent-escape.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для трёхшахтного аддитивного баланса $A = a_1 a_2 = \widetilde{A}X^3$, $B = b_1 b_2 = \widetilde{B}Y^3$, $C = c_1 c_2 = \widetilde{C}Z^3$ с дефектами этажей $S_k = \widetilde{A}X^k + \widetilde{B}Y^k - \widetilde{C}Z^k$ ($k \in \{1, 2, 3\}$), вектором радиусов $\mathbf{r} = (a_1, b_1, c_1)^{\mathsf{T}}$ и вектором угловых скоростей $\boldsymbol{\omega} = (a_2, b_2, -c_2)^{\mathsf{T}}$:

1. Парные миноры репера $F_3$ удовлетворяют тождеству Лагранжа:

$$
M_{BC}^2 + M_{CA}^2 + S_{AB}^2 + (\mathbf{r}^{\mathsf{T}}\boldsymbol{\omega})^2 \equiv \|\mathbf{r}\|_2^2\,\|\boldsymbol{\omega}\|_2^2.
$$

2. Матрица моментов Ганкеля $\mathcal{H}_3 = (S_{i+j-1})_{i,j=0}^2 \in M_3(\mathbb{Z})$ факторизуется через матрицу Вандермонда $V$ узлов $(X, Y, Z)$:

$$
\mathcal{H}_3 = V^{\mathsf{T}}\operatorname{diag}(\widetilde{A}, \widetilde{B}, -\widetilde{C})\,V, \qquad
-\det\mathcal{H}_3 \equiv \widetilde{A}\widetilde{B}\widetilde{C}\,(X - Y)^2(Y - Z)^2(Z - X)^2.
$$
