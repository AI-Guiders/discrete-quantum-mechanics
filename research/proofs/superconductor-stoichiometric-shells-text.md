---
type: Proof
title: Вывод оболочечных зарядовых замыканий сверхпроводников и сплавов
description: Пошаговый подсчёт суммарных атомных зарядов формульных единиц TiNi, MgB2, CuO2, CaCuO2 и FeS и сопоставление с оболочками носителя.
tags:
  - proof
  - text-proof
  - condensed-matter
  - superconductivity
  - alloys
  - dqm
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
status: draft
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: next-steps/superconductor-stoichiometric-shells.md
file: lean/MtCarrier/SuperconductorBioCad.lean
language: ru-RU
---

1. **Прямой подсчёт суммарных атомных номеров по формульным единицам:**
   - нитинол $\mathrm{TiNi}$: $Z(\mathrm{Ti}) + Z(\mathrm{Ni}) = 22 + 28 = 50 = 2 \cdot 25$;
   - диборид магния $\mathrm{MgB}_2$: $Z(\mathrm{Mg}) + 2\,Z(\mathrm{B}) = 12 + 2 \cdot 5 = 12 + 10 = 22 = Z(\mathrm{Ti})$;
   - медно-кислородная плоскость $\mathrm{CuO}_2$: $Z(\mathrm{Cu}) + 2\,Z(\mathrm{O}) = 29 + 2 \cdot 8 = 29 + 16 = 45 = 9 \cdot 5$;
   - фрагмент купрата $\mathrm{CaCuO}_2$: $Z(\mathrm{Ca}) + Z(\mathrm{CuO}_2) = 20 + 45 = 65 = 64 + 1 = K_P(3) + \mu_{\mathrm{vac}}$;
   - сульфид железа $\mathrm{FeS}$: $Z(\mathrm{Fe}) + Z(\mathrm{S}) = 26 + 16 = 42 = 10 \cdot 2^2 + 2 = S_2(3)$.
2. **Статус (`draft`):** все арифметические равенства точны и проверены в `lean/MtCarrier/SuperconductorBioCad.lean`. Связь этих зарядовых сумм с критической температурой сверхпроводимости $T_c$, электрон-фононной константой и куперовским спариванием в данной карточке не выведена и требует отдельной динамической модели.
