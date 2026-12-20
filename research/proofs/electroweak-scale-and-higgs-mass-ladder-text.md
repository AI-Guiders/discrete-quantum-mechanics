---
type: Proof
title: "Вывод электрослабой полки Этажа 2 и масс v, m_H, m_t"
description: "Восьмибитное ослабление alpha_fs^8, фактор гауссовой огибающей (512/41)^(1/2) и однопетлевая поправка к m_H."
status: stable
tags: [proof, text-proof, quantum-dynamics, electroweak, higgs, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/electroweak-scale-and-higgs-mass-ladder.md"
file: "docs/ru/books/book1-monograph/ch05.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T04:32:00Z"
---

1. Из $9$-битного регистра за вычетом старшего бита занятости остаётся $|\triangle(3)| = 8$ битовых ступеней ослабления амплитуды, каждая из которых вносит фактор $\alpha_{\mathrm{fs}}$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)), а переход к гауссовой огибающей на слое $\mathcal{T}$ вносит $r_{\mathcal{M}}^{-1/2} = \sqrt{512/41}$, что даёт $\frac{v}{E_0} = \sqrt{\frac{512}{41}}\,\alpha_{\mathrm{fs}}^8$.
2. Умножение на $\kappa^2 = 1/2$ и $\kappa = 1/\sqrt{2}$ задаёт $m_H^{(\mathrm{bare})} = v/2$ и $m_t^{(\mathrm{bare})} = v/\sqrt{2}$, а однопетлевая поправка по $|\triangle(3)| = 8$ октантам даёт $m_H = m_H^{(\mathrm{bare})}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$.
