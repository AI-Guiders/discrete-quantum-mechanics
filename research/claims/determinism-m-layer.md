---
type: Claim
title: "Детерминизм M-слоя"
description: "Новое состояние есть функция предыдущего (Ψ^{t+1} = g(Ψ^t)): на каждом такте значение одно, траектория восстанавливается из Ψ⁰; на T-слое частота исхода — квадрат модуля амплитуды из хаоса фаз и грубости прибора."
status: stable
tags: [claim, determinism, foundation, dqm]
domain: foundations
sort: M
osn_kind: Proposition
language: ru-RU
depends_on:
  - claims/02c-reversible-two-step-evolution.md
file: "book/sources/chapters/02-axioms/sec-determinism.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T06:57:00Z"
---

# Детерминизм $M$-слоя

## Утверждение

Поскольку новое состояние есть функция предыдущего,

$$
\Psi^{t+1} = g(\Psi^t),
$$

на каждом такте значение одно, и траектория $\Psi^t$ восстанавливается из $\Psi^0$ и правила $g$ (правая часть при фиксированном $\Psi^t$ однозначна; индукция по $t$).

На $T$-слое частота исхода есть квадрат модуля амплитуды; она возникает из динамического хаоса фаз и грубости прибора. Закон $g$ и его обратимость — [обратимая двухшаговая эволюция](02c-reversible-two-step-evolution.md), следствия невозможности тепловой смерти — [тепловая смерть $M$-слоя невозможна](heat-death-impossible-m-layer.md).
