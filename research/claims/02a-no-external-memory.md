---
type: Claim
title: "02a. Отсутствие внешней памяти у физической природы"
description: "У природы U нет внешнего запоминающего устройства: любое взаимодействующее хранилище уже входит в U, а лежащее в ker(Pi) не может обмениваться состояниями."
status: stable
tags: [claim, theorem, memory, closure, dqm]
domain: foundations
sort: M
osn_kind: Theorem
depends_on:
  - claims/01-no-external-observer.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T16:40:00Z"
---

# 02a. Отсутствие внешней памяти у физической природы

## Утверждение

Физическая природа $\mathfrak{U}$ не имеет внешнего запоминающего устройства («внешнего буфера» вне $\mathfrak{U}$), в который можно записывать или из которого можно считывать состояния.

## Доказательство (`TextProof`)

1. Всякое устройство памяти, с которым система $\mathfrak{U}$ способна обмениваться состояниями (записывать или считывать данные), физически взаимодействует с $\mathfrak{U}$.
2. По [01](01-no-external-observer.md) любая физически взаимодействующая подсистема уже является частью $\mathfrak{U}$, а любая внешняя сущность $\mathcal{E}_{\mathrm{ext}} \notin \mathfrak{U}$ лежит в ядре проекции $\ker\Pi$ и даёт тождественно нулевой вклад во все физические потоки.
3. Следовательно, вся память, участвующая в эволюции, обязана размещаться внутри самой $\mathfrak{U}$.
