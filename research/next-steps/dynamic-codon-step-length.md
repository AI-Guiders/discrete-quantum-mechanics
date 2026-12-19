---
type: Claim
title: "Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате"
description: "Открытый шаг: вывести в рамках O_2(3) x Z_512 переключение длины шага чтения кодона с d = 3 на 2 (CU), 4 (CGGN, UAG+1) и 5 (UUACC)."
status: draft
tags: [next-steps, hypothesis, genetics, frameshift, quadruplet-codons]
domain: genetics
sort: M
osn_kind: Hypothesis
depends_on:
  - claims/z4-rumer-synonymy-14-of-16.md
  - next-steps/claude-conjectures-catalog1.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:45:00Z"
---

# Динамика сдвига шага чтения кодона ($3 \to 2, 4, 5$)

## Постановка

В каноническом выводе длина кодона равна $d = 3$. При этом в реальных биологических системах (и в гипотезах **II, VII, XII, XV, XX, XXI, XXIII, XL** Catalog I) наблюдаются устойчивые режимы чтения по 2 (`CU`), 4 (`CGGN`, `UAG+1`, `C+GGG`) и 5 (`UUACC`) нуклеотидов.

## Что нужно вывести

1. Показать, каким образом локальный сдвиг/пауза шага на решётке переключает триплетный шаг ($d=3$) на дублет ($2$, допустимый в Октете I) или на $4$–$5$-нуклеотидный сдвиг без нарушения обратимости.
2. Зафиксировать результат в отдельном `claims/` и формализовать в `lean/MtCarrier/`.
