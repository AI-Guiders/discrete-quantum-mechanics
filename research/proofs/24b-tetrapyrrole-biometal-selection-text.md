---
type: Proof
title: Вывод однозначного отбора шести биометаллов в клетках N_4 и Cys_2His_2
description: "Арифметическая проверка единственности Z in [0, 64) для хлорофилла (40), B12 (55), F430 (56), гема (70), FeS (42) и цинковых пальцев (76)."
tags:
  - proof
  - text-proof
  - biology
  - biometals
  - tetrapyrrole
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:50:00Z"
status: draft
domain: biology
sort: M
osn_kind: Proof
kind: Text
proves: next-steps/24b-tetrapyrrole-biometal-selection.md
file: book/sources/chapters/course/06-stage6-biology.tex
language: ru-RU
---

Тетрапиррольное кольцо из четырёх атомов азота имеет суммарный заряд $Z(N_4) = 4 \cdot 7 = 28$, а две молекулы диоксигена $O_2$ в гемоглобине дают $2 \cdot 8 = 16$. Для каждого биологического комплекса уравнение замыкания целевой оболочки однозначно определяет заряд металла $Z \in [0, 64)$:

1. хлорофилл (порог $\Delta\varphi_{\mathrm{disc}} - 1 = 40$, [11c](../claims/11c-a8-heisenberg-deadband-41.md)): $Z = 40 - 28 = 12$ ($\mathrm{Mg}$);
2. витамин $B_{12}$ (двухсферный шар $B_2 = 1 + 12 + 42 = 55$): $Z = 55 - 28 = 27 = 3^3$ ($\mathrm{Co}$);
3. кофермент $F_{430}$ (удвоенная оболочка $2 \cdot 28 = 56$): $Z = 56 - 28 = 28$ ($\mathrm{Ni}$);
4. оксигемоглобин ($K_P + |\square| = 70$) и кластер $\mathrm{FeS}$ ($S_2 = 42$): $Z = 70 - 28 - 16 = 26$ и $Z = 42 - 16 = 26$ ($\mathrm{Fe}$);
5. цинковый палец $\mathrm{ZnS_2N_2}$ ($K_P + |O_2(3)| = 76$, $Z(S_2N_2) = 32 + 14 = 46$): $Z = 76 - 46 = 30$ ($\mathrm{Zn}$).
