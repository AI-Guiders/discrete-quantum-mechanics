---
type: Proof
title: "Доказательство проективной теории обращения сжимающих операторов"
description: "Пошаговый вывод инволюции, полугруппы, инвариантности ядра, разрыва Тихонова, оценки AM-GM и вронскиана потери по апертуре n."
status: stable
tags: [proof, text-proof, projective, measurement, inverse, wronskian, constructive]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/projective-measurement-inverse.md"
file: "lean/Constructive/ProjectiveMeasurementInverse.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

1. **Инволюция и сжатие:** перестановка координат $(w, d) \mapsto (d, w)$ очевидно удовлетворяет $\iota(\iota(p)) = p$. Из $0 \le w \le d$ индукцией по $N$ получаем $0 \le w^N \le d^N$ (так как $w^{k+1} = w^k w \le d^k w \le d^k d = d^{k+1}$).
2. **Полугруппа и ядро:** из закона степеней $(w^{N+M}, d^{N+M}) = (w^N w^M, d^N d^M)$. Поскольку $\mathbb{Z}$ не имеет делителей нуля, для $N \ge 1$ равенство $w^N = 0$ эквивалентно $w = 0$, и тогда $\iota(0, d^N) = (d^N, 0) \sim [1 : 0]$ (так как $d^N \cdot 0 = 1 \cdot 0$).
3. **Разрыв Тихонова:** в однородных координатах $R = [\lambda_d D W : \lambda_d W^2 + \lambda_n D^2]$. При $\lambda_n = 0$ перекрёстное произведение $(\lambda_d D W) W = D (\lambda_d W^2)$ даёт эквивалентность $[D : W]$; при $W = 0$ имеем $[0 : \lambda_n D^2] \sim [0 : 1]$.
4. **Оценка AM–GM и лестница:** положив $A = \lambda_d W^2$, $B = \lambda_n D^2$, получаем $(A + B)^2 - 4AB = (A - B)^2 \ge 0$. При $d > 1$ и $N \ge 1$ имеем $d^N > 1$, откуда $d^M < d^N d^M = d^{N+M}$.
5. **Вронскиан потери:** для $L_n = \lambda_n d^{2n}$ и $D_n = \lambda_d w^{2n} + \lambda_n d^{2n}$ вычисляем
   $$-W(L, D)(n) = L_{n+1} D_n - L_n D_{n+1} = \lambda_n d^{2n+2}(\lambda_d w^{2n} + \lambda_n d^{2n}) - \lambda_n d^{2n}(\lambda_d w^{2n+2} + \lambda_n d^{2n+2}).$$
   Слагаемые $\lambda_n^2 d^{4n+2}$ сокращаются тождественно, остаётся $\lambda_n \lambda_d d^{2n} w^{2n} (d^2 - w^2)$. При $0 \le w \le d$ имеем $d^2 - w^2 \ge 0$ (и $> 0$ при $0 < w < d$); при $w = d$ или при $w = 0, n \ge 1$ произведение равно $0$. Машинная проверка: `lean/Constructive/ProjectiveMeasurementInverse.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).
