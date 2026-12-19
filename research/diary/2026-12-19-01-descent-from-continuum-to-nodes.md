---
type: Note
title: "2026-12-19: Почему проваливается лобовая дискретизация и откуда берётся конечный регистр"
description: "Первый шаг спуска: отказ от дискретизации дифференциальных уравнений на кубической сетке в пользу замкнутой системы без внешней памяти и конечного регистра."
status: stable
tags: [diary, research-diary, foundations, discretisation, dqm]
osn_kind: Observation
depends_on:
  - claims/01-no-external-observer.md
  - claims/02a-no-external-memory.md
  - claims/02b-finite-cell-register.md
  - claims/02c-reversible-two-step-evolution.md
book_ref: "book/sources/chapters/00-axiom-rationale.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:45:00Z"
---

# Почему проваливается лобовая дискретизация и откуда берётся конечный регистр

Идея ядра началась не с попытки «оцифровать» готовые уравнения Максвелла или Шрёдингера на кубической сетке. Такая лобовая дискретизация сразу упирается в три тупика: численную диссипацию, потерю вращательной изотропии по осям и скрытое предположение, будто в каждой точке пространства хранится вещественное число с бесконечной разрядностью.

Когда мы убрали из картины внешний компьютер с бесконечной памятью и внешнего наблюдателя вне системы ([01](../claims/01-no-external-observer.md), [02a](../claims/02a-no-external-memory.md)), правило оказалось жёстким: локальный узел обязан обходиться конечным регистром $\mathbb{Z}_{2^m}$ ([02b](../claims/02b-finite-cell-register.md)), а шаг эволюции — быть обратимой биекцией без резервуара сброса ([02c](../claims/02c-reversible-two-step-evolution.md)).
