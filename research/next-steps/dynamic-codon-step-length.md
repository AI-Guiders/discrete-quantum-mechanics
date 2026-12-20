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
  - claims/kraft-mcmillan-variable-step-codon-surgery.md
  - next-steps/claude-conjectures-catalog1.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:45:00Z"
---

В каноническом коде длина кодона равна $d = 3$, тогда как в нестандартных генетических системах (и в гипотезах **II, VII, XII, XV, XX, XXI, XXIII, XL** Catalog I) наблюдаются устойчивые режимы чтения по $2$ (`CU`), $4$ (`CGGN`, `UAG+1`, `C+GGG`) и $5$ (`UUACC`) нуклеотидов.

## Закрытое алгебраическое ядро и оставшийся биофизический шаг

1. **Закрыто в сорте $\mathcal{M}$ ([теорема о перестройках Крафта–Макмиллана](../claims/kraft-mcmillan-variable-step-codon-surgery.md)):** переходы $3 \to 2$ (только на $8$ нерасщеплённых стеблях Октета I Румера, включая `CU`), $3 \to 4$ и $4 \to 5$ тождественно сохраняют насыщенную четверичную меру Крафта $\mathcal{K}_{1024}(\mathcal{C}) = \sum 4^{5 - \Delta L} = 1024$ и обратимое беспрефиксное декодирование каждого $5$-буквенного окна $\mathbb{Z}_4^5$ без внешних маркеров рамки.
2. **Открытый биофизический шаг (причина статуса `draft`):** требуется вывести механический порог рибосомной транслокации в сорте $\mathcal{M} \to \mathcal{T}$ — каким образом локальная пауза редкой/стоп-тРНК и импеданс нижележащей шпильки/псевдоузла мРНК физически переключают шаг храповика рибосомы с $\Delta L = 3$ на $\Delta L \in \{2, 4, 5\}$.
