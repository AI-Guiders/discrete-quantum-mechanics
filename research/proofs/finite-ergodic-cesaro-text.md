---
type: Proof
title: "Доказательство конструктивной оценки Чезаро и запрета глобальной транзитивности"
description: "Пошаговый вывод неравенства |P*S(T) - T*S(P)| <= 2*P*r*M, оценки разности двух орбит и индуктивного запрета достижимости при наличии инварианта."
status: stable
tags: [proof, text-proof, ergodic, cesaro, invariant, constructive]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/finite-ergodic-cesaro.md"
file: "lean/Constructive/FiniteErgodicCesaro.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T18:30:00Z"
---

1. По определению `periodicWindowSum orbit k r = k * S(P) + S_r`, где $S_r$ — сумма первых $r$ элементов орбиты. При $r = 0$ имеем $S_0 = 0$, откуда $S(kP) = k \cdot S(P)$.
2. Подставляя $T = k P + r$, члены $k P \cdot S(P)$ сокращаются тождественно:
   $$P \cdot S(T) - T \cdot S(P) = P \cdot S_r - r \cdot S(P).$$
   Из оценок $|S_r| \le r M$ и $|S(P)| \le P M$ (доказываются индукцией по длине через `iabs_bounds` и `max`) по неравенству треугольника получаем $|P S_r - r S(P)| \le P r M + r P M = 2 P r M$.
3. Для двух орбит $o_1, o_2$ с общим $T$ умножаем первое неравенство на $P_2$, второе — на $P_1$ и вычитаем. При $P_2 S_1 = P_1 S_2$ слагаемые $P_2 T S_1$ и $P_1 T S_2$ сокращаются, оставляя $|P_1 P_2 (S_T(o_1) - S_T(o_2))| \le 2 P_1 P_2 (r_1 M_1 + r_2 M_2)$.
4. Для любого инварианта $I(g(z)) = I(z)$ индукцией по $t$ получаем $I(g^t(x)) = I(x)$. Если бы нашлось $g^t(x) = y$, мы получили бы $I(x) = I(y)$ вопреки посылке. Машинная проверка: `lean/Constructive/FiniteErgodicCesaro.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).
