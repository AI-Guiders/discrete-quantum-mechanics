---
type: Proof
title: "Вывод корпускулярно-волнового дуализма из сдвинутого деления на 512"
description: "Единственность сдвинутого деления delta = 512 q + r на (-256, 256] и разбор трёх режимов q ∈ {-1, 0, +1}."
status: stable
tags: [proof, text-proof, quantum-dynamics, wave-particle-duality, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/wave-particle-duality-quotient-remainder.md"
file: "lean/MtCarrier/HolonomyMaxwell.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T05:40:00Z"
---

Для сдвинутого евклидова деления $q(\delta) = \lfloor (\delta + 255) / 512 \rfloor$ и $r(\delta) = \delta - 512\,q(\delta)$:
1. при $\delta \in (-256, 256]$ имеем $q(\delta) = 0$ и $r(\delta) = \delta$ (чисто волновой режим без переброса ветви);
2. при $\delta > 256$ имеем $q(\delta) = +1$ и $r(\delta) = \delta - 512 \in (-256, 0]$;
3. при $\delta \le -256$ имеем $q(\delta) = -1$ и $r(\delta) = \delta + 512 \in (0, 256]$.

Сумма по контуру $\sum_{e \in \partial f} r(\delta_e) = -512 \sum_{e \in \partial f} q(\delta_e) = 512\,n_f$ ([12a](../claims/12a-a10-flux-quantization.md)) связывает волновую циркуляцию с целым корпускулярным квантом потока.
