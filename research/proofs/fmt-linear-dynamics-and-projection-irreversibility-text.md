---
type: Proof
title: "Вывод линейной динамики ФМТ и вырождения прообраза 5184^(N^3)"
description: "Подсчёт операций на узел за такт на B_2(3) и числа неразличимых микросостояний при проекции M -> T."
status: stable
tags: [proof, text-proof, model-theory, fmt, complexity, dqm]
domain: model-theory
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/fmt-linear-dynamics-and-projection-irreversibility.md"
file: "docs/ru/books/book1-monograph/ch10.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:52:00Z"
---

1. На каждом такте в каждом узле $x$ выполняется фиксированное число локальных операций по $12$ соседям $O_2(3)$, не зависящее от объёма $V$ и числа тактов $N$, что даёт $T_{\mathrm{sim}}(V, N) = O(V \cdot N)$.
2. При нулевом отклике ворот на слое $\mathcal{T}$ прибор не различает $K_P = 64$ значений младших бит и $2\Delta\varphi_{\mathrm{disc}} - 1 = 81$ подпороговых сдвигов фазы от $-40$ до $+40$, что даёт $64 \cdot 81 = 5184$ неразличимых микросостояний на ячейку и $\ge 5184^{N^3}$ прообразов в кубе усреднения $N^3$.
