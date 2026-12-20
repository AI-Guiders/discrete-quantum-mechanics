---
type: Proof
title: "Доказательство мощности нуклеосомы B_3 = 147 и несовпадения с 10k^2 + 2"
description: "Суммирование 1 + 12 + 42 + 92 = 147 через задачу координационной сферы и сравнение остатков по модулю 10."
status: stable
tags: [proof, text-proof, biology, nucleosome, caspar-klug, dqm]
domain: biology
sort: M
osn_kind: Proof
kind: Text
proves: "claims/24c-chromatin-nucleosome-147-and-capsids.md"
file: "book/sources/chapters/course/06-stage6-biology.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:50:00Z"
---

По решению задачи [числа узлов координационной сферы кубооктаэдра](../problems/cuboctahedron-shell-capacity-10k2-2.md) ёмкость $k$-й оболочки равна $S_k(3) = 10k^2 + 2$ ($S_1 = 12$, $S_2 = 42$, $S_3 = 92$). Суммирование по центральному узлу и первым трём сферам даёт:

$$
B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2.
$$

Для любого натурального $k \in \mathbb{N}$ последняя десятичная цифра числа $S_k = 10k^2 + 2$ равна $2$, тогда как у $B_3(3) = 147$ она равна $7$:

$$
(10k^2 + 2) \bmod 10 = 2 \ne 7 = 147 \bmod 10.
$$

Следовательно, ни при каком $k \in \mathbb{N}$ оболочка вирусного капсида Каспара–Клуга не совпадает с $147$.
