---
type: Proof
title: "Вывод предела Паули и скачка дислокации Бюргерса"
description: "Пошаговый вывод S(256) = 0, U_el(1, 256) = 256 и разрыва частного ветви q_e(256) = 0 -> q_e(257) = +1."
status: stable
tags: [proof, text-proof, condensed-matter, elasticity, burgers-dislocation, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: "claims/pauli-fracture-ceiling-and-burgers-jump.md"
file: "lean/MtCarrier/MechanicsElasticity.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T19:15:00Z"
---

1. **Состояние на полуобороте Паули ($d\varphi = 256$):** на границе второго квадранта ($128 \le d\varphi \le 256$) кусочно-линейный ротатор принимает значения:
   $$C(256) = 128 - 256 = -128, \qquad S(256) = 256 - 256 = 0.$$
   Таким образом, поперечная восстанавливающая сила обращается в нуль, а упругая энергия $L^1$-потенциала достигает максимума $U_{\mathrm{el}}(1, 256) = Q_\square - C(256) = 128 - (-128) = 256$.
2. **Частное ветви до разрыва ($d\varphi = 256$):** сдвинутое евклидово деление на $N_{\mathrm{ring}} = 512$ (главный интервал $(-256, +256]$) даёт:
   $$q_e(256) = \left\lfloor \frac{256 + 255}{512} \right\rfloor = \left\lfloor \frac{511}{512} \right\rfloor = 0, \qquad r_e(256) = +256.$$
3. **Топологический скачок при $d\varphi = 257$:** на следующем тике числитель пересекает $512$:
   $$q_e(257) = \left\lfloor \frac{257 + 255}{512} \right\rfloor = \left\lfloor \frac{512}{512} \right\rfloor = +1, \qquad r_e(257) = 257 - 512 = -255.$$
   Остаток $r_e$ скачком переходит в отрицательную полуокружность, а рёберное частное $q_e$ увеличивается ровно на $+1$, что фиксирует единичный квант дислокации Бюргерса. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.
