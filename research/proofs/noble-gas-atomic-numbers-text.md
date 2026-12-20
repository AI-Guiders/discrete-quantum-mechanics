---
type: Proof
title: "Вывод атомных номеров благородных газов из инвариантов O_2(3)"
description: "Последовательное суммирование ёмкостей периодов (2, 8, 8, 18, 18, 32, 32) и запись через инварианты кубооктаэдра."
status: stable
tags: [proof, text-proof, chemistry, periodic-table, noble-gases, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/noble-gas-atomic-numbers.md"
file: "lean/MtCarrier/MendeleevPeriodicTable.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
---

Последовательное замыкание периодов $(2, 8, 8, 18, 18, 32, 32)$ из [теоремы о подоболочках](../claims/atomic-subshells-spdf.md) даёт номера благородных газов через инварианты $|O_2(3)| = 12$, $|\square| = 6$, $|\triangle| = 8$, $N_\varphi = 13$ и $m = 9$: $\mathrm{He} = 2$, $\mathrm{Ne} = 10$, $\mathrm{Ar} = 12+6 = 18$, $\mathrm{Kr} = 6^2 = 36$, $\mathrm{Xe} = 6\cdot 9 = 54$, $\mathrm{Rn} = 6\cdot 13 + 8 = 86$, $\mathrm{Og} = 86 + 32 = 118$.
