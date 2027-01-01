---
type: Proof
title: Вывод баланса дифференциации ядра и мантии планет
description: Пошаговая проверка арифметического баланса Z(Mg) + Z(Si) = 2 Z(Al) = Z(Fe) = 2 N_phi = 26 и Z(Ni) = 28, с явным разделением тождества и открытой геофизической гипотезы.
tags:
  - proof
  - text-proof
  - cosmology
  - planetogenesis
  - mantle
  - dqm
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
status: draft
domain: cosmology
sort: M
osn_kind: Proof
kind: Text
proves: next-steps/planetary-iron-mantle-differentiation.md
file: lean/MtCarrier/PlanetogenesisAllometry.lean
language: ru-RU
---

1. **Исходные инварианты носителя:** число узлов ядра кубооктаэдра $N_\phi = 1 + |O_2(3)| = 1 + 12 = 13$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md)), а удвоенное ядро равно $2 N_\phi = 26$.
2. **Атомные номера основных породообразующих элементов (ядро и мантия):**
   - железо: $Z(\mathrm{Fe}) = 26 = 2 N_\phi$;
   - магний и кремний (силикаты мантии): $Z(\mathrm{Mg}) = 12$, $Z(\mathrm{Si}) = 14$, их сумма:
     $$Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 12 + 14 = 26 = Z(\mathrm{Fe});$$
   - алюминий: $Z(\mathrm{Al}) = 13 = N_\phi$, откуда $2\,Z(\mathrm{Al}) = 26 = Z(\mathrm{Mg}) + Z(\mathrm{Si}) = Z(\mathrm{Fe})$;
   - никель (второй компонент железного ядра): $Z(\mathrm{Ni}) = 28 = 26 + 2 = 4 \cdot 7$.
3. **Статус (`draft`):** арифметические равенства точны и проверены в `lean/MtCarrier/PlanetogenesisAllometry.lean`; геофизический механизм, связывающий эти зарядовые равенства с гравитационной дифференциацией ядра и мантии (расплавление и плотность под давлением), в данной карточке не выведен и остаётся открытым шагом.
