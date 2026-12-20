---
type: Proof
title: "Доказательство моноида многовинтовых каскадов и вилки дрейфа"
description: "Ассоциативность верхнетреугольных матриц, подстановка коммутатора [M_odd, M_even] и индукция по длине слова."
status: stable
tags: [proof, text-proof, multiscrew, gear-monoid, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/29a-multiscrew-monoid-and-extremal-drift-envelope.md"
file: "books/book5-mathematics/ru/ch05.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Гомоморфизм $(P_{\mathrm{tot}}, Q_{\mathrm{tot}}, D_{\mathrm{tot}})$ следует из умножения верхнетреугольных матриц:

$$
\begin{pmatrix} P_2 & D_2 \\ 0 & Q_2 \end{pmatrix}\begin{pmatrix} P_1 & D_1 \\ 0 & Q_1 \end{pmatrix} = \begin{pmatrix} P_1 P_2 & Q_2 D_1 + P_1 D_2 \\ 0 & Q_1 Q_2 \end{pmatrix}.
$$

Подстановка коммутатора $M_{\mathrm{odd}}M_{\mathrm{even}} - M_{\mathrm{even}}M_{\mathrm{odd}} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ между матрицами левого и правого подслов $w_1, w_2$ даёт в правом верхнем углу произведение $P_{\mathrm{tot}}(L(w_1)) \cdot 1 \cdot Q_{\mathrm{tot}}(L(w_2)) \ge 1$, откуда экстремальные значения вилки достигаются при сортировке всех чётных и нечётных ступеней к концам слова.
