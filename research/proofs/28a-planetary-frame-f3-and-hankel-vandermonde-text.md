---
type: Proof
title: "Доказательство тождества Лагранжа для F_3 и факторизации Ганкеля H_3"
description: "Прямое раскрытие миноров репера F_3 и мультипликативность определителя конгруэнтного произведения V^T D V."
status: stable
tags: [proof, text-proof, planetary-differential, hankel, vandermonde, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/28a-planetary-frame-f3-and-hankel-vandermonde.md"
file: "books/book5-mathematics/ru/ch04.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Тождество Лагранжа для $F_3$ следует из разложения $\|\mathbf{r} \times \boldsymbol{\omega}\|_2^2 + (\mathbf{r}^{\mathsf{T}}\boldsymbol{\omega})^2 = \|\mathbf{r}\|_2^2\|\boldsymbol{\omega}\|_2^2$. Конгруэнтное разложение матрицы Ганкеля $\mathcal{H}_3 = V^{\mathsf{T}} \operatorname{diag}(\widetilde{A}, \widetilde{B}, -\widetilde{C}) V$ в $M_3(\mathbb{Z})$ даёт:

$$
\det\mathcal{H}_3 = \det(V^{\mathsf{T}} D V) = (\det D)(\det V)^2 = -\widetilde{A}\widetilde{B}\widetilde{C}\,(X - Y)^2(Y - Z)^2(Z - X)^2.
$$
