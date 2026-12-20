---
type: Proof
title: "Вывод разбиения 8 + 13 = 21 и эквивалентности Каталана для второй сферы S_2(d)"
description: "Проверка равенства (d - 1)(2^d + 1 + 2d(d - 1)) = (2d(d - 1) - (d - 1))(d - 1)^2 + (d - 1) при 1 + 2^d = d^2."
status: stable
tags: [proof, text-proof, genetics, rumer, catalan, dqm]
domain: genetics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/rumer-21-classes-second-shell-catalan-equivalence.md"
file: "docs/ru/books/book1-monograph/ch07.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:05:00Z"
---

1. Для произвольного $d \ge 2$ имеем $|\triangle(d)| = 2^d$, $|O_2(d)| = 2d(d-1)$, $N_\varphi(d) = 1 + 2d(d-1)$ и целочисленный множитель $(c_0/c)^2 = d - 1$.
2. Подстановка $k = d - 1$ в формулу координационной сферы `cuboctShellSizeOp` даёт $S_{d-1}(d) = \bigl(2d(d-1) - (d-1)\bigr)(d-1)^2 + (d-1) = (d-1)\bigl((2d-1)(d-1)^2 + 1\bigr)$.
3. Сокращая общий положительный множитель $(d - 1)$ в равенстве $(d - 1)\bigl(2^d + 1 + 2d(d - 1)\bigr) = S_{d-1}(d)$, получаем:

$$
1 + 2^d = (2d - 1)(d - 1)^2 + 1 - 2d(d - 1) = (d - 1)(2d^2 - 5d + 1) + 1.
$$

При $d = 3$ обе части равны $9 = 3^2$ ($2 \cdot (8 + 13) = 42 = S_2(3)$), тогда как при $d = 2$ имеем $9 \ne 4$ и при $d = 4$ — $17 \cdot 3 \ne 192$ (`Теорема 7.2(3)` и `OntogenyMutagenesis.lean`).
