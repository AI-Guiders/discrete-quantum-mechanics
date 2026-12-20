---
type: Proof
title: "Вывод предела Паули и скачка дислокации Бюргерса"
description: "Вычисление S(256) = 0 и сдвинутого частного (dphi + 256) div 512 при переходе 256 -> 257."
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
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:23:00Z"
---

При $d\varphi = 256 = \Phi_{\mathrm{Pauli}}$ имеем $S(256) = 0$, $U_{\mathrm{el}}(1, 256) = 256$, а сдвинутое евклидово деление на $512$ даёт $q_e(256) = \lfloor(256 + 255)/512\rfloor = 0$. На следующем тике $d\varphi = 257$ остаток заворачивается в отрицательную полуплоскость, и частное скачком увеличивается на единицу: $q_e(257) = +1$.
