---
type: Proof
title: "Текстовое доказательство единственности шага Верле A13"
description: "Вывод (alpha, beta) = (2, -1) из сдвиговой инвариантности alpha + beta = 1 и сохранения фазового объёма det = -beta = 1."
status: stable
tags: [proof, text-proof, a13, verlet, symplectic, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/10-symplectic-verlet-a13.md"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T02:00:00Z"
---

# Текстовое доказательство единственности шага Верле $A_{13}$

1. В силу [02c](../claims/02c-reversible-two-step-evolution.md) эволюция без внешней памяти локально двухтактова и обратима во времени.
2. Отсутствие выделенного абсолютного нуля на циклическом кольце $\mathbb{Z}_{512}$ (сдвиговая инвариантность $(q+1, p+1) \mapsto q'+1$) даёт:

    $$
    \alpha + \beta = 1.
    $$

3. Сохранение ориентированного числа состояний на фазовом торе $\mathbb{Z}_{512}^2$ (единичный симплектический определитель матрицы перехода) даёт:

    $$
    \det \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix} = -\beta = 1 \quad\Longrightarrow\quad \beta = -1,\quad \alpha = 2.
    $$

4. При $(\alpha, \beta) = (2, -1)$ шаг Верле

    $$
    \varphi(t+1) \equiv 2\varphi(t) - \varphi(t-1) + \Phi \pmod{512}
    $$

    обладает точной инволютивной обратимостью.
