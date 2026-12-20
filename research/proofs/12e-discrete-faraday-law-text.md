---
type: Proof
title: "Текстовое доказательство дискретного закона Фарадея"
description: "Покомпонентный вывод Delta_t B_f + (d_1 E)_f = 0 из определения B_f = (d_1 A)_f, E_e = -Delta_t A_e и линейности кограницы d_1."
status: stable
tags: [proof, text-proof, maxwell, faraday, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/12e-discrete-faraday-law.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T07:50:00Z"
---

1. Для каждой ориентированной грани $f \in 8\triangle \cup 6\square$ с границей $\partial f = \sum_{e \in \partial f} \sigma_{f,e}\,e$ ($\sigma_{f,e} \in \{+1, -1\}$) плакетная голономия на такте $t$ равна:

    $$
    B_f(t) = (d_1 A)_f(t) = \sum_{e \in \partial f} \sigma_{f,e}\,A_e(t).
    $$

2. Поскольку ориентация рёбер $\sigma_{f,e}$ фиксирована геометрией решётки и не зависит от такта $t$, временна́я разность $\Delta_t B_f(t) := B_f(t + 1) - B_f(t)$ перестановочна с суммированием по $\partial f$:

    $$
    \Delta_t B_f(t) = \sum_{e \in \partial f} \sigma_{f,e}\,\bigl(A_e(t + 1) - A_e(t)\bigr) = \sum_{e \in \partial f} \sigma_{f,e}\,(\Delta_t A)_e(t).
    $$

3. Подставляя определение дискретного электрического поля $E_e(t) := -(\Delta_t A)_e(t)$, получаем:

    $$
    \Delta_t B_f(t) = -\sum_{e \in \partial f} \sigma_{f,e}\,E_e(t) = -(d_1 E)_f(t) \quad\Longrightarrow\quad \Delta_t B_f(t) + (d_1 E)_f(t) \equiv 0.
    $$
