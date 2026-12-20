---
type: Proof
title: "Вывод несингулярного паулиевского ядра чёрной дыры"
description: "Прямой расчёт D_shell(64, 256) = 8192 и отношения D_shell(64, 0) / D_shell(64, 256) = 833."
status: stable
tags: [proof, text-proof, cosmology, black-hole, pauli-floor, dqm]
domain: cosmology
sort: M
osn_kind: Proof
kind: Text
proves: "claims/nonsingular-pauli-black-hole-core.md"
file: "lean/MtCarrier/NuclearShells.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:09:00Z"
---

При максимальной амплитуде $\mu = K_P = 64$ ($\mu^2 = 4096$) и $12$ соседях кубооктаэдра $O_2(3)$:
1. на полуобороте Паули $\Delta\varphi = 256$ имеем $C(256) = -128$, сырая сумма отрицательна, и обрезка $\max(\cdot, \varepsilon(3))$ фиксирует $D_{\mathrm{shell}}(64, 256) = \varepsilon(3) = 8192 > 0$;
2. при нулевом сдвиге $\Delta\varphi = 0$ имеем $C(0) = +128$, откуда $D_{\mathrm{shell}}(64, 0) = 8192 + 128 \cdot 4096 + 12 \cdot 128 \cdot 4096 = 8192 \cdot (1 + 64 + 768) = 8192 \cdot 833$, что даёт отношение $833 = 49 \cdot 17$.
