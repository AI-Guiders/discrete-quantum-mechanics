---
type: Claim
title: "28c. Интерполяционные проекторы Лагранжа и вложение в ротатор Z_4Q"
description: "Обращение матрицы Вандермонда по Лагранжу выражает три вала через дефекты S_1, S_2, S_3, а стереографическое вложение зажимает (QA, QB) в двусторонней вилке ширины C = A + B."
status: stable
tags: [claim, theorem, lagrange-interpolation, vandermonde, z4q, book5]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/28a-planetary-frame-f3-and-hankel-vandermonde.md
  - claims/26a-constant-wronskian-and-newton-leibniz.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

1. Обращение матрицы Вандермонда по интерполяционной формуле Лагранжа выражает валы $(A, B, C)$ через дефекты трёх этажей $S_1, S_2, S_3$:

$$
A(X - Y)(X - Z) \equiv X^2\bigl(S_1 Y Z - S_2(Y + Z) + S_3\bigr), \qquad
C(Z - X)(Z - Y) \equiv Z^2\bigl(S_2(X + Y) - S_1 X Y - S_3\bigr),
$$

и аналогично для $B(Y - X)(Y - Z)$.

2. При стереографическом вложении баланса $\mathcal{C} := \mathcal{A} + \mathcal{B}$ в ротатор $\mathbb{Z}_{4Q}$ с определителем $I_{\mathrm{rot}} = \mathcal{B}\mathcal{C}_{\mathrm{rot}} - \mathcal{A}\mathcal{S}_{\mathrm{rot}}$ и формой Безу $g = \mathcal{A}v - \mathcal{B}u$:

$$
Q\,\mathcal{A} \equiv \mathcal{C}\,\mathcal{C}_{\mathrm{rot}} - I_{\mathrm{rot}}, \qquad
Q\,\mathcal{B} \equiv \mathcal{C}\,\mathcal{S}_{\mathrm{rot}} + I_{\mathrm{rot}}, \qquad
\mathcal{C}\,\Delta_{\mathrm{rot}} - (u + v)\,I_{\mathrm{rot}} \equiv g\,Q,
$$

где $\Delta_{\mathrm{rot}} = \mathcal{C}_{\mathrm{rot}} v - \mathcal{S}_{\mathrm{rot}} u$.
