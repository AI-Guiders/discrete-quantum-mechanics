---
type: Claim
title: "Проективная теория обращения сжимающих операторов и вронскиан потери по апертуре"
description: "Общая конструктивная теория обращения любого неотрицательного сжимающего оператора [w : d] in P^1(Z) (0 <= w <= d, d > 0): инволюция [w:d] -> [d:w] с полюсом [1:0] на ядре, полугруппа, инвариантность ядра, разрыв Тихонова в (0,0), оценка AM-GM и тождество вронскиана -W(L,D)(n) = lam_n lam_d d^(2n) w^(2n) (d^2 - w^2) >= 0."
status: stable
tags: [claim, theorem, projective, measurement, inverse, wronskian, regularization, constructive]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - definitions/circumferential-infinity-q.md
  - definitions/axial-infinity-t.md
file: "lean/Constructive/ProjectiveMeasurementInverse.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

Для произвольного неотрицательного сжимающего оператора с однородным символом $[w : d] \in \mathbb{P}^1(\mathbb{Z})$ ($0 \le w \le d$, $d > 0$):

1. **Проективная инволюция и полугруппа:** $\iota([w : d]) = [d : w]$ является инволюцией, а степени образуют полугруппу $[w^{N+M} : d^{N+M}] = [w^N w^M : d^N d^M]$ при $0 \le w^N \le d^N$.
2. **Инвариантность ядра:** для всех $N \ge 1$ выполнено $w^N = 0 \iff w = 0$, и на ядре инволюция $\iota$ даёт полюс $[1 : 0] = \infty_{\mathbb{P}^1}$.
3. **Проективный разрыв Тихонова в $(W, \lambda_n) = (0, 0)$:** при $\lambda_n = 0$ регуляризованный обратный совпадает с $[D : W]$ (стремясь к полюсу $[1 : 0]$), а при $W = 0$ — с $[0 : 1]$.
4. **Равномерная устойчивость и лестница:** $4 (\lambda_d W^2)(\lambda_n D^2) \le (\lambda_d W^2 + \lambda_n D^2)^2$ (AM–GM) и $d^M < d^{N+M}$ при $N \ge 1, d > 1$.
5. **Вронскиан потери по апертуре $N$:** для $\Pi_{\lambda, N} = [L_N : D_N]$ выполняется
   $$-W(L, D)(n) = \lambda_n \lambda_d \, d^{2n} w^{2n} (d^2 - w^2) \ge 0,$$
   со строгой положительностью на $0 < w < d$ и неподвижными точками $w = d$ (все $n$) и $w = 0$ ($n \ge 1$).
