---
type: Claim
title: "29a. Матричный моноид многовинтовых каскадов и перестановочная вилка дрейфа"
description: "Верхнетреугольные матрицы M_(P,Q,D) образуют моноид в M_2(Z), коммутатор [M_odd, M_even] порождает строго положительную вариационную производную транспозиции, а прямой и двойственный дрейфы сохраняют сумму (U_L - Q_L) q_0."
status: stable
tags: [claim, theorem, multiscrew, gear-monoid, drift-envelope, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/27b-pade-tower-monoid-and-hadamard-diagonalization.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для верхнетреугольных матриц переноса $M_{(P,Q,D)} = \begin{pmatrix} P & D \\ 0 & Q \end{pmatrix} \in M_2(\mathbb{Z})$ и бинарного слова шестерён из $M_{\mathrm{odd}} = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ и $M_{\mathrm{even}} = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ ($P_w = 2^A, Q_w = 3^B, P_{\mathrm{odd}} = 2^B, P_{\mathrm{even}} = 2^{A-B}$):

1. При конкатенации каскадов $P_{\mathrm{tot}}$ и $Q_{\mathrm{tot}}$ мультипликативны, а накопленный дрейф заключён в перестановочно-инвариантной вилке:

$$
Q_w - P_{\mathrm{odd}} \le R_w \le P_{\mathrm{even}}\,(Q_w - P_{\mathrm{odd}}).
$$

2. Матричный коммутатор $[M_{\mathrm{odd}}, M_{\mathrm{even}}] = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ даёт строго положительное приращение при транспозиции соседних разноимённых ступеней:

$$
R_{w_1 \mathbin{+\!+} [0, 1] \mathbin{+\!+} w_2} - R_{w_1 \mathbin{+\!+} [1, 0] \mathbin{+\!+} w_2} \equiv P_{\mathrm{tot}}(L(w_1))\,Q_{\mathrm{tot}}(L(w_2)) \ge 1.
$$

3. Прямой дрейф $D_L$ и двойственный верхний дефект $E_L$ удовлетворяют закону сохранения $D_L + E_L \equiv (U_L - Q_L)q_0$ и $(U_L - P_L)D_L = (P_L - Q_L)E_L$.
