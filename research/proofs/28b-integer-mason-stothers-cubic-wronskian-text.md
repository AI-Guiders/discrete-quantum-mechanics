---
type: Proof
title: "Доказательство калибровочной инвариантности кубического вронскиана"
description: "Сокращение калибровочного параметра t в w_x beta(t) - w_y alpha(t) и полиномиальное раскрытие det W_MS."
status: stable
tags: [proof, text-proof, mason-stothers, cubic-wronskian, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/28b-integer-mason-stothers-cubic-wronskian.md"
file: "books/book5-mathematics/ru/ch04.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

При подстановке $\alpha(t)$ и $\beta(t)$ слагаемые с параметром $t$ взаимно сокращаются: $w_x(t w_y) - w_y(t w_x) = 0$, оставляя $d_{\mathrm{Bez}} Z^2$. Умножение на $(X Y)^2$ и подстановка $A = \widetilde{A}X^3$, $B = \widetilde{B}Y^3$ дают $W^*(t) = d_{\mathrm{Bez}}(X^2 Y^2 Z^2)$ и $d_{\mathrm{Bez}}(A B C) = R_{\mathrm{full}} W^*(t)$. Тождество для $-\det\mathcal{W}_{\mathrm{MS}}$ проверяется прямым раскрытием в $\mathbb{Z}$.
