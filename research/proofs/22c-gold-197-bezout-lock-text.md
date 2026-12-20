---
type: Proof
title: Проверка тождеств Безу для золота 197_79 Au_118 на Z_512
description: "Прямая арифметическая проверка 197 * 13 - 5 * 512 = 1, 417 * 97 - 79 * 512 = 1 и разности 197 - 79 = 118."
tags:
  - proof
  - text-proof
  - chemistry
  - gold-197
  - bezout
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T16:10:00Z"
status: draft
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: next-steps/22c-gold-197-bezout-lock.md
file: book/sources/chapters/course/05-stage5-chemistry.tex
language: ru-RU
---

Поскольку $\gcd(13, 512) = 1$ и $\gcd(97, 512) = 1$ ($N_\varphi = 13$ из [17a](../claims/17a-c13-clique-atlas-k4-k5.md), $\hat M = 97$ из [15a](../claims/15a-coulomb-force-channels-m97.md), $N_{\mathrm{ring}} = 512$ из [04a](../claims/04a-z512-phase-ring.md)), линейные диофантовы уравнения Безу на кольце $\mathbb{Z}_{512}$ разрешимы однозначно по модулю $512$.

Прямая подстановка проверяет оба тождества:

$$
197 \cdot 13 - 5 \cdot 512 = 2561 - 2560 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 40\,449 - 40\,448 = 1.
$$

Разность массового числа $A = 197$ и заряда $Z = 79$ даёт число нейтронов $N = 197 - 79 = 118 = 128 - 10 = Q_\square - Z(\mathrm{Ne})$.
