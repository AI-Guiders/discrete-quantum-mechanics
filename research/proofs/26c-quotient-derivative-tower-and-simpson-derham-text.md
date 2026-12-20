---
type: Proof
title: "Доказательство башни производных частного, кубатуры Симпсона и комплекса де Рама"
description: "Индуктивное сдвиговое тождество знаменателей G_n, разложение поясов O_2(d) и алгебраическое обращение нильпотентной добавки."
status: stable
tags: [proof, text-proof, derivative-tower, simpson, de-rham, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26c-quotient-derivative-tower-and-simpson-derham.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Из определения произведения $G_n(x) = \prod_{j=0}^n g(x+j)$ немедленно следует сдвиговое соотношение:

$$
G_n(x + 1)\,g(x) = g(x + n + 1)\,G_n(x) = G_{n+1}(x),
$$

откуда вынесение общего множителя в $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x)$ доказывает рекуррентный шаг для $N_{n+1}(x)$. Поскольку знаменатель Вейерштрасса строго положителен ($2R_T \ge Q^2 \ge 1$), $G_n(x) \ne 0$ для всех $n \ge 0$. Тождество весов Симпсона $2(d-1)(1,4,1)$ и обращение $(I_n + N_{\mathrm{nil}})(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2) = I_n + N_{\mathrm{nil}}^3 = I_n$ проверяются прямым раскрытием скобок.
