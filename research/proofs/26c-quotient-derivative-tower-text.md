---
type: Proof
title: "Доказательство формулы высших разностных производных частного"
description: "Индуктивное сдвиговое тождество знаменателей G_n и строгая положительность знаменателя Вейерштрасса."
status: stable
tags: [proof, text-proof, derivative-tower, c-infinity, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26c-quotient-derivative-tower.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:30:00Z"
---

Из определения $G_n(x) = \prod_{j=0}^n g(x+j)$ следует сдвиговое соотношение:

$$
G_n(x + 1)\,g(x) = g(x + n + 1)\,G_n(x) = G_{n+1}(x).
$$

Подстановка этого равенства в $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x)$ выносит общий множитель $G_n(x)$ и даёт $N_{n+1}(x) G_n(x)$. Поскольку знаменатель Вейерштрасса строго положителен во всех точках кольца $\mathbb{Z}_{4Q}$, произведение $G_n(\varphi) > 0$ при любом $n \ge 0$.
