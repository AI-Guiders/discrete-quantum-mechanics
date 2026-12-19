---
type: Proof
title: "Текстовое доказательство отсутствия внешней памяти"
description: "Вывод из теоремы 01: любое запоминающее устройство, обменивающееся состояниями с U, уже входит в U."
status: stable
tags: [proof, text-proof, memory, closure, dqm]
domain: foundations
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/02a-no-external-memory.md"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:05:00Z"
---

# Текстовое доказательство отсутствия внешней памяти

1. Всякое устройство памяти, с которым система $\mathfrak{U}$ способна обмениваться состояниями (записывать или считывать данные), физически взаимодействует с $\mathfrak{U}$.
2. По [01](../claims/01-no-external-observer.md) любая физически взаимодействующая подсистема уже является частью $\mathfrak{U}$, а любая внешняя сущность $\mathcal{E}_{\mathrm{ext}} \notin \mathfrak{U}$ лежит в ядре проекции $\ker\Pi$ и даёт тождественно нулевой вклад во все физические потоки.
3. Следовательно, вся память, участвующая в эволюции, обязана размещаться внутри самой $\mathfrak{U}$.
