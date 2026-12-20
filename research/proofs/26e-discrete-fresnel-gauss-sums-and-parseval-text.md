---
type: Proof
title: "Доказательство квадратичной суммы Гаусса и интегралов Френеля"
description: "Сокращение небиссекторных оболочек, биссекторное сравнение для b(2k+1) и предельный переход."
status: stable
tags: [proof, text-proof, gauss-sum, fresnel, parseval, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26e-discrete-fresnel-gauss-sums-and-parseval.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Раскрытие квадрата нечётного кратного даёт тождество:

$$
\bigl(b(2k + 1)\bigr)^2 - b^2 = 4b^2\,k(k + 1) = \Phi_{\mathrm{half}}(b)\,k(k + 1).
$$

Поскольку произведение $k(k+1)$ всегда чётно, разность делится на $8b^2 = N_{\mathrm{ring}}(b)$, так что все $4b$ элементов нечётной оболочки попадают в биссектрису $K_P(b) = b^2$, где $\mathcal{C}_Q(b^2) = \mathcal{S}_Q(b^2) = b^2$. Отсюда $\mathcal{C}_{\mathrm{Fresnel}}(b) = \mathcal{S}_{\mathrm{Fresnel}}(b) = 4b^3$, что после возведения в квадрат даёт $2 \cdot 16 b^6 = 32 b^6 = N_{\mathrm{ring}}(b) Q(b)^2$ и непрерывный предел $\pi / 8$.
