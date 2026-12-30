---
type: Claim
title: "Торсионное препятствие в целочисленных когомологиях (модель механизма Атьи–Хирцебруха)"
description: "На минимальном комплексе 0 -> Z --0--> Z --(m*)--> Z -> 0 (m >= 2) класс [1] одновременно ненулевой в H^2(Z) и m-кручение (обнуляется при рационализации Z -> Q), а ни один элемент модуля без кручения не отображается на него инъективно."
status: stable
tags: [claim, theorem, hodge, torsion, cohomology, atiyah-hirzebruch, constructive]
domain: foundations
sort: M
osn_kind: Theorem
file: "lean/Constructive/HodgeTorsionObstruction.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

На минимальном целочисленном комплексе $0 \to \mathbb{Z} \xrightarrow{d_0 = 0} \mathbb{Z} \xrightarrow{d_1 = m\cdot(-)} \mathbb{Z} \to 0$ ($m \ge 2$):

1. $d_1 \circ d_0 = 0$, и в $H^2(\mathbb{Z}) = \mathbb{Z}/m\mathbb{Z}$ кограницы в точности совпадают с кратными $m$ (`isCoboundary m d ↔ m ∣ d`).
2. Образующая $[1]$ одновременно **$m$-кручение** ($m \cdot [1] = 0$) и **строго ненулевая** в $H^2(\mathbb{Z})$ ($m \nmid 1$; в частности для $m = 2$, $\mathbb{RP}^2$).
3. При рационализации ($\mathbb{Z} \to \mathbb{Q}$) любой класс $m$-кручения тождественно обнуляется.
4. Ни один ненулевой элемент модуля без кручения не отображается инъективно на $m$-кручение ($m a \ne 0$, но $\varphi(m a) = 0$ в $H^2(\mathbb{Z})$).

*(Моделирует алгебраический механизм торсионного препятствия; не строит само проективное многообразие Атьи–Хирцебруха и не решает рациональную гипотезу Ходжа.)*
