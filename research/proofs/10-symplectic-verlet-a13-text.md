---
type: Proof
title: "Доказательство единственности симплектического шага Верле A13"
description: "Сведение двухтактовой обратимой динамики на Z_512^2 к задаче единственности коэффициентов (alpha, beta) = (2, -1) и обратимости шага."
status: stable
tags: [proof, a13, verlet, symplectic, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/10-symplectic-verlet-a13.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:20:00Z"
---

В силу [02c](../claims/02c-reversible-two-step-evolution.md) локальная эволюция без внешней памяти имеет вид линейной двухшаговой рекурсии на фазовом торе $\mathbb{Z}_{512}^2$:

$$
\begin{pmatrix} q' \\ p' \end{pmatrix} = \begin{pmatrix} \alpha q + \beta p + \Phi \\ q \end{pmatrix} \pmod{512}.
$$

На циклическом кольце $\mathbb{Z}_{512}$ отсутствует выделенный абсолютный нуль фазы (сдвиговая инвариантность $(q + c, p + c) \mapsto q' + c$), а обратимость без потери состояний требует сохранения ориентированного фазового объёма ($\det J = +1$).

Решение полученной системы в задаче [единственности коэффициентов Верле](../problems/verlet-uniqueness-system.md) однозначно фиксирует $(\alpha, \beta) = (2, -1)$ и инволютивное обращение времени:

$$
q' \equiv 2q - p + \Phi \pmod{512}, \qquad p \equiv 2p' - q' + \Phi \pmod{512}.
$$
