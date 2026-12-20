---
type: Solution
title: "Вывод (alpha, beta) = (2, -1) и инволютивной обратимости шага Верле"
description: "Решение системы alpha + beta = 1, -beta = 1 и явная проверка обратного перехода q = p', p = 2p' - q' + Phi (mod 512)."
status: stable
tags: [solution, symplectic, verlet, reversibility, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Solution
kind: Text
solves: "problems/verlet-uniqueness-system.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:15:00Z"
---

Подстановка сдвинутых координат $(q + c,\; p + c)$ в первое уравнение даёт:

$$
\alpha(q + c) + \beta(p + c) + \Phi \equiv (\alpha q + \beta p + \Phi) + c \pmod{512}
\quad\Longrightarrow\quad
(\alpha + \beta - 1)\,c \equiv 0 \pmod{512}.
$$

При $c = 1$ отсюда следует $\alpha + \beta = 1$.

Матрица Якоби перехода равна

$$
J = \begin{pmatrix} \alpha & \beta \\ 1 & 0 \end{pmatrix}, \qquad \det J = -\beta.
$$

Условие $\det J = +1$ однозначно фиксирует $\beta = -1$, а из $\alpha + \beta = 1$ получаем $\alpha = 2$.

При $(\alpha, \beta) = (2, -1)$ прямое отображение имеет вид $q' \equiv 2q - p + \Phi \pmod{512}$ и $p' = q$. Выражая $(q, p)$ через $(q', p')$, получаем явный обратный шаг:

$$
q = p', \qquad p \equiv 2p' - q' + \Phi \pmod{512}.
$$
