---
type: Definition
title: "Поляризационный базис гравитационной волны (e^+, e^×)"
description: "Ортогональный по Фробениусу базис (e^+, e^×) пространства симметричных поперечных матриц 3x3 с нулевым следом относительно направления распространения k."
status: stable
tags: [definition, gravity, gravitational-waves, polarizations, basis, dqm]
domain: gravity
sort: T
osn_kind: Definition
wikidata: "Q190035"
depends_on:
  - claims/20a-gravity-elastic-regge-einstein.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T09:55:00Z"
---

# Поляризационный базис гравитационной волны $(e^+, e^\times)$

В сорте $\mathcal{T}$ для плоской гравитационной волны, распространяющейся вдоль оси $z$ ($\mathbf{k} = (0, 0, k)$), пространством допустимых амплитуд является двумерное линейное пространство симметричных поперечных матриц с нулевым следом ($A^T = A$, $k_j A_{ij} = 0$, $\operatorname{Tr}(A) = 0$).

Его канонический ортогональный базис образуют две моды $(e^+, e^\times)$:

$$
e^+ = \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad
e^\times = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix},
$$

которые удовлетворяют условиям ортогональности по Фробениусу $\operatorname{Tr}(e^+ e^\times) = 0$, $\operatorname{Tr}\bigl((e^+)^2\bigr) = \operatorname{Tr}\bigl((e^\times)^2\bigr) = 2$ и задают разложение амплитуды волны:

$$
A = A_{11}\,e^+ + A_{12}\,e^\times = \begin{pmatrix} A_{11} & A_{12} & 0 \\ A_{12} & -A_{11} & 0 \\ 0 & 0 & 0 \end{pmatrix}.
$$
