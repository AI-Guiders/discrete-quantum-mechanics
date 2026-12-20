---
type: Proof
title: "Текстовое доказательство дискретной унитарности A3"
description: "Сохранение полярных амплитуд и квадратичной нормы при действии одного 9-битного слова на Z_512."
status: stable
tags: [proof, text-proof, a3, unitarity, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/09b-a3-unitarity.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:50:00Z"
---

По замку Каталана $1 + 2^3 = 3^2 = 9$ ([03](../claims/03-catalan-equation.md)) и разрядности кольца $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) динамический канал ячейки за один такт передаёт одно групповое фазовое слово $\Phi \in \mathbb{Z}_{512}$.

В полярном представлении при вакуумном поле $\mu_c \ge 1$ ([09a](../claims/09a-a5-vacuum-floor.md)) действие фазового поворота $\Phi$ сдвигает только фазовые регистры $\varphi_c' \equiv \varphi_c + \Phi \pmod{512}$, оставляя обе амплитуды инвариантными ($\mu_0' = \mu_0$, $\mu_1' = \mu_1$). Следовательно, квадратичная норма состояния сохраняется точно:

$$
\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
$$
