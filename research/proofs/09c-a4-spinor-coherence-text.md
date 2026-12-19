---
type: Proof
title: "Текстовое доказательство спинорной когерентности A4"
description: "Сохранение пропорции амплитуд и разности фаз двух компонент спинора при сдвиге одним 9-битным словом Phi."
status: stable
tags: [proof, text-proof, a4, spinor, coherence, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/09c-a4-spinor-coherence.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:00:00Z"
---

# Текстовое доказательство спинорной когерентности $A_4$

1. В [09b](../claims/09b-a3-unitarity.md) обе компоненты полярного регистра сдвигаются одним и тем же элементом $\Phi \in \mathbb{Z}_{512}$, что даёт:

    $$
    \mu_0' \mu_1 = \mu_1' \mu_0, \qquad \varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}.
    $$

2. Обратно, в $\mathbb{Z}^4$ при $\mu_c, \mu_c' \ge 1$ система из [09b](../claims/09b-a3-unitarity.md) и этих двух равенств однозначно фиксирует полярный шаг без амплитудного дрейфа ($\mu_0'=\mu_0,\ \mu_1'=\mu_1,\ \Delta\varphi_0 \equiv \Delta\varphi_1 \equiv \Phi \pmod{512}$).
