---
type: Proof
title: "Доказательство интерполяционных проекторов Лагранжа и вложения в ротатор"
description: "Прямое разложение многочленов Лагранжа для (A, B, C) и проективное расщепление Q(A, B) через I_rot."
status: stable
tags: [proof, text-proof, lagrange-interpolation, z4q, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/28c-vandermonde-lagrange-projectors-and-rotator-embedding.md"
file: "books/book5-mathematics/ru/ch04.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Подстановка определений $S_k = \widetilde{A}X^k + \widetilde{B}Y^k - \widetilde{C}Z^k$ в правые части проекторов Лагранжа обнуляет коэффициенты при двух других валах и выносит соответствующие разности корней, оставляя $A(X-Y)(X-Z)$, $B(Y-X)(Y-Z)$ и $C(Z-X)(Z-Y)$. Для вложения в ротатор использование $\mathcal{C}_{\mathrm{rot}} + \mathcal{S}_{\mathrm{rot}} = Q$ в первом квадранте и $\mathcal{C} = \mathcal{A} + \mathcal{B}$ даёт $Q\mathcal{A} - \mathcal{C}\mathcal{C}_{\mathrm{rot}} = \mathcal{A}\mathcal{S}_{\mathrm{rot}} - \mathcal{B}\mathcal{C}_{\mathrm{rot}} = -I_{\mathrm{rot}}$ и симметрично $Q\mathcal{B} = \mathcal{C}\mathcal{S}_{\mathrm{rot}} + I_{\mathrm{rot}}$.
