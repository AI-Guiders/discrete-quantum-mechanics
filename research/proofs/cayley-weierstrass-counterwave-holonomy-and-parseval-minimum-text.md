---
type: Proof
title: "Конструктивный вывод замка интерференции Кэли, тождества вронскиана Коши–Римана и минимума Парсеваля"
description: "Разложение квадратичной формы I_q в сумму неотрицательных членов над Z, подстановка соотношений Коши–Римана и выделение полного квадрата Парсеваля."
status: stable
tags: [proof, text-proof, foundations, cayley-transform, counterwave-holonomy, parseval, book5, dqm]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/cayley-weierstrass-counterwave-holonomy-and-parseval-minimum.md"
file: "docs/ru/books/book5-mathematics/ch05.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T18:38:00Z"
---

1. Раскрытие скобок даёт $(c_0 + \delta)^2 - (c_0 - \delta)^2 = 4 c_0 \delta$ и $q(\mu_+^2 + \mu_-^2) + 2\mu_+\mu_-\mathcal{C}_q = q(\mu_+ - \mu_-)^2 + 2\mu_+\mu_-(q + \mathcal{C}_q)$. Поскольку $q > 0$, $\mu_+\mu_- > 0$ и $q + \mathcal{C}_q(\Delta\varphi) \ge 0$, сумма двух неотрицательных целых чисел равна нулю тогда и только тогда, когда оба слагаемых равны нулю: $\mu_+ = \mu_-$ ($4 c_0 \delta = 0 \iff \delta = 0$) и $\mathcal{C}_q(\Delta\varphi) = -q$ ($\Delta\varphi \equiv 2q \pmod{4q}$).
2. Подстановка $V_t = U_\delta$ и $U_t = -V_\delta$ даёт $U V_t - V U_t = U U_\delta + V V_\delta$. Дифференцирование с учётом $U_{\delta\delta} = -U_{tt}$ и $V_{\delta\delta} = -V_{tt}$ тождественно зануляет $\partial_t J_t + \partial_\delta J_\delta = U(V_{tt} + V_{\delta\delta}) - V(U_{tt} + U_{\delta\delta}) = 0$ и даёт $\partial_\delta J_t - \partial_t J_\delta = U_\delta^2 + V_\delta^2 + U_t^2 + V_t^2 = 2(U_\delta^2 + V_\delta^2) \ge 0$.
3. Выделение полного квадрата $\mu_+^2 + \mu_-^2 - 2\mu_+\mu_- = (\mu_+ - \mu_-)^2$ при $\Phi^2 > 0$ доказывает неотрицательность и единственность нуля $\mu_+ = \mu_-$ (`RiemannHolonomy.lean` и `book5-mathematics/ch05.md`).
