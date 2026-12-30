---
type: Proof
title: "Доказательство торсионного препятствия в H^2(Z) = Z/mZ"
description: "Пошаговый вывод ненулевости [1] в Z/mZ (m >= 2), обнуления при рационализации и запрета инъективного подъёма из модуля без кручения."
status: stable
tags: [proof, text-proof, hodge, torsion, cohomology, constructive]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/hodge-torsion-obstruction.md"
file: "lean/Constructive/HodgeTorsionObstruction.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

1. Тождество $d_1(d_0(x)) = m \cdot 0 = 0$ выполняется для всех $m, x \in \mathbb{Z}$. Равенство `isCoboundary m d` означает `∃ y, m * y = d`, что по определению эквивалентно `m ∣ d`.
2. Для $y = 1$ имеем $m \cdot 1 = m \cdot 1$, значит $m \cdot [1] = 0$ в $H^2(\mathbb{Z})$. Если же $m y = 1$ при $m \ge 2$, то при $y = 0$ получаем $0 = 1$, при $y \ge 1$ — $m y \ge m \ge 2 > 1$, при $y < 0$ — $m y \le 0 < 1$: противоречие.
3. При рационализации $c$ эквивалентен $0$, если существует $k \ge 1$ с $m \mid k c$; для $m$-кручения достаточно взять $k = m$.
4. Если $\varphi(m a) = m \varphi(a)$ является кограницей и $a \ne 0$, $m \ge 2$, то $m a \ne 0$ в $\mathbb{Z}$ (нет делителей нуля), но $\varphi(m a) = 0$ в $H^2(\mathbb{Z})$. Машинная проверка: `lean/Constructive/HodgeTorsionObstruction.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).
