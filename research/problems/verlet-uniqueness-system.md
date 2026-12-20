---
type: Problem
title: "Задача: единственность коэффициентов Верле (alpha, beta) и обратный шаг"
description: "Из сдвиговой инвариантности и сохранения ориентированного фазового объёма det J = 1 для линейной двухтактовой рекурсии на Z_512^2 найти (alpha, beta) и явное обращение."
status: stable
tags: [problem, symplectic, verlet, linear-algebra, reversibility, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Problem
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:15:00Z"
---

Рассмотрим линейный двухтактовый закон эволюции на фазовом торе $\mathbb{Z}_{512}^2$:

$$
\begin{pmatrix} q' \\ p' \end{pmatrix} = \begin{pmatrix} \alpha q + \beta p + \Phi \\ q \end{pmatrix} \pmod{512}.
$$

Требуются два условия:

1. сдвиговая инвариантность: одновременный сдвиг $(q, p) \mapsto (q + c,\; p + c)$ сдвигает $q' \mapsto q' + c$ при любом $c \in \mathbb{Z}_{512}$;
2. сохранение ориентированного фазового объёма: определитель матрицы Якоби перехода равен $+1$.

Найти единственную пару коэффициентов $(\alpha, \beta)$ и явную формулу обратного отображения $(q', p') \mapsto (q, p)$.
