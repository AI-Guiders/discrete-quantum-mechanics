---
type: Proof
title: "Доказательство постоянства разностного вронскиана на Z_4Q"
description: "Прямой расчёт определителя в первом квадранте и перенос по всему кольцу унимодулярным поворотом J из SL_2(Z)."
status: stable
tags: [proof, text-proof, wronskian, z4q, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26a-constant-wronskian-and-newton-leibniz.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Внутри первого квадранта ($0 \le m < Q$) вектор $\mathbf{u}_Q(m) = (Q - m, m)^{\mathsf{T}}$ и его сдвиг $\mathbf{u}_Q(m+1) = (Q - m - 1, m + 1)^{\mathsf{T}}$ дают определитель:

$$
\det\begin{pmatrix} Q - m & Q - m - 1 \\ m & m + 1 \end{pmatrix} = (Q - m)(m + 1) - m(Q - m - 1) = Q.
$$

Поскольку поворот на четверть периода задаётся унимодулярной матрицей $J \in \mathrm{SL}_2(\mathbb{Z})$ ($\det J = 1$), для любого $\varphi$ имеем $\mathcal{W}_Q(\varphi + Q) = \det(J)\, \mathcal{W}_Q(\varphi) = \mathcal{W}_Q(\varphi) = Q$, включая граничные вершины $\varphi \equiv 0 \pmod Q$. Тождество Ньютона–Лейбница следует по индукции по $N$ из взаимного сокращения промежуточных слагаемых.
