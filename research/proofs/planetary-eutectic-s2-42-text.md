---
type: Proof
title: Вывод эвтектик планетных ядер на второй сфере S_2(3) = 42
description: Пошаговый подсчёт суммарных атомных номеров формульных единиц FeS, NiSi и MgCO3 и их совпадение с ёмкостью второй координационной сферы ГЦК S_2(3) = 42.
tags:
  - proof
  - text-proof
  - cosmology
  - planetogenesis
  - eutectic
  - dqm
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
status: draft
domain: cosmology
sort: M
osn_kind: Proof
kind: Text
proves: next-steps/planetary-eutectic-s2-42.md
file: lean/MtCarrier/PlanetogenesisAllometry.lean
language: ru-RU
---

1. **Ёмкость второй координационной сферы ГЦК:** по формуле $S_k(3) = 10 k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)) при $k = 2$ имеем:
   $$S_2(3) = 10 \cdot 2^2 + 2 = 10 \cdot 4 + 2 = 42.$$
2. **Поэлементное суммирование атомных номеров формульных единиц:**
   - сульфид железа $\mathrm{FeS}$: $Z(\mathrm{Fe}) + Z(\mathrm{S}) = 26 + 16 = 42$;
   - силицид никеля $\mathrm{NiSi}$: $Z(\mathrm{Ni}) + Z(\mathrm{Si}) = 28 + 14 = 42$;
   - карбонат магния $\mathrm{MgCO}_3$: $Z(\mathrm{Mg}) + Z(\mathrm{C}) + 3\,Z(\mathrm{O}) = 12 + 6 + 3 \cdot 8 = 18 + 24 = 42$.
3. **Статус (`draft`):** все три суммы точно совпадают с $S_2(3) = 42$ (проверено в `lean/MtCarrier/PlanetogenesisAllometry.lean`). Динамический вывод самих температур эвтектики и растворимости примесей при давлениях планетных ядер остаётся открытым шагом.
