---
type: Claim
title: "20c. Две поперечные поляризации гравитационных волн (+, x)"
description: "Из |square| = d(d+1)/2 = 6 компонент симметричного тензора h_ij сохранение импульса исключает d = 3 продольные моды, а несжимаемость A_3 и жёсткость K_P исключают след Tr(h) = 0, оставляя N_GW = 2 поляризации."
status: stable
tags: [claim, theorem, gravity, gravitational-waves, polarizations, dqm]
domain: gravity
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/09b-a3-unitarity.md
  - claims/11a-a7-density-ceiling.md
book_ref: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T00:35:00Z"
---

# 20c. Две поперечные поляризации гравитационных волн ($+, \times$)

## Утверждение

Число независимых физических поляризаций гравитационной волны в сорте $\mathcal{T}$ равно ровно двум поперечным бесследовым модам ($+, \times$):

$$
N_{\mathrm{GW}} = |\square| - d - 1 = 6 - 3 - 1 = 2.
$$

## Доказательство (`TextProof`)

1. Пространственный симметричный тензор деформации $h_{ij}$ в размерности $d = 3$ имеет $|\square| = d(d + 1)/2 = 6$ независимых компонент (по числу квадратных граней кубооктаэдра $O_2(3)$).
2. Закон сохранения импульса $\operatorname{div}\boldsymbol{\pi} = 0$ накладывает $d = 3$ связей поперечности, исключая продольные моды.
3. Унитарная несжимаемость океана ($A_3$, [09b](09b-a3-unitarity.md)) и потолок жёсткости $K_P$ ($A_7$, [11a](11a-a7-density-ceiling.md)) запрещают однородное сжатие волнового фронта, фиксируя условие бесследовости $\operatorname{Tr}(h^{\mathrm{wave}}) = 0$ ($-1$ скалярная мода). Остаётся $6 - 3 - 1 = 2$ поперечные поляризации.
