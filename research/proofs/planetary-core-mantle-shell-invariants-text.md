---
type: Proof
title: "Вывод оболочечных инвариантов ядер и мантий планет"
description: "Прямое суммирование атомных номеров планетарных льдов, силикатно-железной дифференциации и эвтектики S_2(3) = 42."
status: stable
tags: [proof, text-proof, cosmology, planetogenesis, dqm]
domain: cosmology
sort: M
osn_kind: Proof
kind: Text
proves: "claims/planetary-core-mantle-shell-invariants.md"
file: "lean/MtCarrier/PlanetogenesisAllometry.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:09:00Z"
---

Прямое суммирование атомных номеров по формульным единицам даёт:
- $Z(\mathrm{CH}_4) = 6 + 4 = 10$, $Z(\mathrm{NH}_3) = 7 + 3 = 10$, $Z(\mathrm{H}_2\mathrm{O}) = 2 + 8 = 10 = Z(\mathrm{Ne})$;
- $Z(\mathrm{N}_2) = 14$, $Z(\mathrm{CO}) = 6 + 8 = 14 = Z(\mathrm{Si})$;
- $Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 12 + 14 = 26 = 2 \cdot 13 = Z(\mathrm{Fe}) = 2\,Z(\mathrm{Al})$;
- $Z(\mathrm{FeS}) = 26 + 16 = 42$, $Z(\mathrm{NiSi}) = 28 + 14 = 42$, $Z(\mathrm{MgCO}_3) = 12 + 6 + 24 = 42 = N_{\mathrm{shell}}(2)$.
