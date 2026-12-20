---
type: Claim
title: "Четыре режима нелинейной упругости на фазовом кольце Z/512Z"
description: "Разностная упругая реакция на Z/512Z делится на бездиссипативный коридор Гука (0..40), неупругое трение до пика Q_□ = 128, разупрочнение (129..255) и предел разрушения Паули (256)."
status: stable
tags: [claim, theorem, condensed-matter, elasticity, hooke, fatigue, z512, dqm]
domain: condensed-matter
sort: M
osn_kind: Theorem
depends_on:
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:05:00Z"
---

Для упругого сдвига фазы $d\varphi \in [0, 257]$ на кольце $\mathbb{Z}/512\mathbb{Z}$ выделяются четыре режима отклика:

1. **Бездиссипативный коридор Гука ($0 \le d\varphi < \Delta\varphi_{\mathrm{disc}} = 41$):** восстанавливающая сила линейна, внутреннее трение и циклическая усталость равны нулю.
2. **Неупругое внутреннее трение ($41 \le d\varphi \le Q_\square = 128$):** активация трения при $d\varphi = 41$ и достижение максимума прочности $S(128) = Q_\square = 128$ ($C(128) = 0$).
3. **Пост-пиковое разупрочнение ($128 < d\varphi < 256$):** убывание восстанавливающей силы с наклоном $-1$ вплоть до $1$ при $d\varphi = 255$.
4. **Предел Паули ($d\varphi = \Phi_{\mathrm{Pauli}} = 256$) и дислокация Бюргерса:** обнуление силы при $256$ и скачок ветви $q_e : 0 \to +1$ при $d\varphi = 257$.
