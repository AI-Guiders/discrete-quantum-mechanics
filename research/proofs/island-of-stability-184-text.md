---
type: Proof
title: Вывод острова стабильности N_island = 184 из уранового переноса
description: Оболочечный баланс двухсферного переноса в реакции U-238 + U-238 и дефицит 8-9 нейтронов в реакциях с пучком Ca-48.
tags:
  - proof
  - text-proof
  - chemistry
  - nuclear-physics
  - island-of-stability
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
status: draft
domain: chemistry
sort: "M->T"
osn_kind: Proof
kind: Text
proves: predictions/island-of-stability-184.md
file: lean/MtCarrier/NuclearShells.lean
language: ru-RU
---

В ГЦК-решётке ([определение](../definitions/fcc-lattice.md)) первые три координационные сферы имеют ёмкости $S_1 = 12$, $S_2 = 42$, $S_3 = 92$, их сумма равна $146 = N(^{238}\mathrm{U})$. При слиянии двух ядер $^{238}_{92}\mathrm{U}_{146}$ и сбросе внутренних сфер $2(S_1 + S_2) = 108$ остаётся $2 \cdot 146 - 108 = 184 = 2\,S_3(3)$.
