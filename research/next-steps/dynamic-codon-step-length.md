---
type: Claim
title: "Динамика сдвига шага чтения кодона (2, 4, 5 оснований) на автомате"
description: "Открытый шаг: вывести в рамках O_2(3) x Z_512 переключение длины шага чтения кодона с d = 3 на 2 (CU), 4 (CGGN, UAG+1) и 5 (UUACC)."
tags:
  - next-steps
  - hypothesis
  - genetics
  - frameshift
  - quadruplet-codons
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:45:00Z"
status: draft
domain: genetics
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - claims/z4-rumer-synonymy-14-of-16.md
  - claims/kraft-mcmillan-variable-step-codon-surgery.md
  - next-steps/claude-conjectures-catalog1.md
  - claims/codon-stem-hbond-stability-and-rumer-threshold.md
language: ru-RU
---

В каноническом коде длина кодона равна $d = 3$, тогда как в нестандартных генетических системах (и в гипотезах **II, VII, XII, XV, XX, XXI, XXIII, XL** Catalog I) наблюдаются устойчивые режимы чтения по $2$ (`CU`), $4$ (`CGGN`, `UAG+1`, `C+GGG`) и $5$ (`UUACC`) нуклеотидов.

## Что закрыто в сорте $\mathcal{M}$ и что остаётся открытым в $\mathcal{M} \to \mathcal{T}$

1. **Закрыто — префиксная обратимость ([перестройки Крафта–Макмиллана](../claims/kraft-mcmillan-variable-step-codon-surgery.md)):** переходы $3 \to 2$ (на Октете I Румера), $3 \to 4$ и $4 \to 5$ сохраняют четверичную меру Крафта $\mathcal{K}_{1024}(\mathcal{C}) = 1024$ и обратимый беспрефиксный разбор каждого окна $\mathbb{Z}_4^5$.
2. **Закрыто — дуплексно-стекинговый порог стебля и седло срыва ([порог устойчивости стебля](../claims/codon-stem-hbond-stability-and-rumer-threshold.md)):** функционал $J(b_1, b_2) = (H_{\mathrm{stem}} - 4) + (1 - b_{2,\mathrm{ring}})$ ($J(s) + J(\mathcal{R}(s)) \equiv 3$) строго отделяет удерживающие двухбуквенный шаг стебли Октета I ($J \ge 2$, включая `CU` с $J = 2$) от скользких стеблей Октета II ($J \le 1$, включая `UU` / `UA` с $H_{\mathrm{stem}} = 4$ в `UUACC` и `UAG+1`), а добавление четвёртого кванта задержки перебрасывает фазу через седло $3 \cdot 41 = 123 < 128 < 164 = 4 \cdot 41$.
3. **Открытый молекулярный шаг в $\mathcal{M} \to \mathcal{T}$ (причина сохранения статуса `draft`):**
   - абсолютный баланс энергии транслокации EF-G$\cdot$GTP ($2 E_{\mathrm{HB}}$) против барьера рибосомы ($3 E_{\mathrm{HB}}$) и расплетания GC-шпильки опирается на гипотезу кванта $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}}/63$ (`24a`, статус `draft`);
   - выбор знака и величины сдвига ($-1$ при натяжении через $11\text{–}14$-нуклеотидный спейсер до входной поры хеликазы uS3/uS4/uS5 против $+1 / +2$ при конкуренции редкой/супрессорной тРНК с расширенной $8\text{–}9$-нуклеотидной антикодоновой петлёй и факторов терминации RF1/RF2) требует явной геометрической модели рибосомного канала.
