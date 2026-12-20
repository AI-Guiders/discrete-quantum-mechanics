---
type: Proof
title: "Вывод кубического полинома причинного шара V_O2(3, T) и четырёх барьеров демона Лапласа"
description: "Суммирование сфер 1 + sum (10 k^2 + 2), принцип Дирихле на 72-битных ячейках, тождество 64 * 81 = 72^2 и оценка задержки на c_0."
status: stable
tags: [proof, text-proof, model-theory, laplace-demon, causal-cone, dqm]
domain: model-theory
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/four-causal-cone-inversion-barriers-laplace-demon.md"
file: "docs/ru/books/book1-monograph/ch10.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:40:00Z"
---

1. Суммируя координационные сферы кубооктаэдра $V_{O_2}(3, T) = 1 + \sum_{k=1}^T (10k^2 + 2) = 1 + 2T + \frac{10\,T(T+1)(2T+1)}{6} = \frac{10T^3 + 15T^2 + 11T + 3}{3}$, получаем $V_{O_2}(3, 1) = 13$ ($72 \cdot 13 = 936$ бит) и $V_{O_2}(3, 3) = 147$ ($72 \cdot 147 = 10\,584$ бит). Поскольку $V_{\mathrm{adv}} < V_{O_2}(3, T)$ и $B_2(3) = 72 > 0$, по принципу Дирихле отображение микросостояний шара в память демона неинъективно.
2. Число неразличимых состояний одной ячейки равно $64 \cdot (2 \cdot 41 - 1) = 8^2 \cdot 9^2 = 72^2 = 5184$.
3. Сигнал вдоль рёбер $O_2(3)$ распространяется не быстрее одного ребра за такт ($c_0$), поэтому за время доставки $\Delta t \ge T$ радиус причинного конуса возрастает до $T + \Delta t \ge 2T$, а необратимая склейка $7 \to 1$ даёт $7^3 = 343 > 147$ ветвей прообраза на глубине $T = 3$ (`book1-monograph/ch10.md` и `HardwarePhotovoltaics.lean`).
