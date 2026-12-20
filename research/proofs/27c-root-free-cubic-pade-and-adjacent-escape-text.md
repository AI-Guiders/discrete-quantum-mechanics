---
type: Proof
title: "Доказательство кубического сжатия Паде и закона ухода на соседний этаж"
description: "Разложение разности кубов, сокращение общего множителя X^3 и действие матрицы сдвига этажа."
status: stable
tags: [proof, text-proof, cubic-pade, adjacent-escape, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/27c-root-free-cubic-pade-and-adjacent-escape.md"
file: "books/book5-mathematics/ru/ch03.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Из определения разности кубов $(a P_{\mathcal{R}} - b Q_{\mathcal{R}})\Phi_3(a P_{\mathcal{R}}, b Q_{\mathcal{R}}) = a^3 P_{\mathcal{R}}^3 - b^3 Q_{\mathcal{R}}^3$ умножение на $U = \widetilde{A}X^3$ и подстановка $a = Y'X$, $b = X'Y$ выносят общий множитель $X^3 \ge 1$ из обеих частей тождества. Для соседнего этажа действие сдвиговой матрицы даёт разность $I_{\mathcal{R}'} - (k_{\mathrm{shift}} + 1)I_{\mathcal{R}}$, пропорциональную $(P_{\mathcal{R}} - Q_{\mathcal{R}}) = \Pi_-(\mathcal{R})C$, что исключает одновременное зануление $I_{\mathcal{R}}$ и $I_{\mathcal{R}'}$ при ненулевой правой части.
