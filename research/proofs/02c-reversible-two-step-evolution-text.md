---
type: Proof
title: "Текстовое доказательство обратимости и двухтактовости эволюции"
description: "Биективность шага из отсутствия резервуара сброса стёртых бит и необходимость двух тактов (t - 1, t) для задания скорости."
status: stable
tags: [proof, text-proof, reversibility, two-step, dqm]
domain: foundations
sort: M
osn_kind: Proof
proof_kind: TextProof
proves: "claims/02c-reversible-two-step-evolution.md"
book_ref: "books/book1-monograph/ru/sections/ch02/s02_no_external_memory_theorem.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T01:05:00Z"
---

# Текстовое доказательство обратимости и двухтактовости эволюции

1. В силу [02b](../claims/02b-finite-cell-register.md) число состояний ячейки конечно. Необратимое схлопывание двух различных состояний в одно требует стирания минимум одного бита информации.
2. По [02a](../claims/02a-no-external-memory.md) внешнего резервуара для сброса стёртых битов не существует; следовательно, шаг эволюции является биекцией на пространстве состояний и точно обратим во времени.
3. Поскольку состояние одного такта фиксирует лишь текущую фазу, для задания скорости (разности фаз) без обращения к внешней памяти необходимы и достаточны два последовательных такта $(t - 1, t)$.
