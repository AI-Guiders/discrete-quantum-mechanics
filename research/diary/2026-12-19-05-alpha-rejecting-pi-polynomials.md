---
type: Note
title: "2026-12-19: Почему отбросили полиномы от pi и вычет 1/(4pi) для α_fs"
description: "Отсечение ложных нумерологических совпадений при поиске постоянной тонкой структуры на решётке."
status: stable
tags: [diary, research-diary, alpha, pi-tower, dqm]
osn_kind: Observation
depends_on:
  - definitions/fine-structure-constant-m.md
book_ref: "book/sources/chapters/07-alpha.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:45:00Z"
---

# Почему отбросили полиномы от $\pi$ и вычет $1/(4\pi)$ для $\alpha_{\mathrm{fs}}$

При поиске постоянной тонкой структуры $\alpha_{\mathrm{fs}}$ главный соблазн — опереться на численные совпадения вроде $4\pi^3 + \pi^2 + \pi \approx 137{,}0363$ или комбинаторику граней $12 \cdot 13 - 8 - 12 + 1 = 137$. Оба выражения пришлось сознательно отсечь (`07-alpha.tex`, `rem:pi-tower`): первое расходится с эталоном на $\sim 2\ \mathrm{ppm}$, второе на $\sim 260\ \mathrm{ppm}$, и ни одно не выводится из баланса импульса на решётке.

Точно так же отпала попытка отождествить $\alpha_{\mathrm{fs}}$ с фазовым вычетом одного такта $r = \Delta\varphi_{\min}/(2\pi) = 1/(4\pi)$. Вычет $r$ отвечает за нормировку гауссова окна и входит в петлевую поправку Швингера $a_e^{(1)} = 2r\,\alpha_{\mathrm{fs}}$, но сам по себе не является долей кулоновского сцепления вихрей ([определение](../definitions/fine-structure-constant-m.md)).
