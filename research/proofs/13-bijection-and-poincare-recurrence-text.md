---
type: Proof
title: "Текстовое доказательство сохранения информации и возврата Пуанкаре"
description: "Биективность обратимого шага g, принцип Дирихле на конечном C и контрпример к суммарным интегралам."
status: stable
tags: [proof, text-proof, bijection, poincare-recurrence, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/13-bijection-and-poincare-recurrence.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T03:35:00Z"
---

1. Существование обратного оператора $g^{-1}$ ([10](../claims/10-symplectic-verlet-a13.md)) означает, что $g$ — биекция на $\mathcal{C}$, поэтому $\Psi^t = g^{-1}(\Psi^{t+1})$ определено однозначно.
2. Поскольку множество $\mathcal{C}$ конечно, орбита $\{g^t(\Psi^0)\}_{t \ge 0} \subseteq \mathcal{C}$ не может состоять более чем из $|\mathcal{C}|$ различных элементов. По принципу Дирихле найдутся $0 \le t_1 < t_2 \le |\mathcal{C}|$ с $g^{t_1}(\Psi^0) = g^{t_2}(\Psi^0)$; применяя $g^{-t_1}$, получаем $\Psi^0 = g^{t_2 - t_1}(\Psi^0)$, то есть строгий период $\le |\mathcal{C}|$ и отсутствие необратимого распада (тепловой смерти).
3. Контрпример для суммарных интегралов: сдвиг на ненулевую константу или умножение на неединичный элемент в $\mathbb{Z}_{512}[i]$ биективны, но меняют $\sum |z|^2$.
