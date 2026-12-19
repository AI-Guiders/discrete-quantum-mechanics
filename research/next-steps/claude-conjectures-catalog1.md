---
type: Claim
title: "Сверка DQM с Catalog I (Claude Conjectures: генетические коды и сплайсинг)"
description: "Полный срез по 44 гипотезам Chapter I и Chapter III (conjectures.claude.com): 5/5 расщеплений 3-й позиции в Октете II Румера, окна сплайсинга [12, 42] и пограничные случаи для проверки."
status: draft
tags: [next-steps, hypothesis, claude-conjectures, genetics, splicing]
domain: biology
sort: M
osn_kind: Hypothesis
depends_on:
  - claims/z4-rumer-synonymy-14-of-16.md
  - claims/splicing-branch-window-12-42.md
source_url: "https://conjectures.claude.com/genome-gazing"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:45:00Z"
---

# Сверка с Catalog I (Claude Conjectures)

Рабочая гипотеза и полный срез по внешнему каталогу `conjectures.claude.com` (Catalog I: *Genome Gazing*, декабрь 2026) — до лабораторной проверки этих кандидатов.

## 1. Chapter I (`genetic-codes`, все 44 гипотезы)

- **Расщепление синонимичной пары 3-й позиции ($b_3 \oplus 1$) — 5 из 5 в Октете II Румера:**
  1. **I** (`GAA / GAG` → 23rd AA / Glu, `GA*`, $s=11 \leftrightarrow 4$ `CU*`)
  2. **XI** (`AGU / AGC` → Ser / Arg, `AG*`, $s=14 \leftrightarrow 1$ `UC*`)
  3. **XVI** (`UGU / UGC` → Cys / Trp, `UG*`, $s=2 \leftrightarrow 13$ `AC*`; авторы отмечают потолок до $+8$ слотов)
  4. **XXV** (`AAA / AAG` → разные формы Lys, `AA*`, $s=15 \leftrightarrow 0$ `UU*`)
  5. **XXXII** (`CAG / CAA` → Glu / Gln, `CA*`, $s=7 \leftrightarrow 8$ `GU*`)
  Среди всех 44 гипотез зафиксировано **0** расщеплений пары $b_3 \leftrightarrow b_3 \oplus 1$ в Октете I.
- **Прямые маркеры Октета I и витка B-ДНК:**
  - **XXIII** (`CU` как 2-буквенный кодон Thr): стебель `CU*` ($s=4$) лежит в 4-кратно вырожденном Октете I, где 3-я буква не несёт смысла.
  - **XXII** (шаг метилирования CpG 9–10 оснований): совпадает с одним витком $n_{\mathrm{turn}} = |O_2(3)| - 2 = 10$ / $h_{\mathrm{stack}} = 9$.
- **Пограничный случай для отслеживания:**
  - **XXVIII** (`ACA` → цистеат): `AC*` ($s=13$) относится к Октету I (в описании указано переназначение кодона `ACA`, не описано как расщепление пары `U/C`).

## 2. Chapter III (`splicing`, #1–35)

- **III.V** (Asgard archaea): сегменты длиной **~30 nt** ($S_2(3) - S_1(3) = 42 - 12 = 30$).
- **III.XII** (testate amoebae): сайт связывания на **16–18 nt** выше точки редактирования ($[16, 18] \subset [12, 42]$).
- **III.XVI** (*Toxoplasma gondii*): минимальная длина целого интрона снижается до **50–70 nt** ($42 + 12 = 54$).
- **III.VII** (kinetoplastid): вставки G/I почти всегда чётные ($2k$).

## 3. Chapter II, V, VI, VII, VIII (дополнительные пересечения с DQM)

- **Фолдинг белка за линейное время (проверка парадокса Левинталя, `06-stage6-biology.tex`):**
  - **VII.VI** (копеподы, `BEING TESTED`): простая зеркальная симметрия цистеинов в последовательности однозначно задаёт общую укладку длинной $\beta$-шпильки.
  - **VII.V** (морская бактерия, `BEING TESTED`): тубулины сворачиваются без эукариотического шаперонина CCT.
- **Дискретные шаги $7$ и кодовая периодичность:**
  - **VI.VII** (некультивируемые ДНК-вирусы): организация участков генома шагом в **$7$ п.н.** и длины кассет, кратные $7$ ($d_{\mathrm{out}}(V) = 7$).
  - **II.VII / II.X / II.XVI:** белки распознавания ДНК с кодом $1, 2$ основания или $3$ кодона на повтор.
- **Макро-фазовая физика мозга:**
  - **VIII.XII:** прямое фазовое смещение МРТ магнитными полями нейронных токов во время медленного сна (к модели фазовых спайков коры).
- **Иммунные / соматические перестройки и длинные пептиды:**
  - **VIII.IV:** 42-остаточный пептид ($S_2(3) = 42$), полностью сохранённый у позвоночных.
