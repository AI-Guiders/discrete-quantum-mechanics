---
type: Claim
title: "Рациональные двусторонние вилки для числа pi на ротаторе"
description: "Вписанные и описанные многоугольники на L^1-окружности и интерполяция Гюйгенса–Снеллиуса задают строго сходящуюся цепь рациональных вилок для числа pi."
status: stable
tags: [claim, theorem, math, pi, rational-brackets, huygens, book5]
domain: math
sort: M
osn_kind: Theorem
depends_on:
  - definitions/polar-rotator-zq.md
  - claims/26f-simpson-cubature-on-o2d.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T01:30:00Z"
---

Последовательность периметров вписанных $\pi_{\mathrm{in}}(n)$ и описанных $\pi_{\mathrm{out}}(n)$ $n$-угольников на окружности с удвоением числа сторон ($n = 8, 16, 32$) образует строгую монотонную цепь рациональных оценок:

$$
\pi_{\mathrm{in}}(8) = 2 < \pi_{\mathrm{in}}(16) = \frac{14}{5} < \pi_{\mathrm{in}}(32) < \pi_{\mathrm{out}}(32) < \pi_{\mathrm{out}}(16) = \frac{10}{3} < \pi_{\mathrm{out}}(8) = 4,
$$

а интерполяция Гюйгенса–Снеллиуса на $n = 16$ даёт рациональное приближение $\pi_{\mathrm{HS}}(16) = \frac{142}{45} \approx 3{,}1556$.
