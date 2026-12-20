---
type: Claim
title: "29b. Суперпозиция встречных волн, тройная дихотомия каскада и независимость моделей"
description: "В разности квадратов норм прямой и встречной волн чётная часть матрицы Грама сокращается, давая тройную дихотомию каскада и модельно-теоретическую независимость условия delta = 0."
status: stable
tags: [claim, theorem, counterwave, model-independence, gram-matrix, book5]
domain: model-theory
sort: M
osn_kind: Theorem
depends_on:
  - claims/27b-pade-tower-monoid-and-hadamard-diagonalization.md
  - claims/29a-multiscrew-monoid-and-extremal-drift-envelope.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для встречных волн $\mathbf{W}_\pm(\delta) = \mathbf{C}_\Sigma \pm \delta\,\mathbf{A}_\Sigma$ с квадратами норм $U_{\mathrm{vec}}(\delta) = \|\mathbf{W}_+(\delta)\|_2^2$, $V_{\mathrm{vec}}(\delta) = \|\mathbf{W}_-(\delta)\|_2^2$ после прохождения через башню Паде $T_R$:

1. Чётная часть матрицы Грама сокращается в разности, и выходная разность каскада факторизуется в тройную дихотомию:

$$
U_{\mathrm{vec}}(\delta) - V_{\mathrm{vec}}(\delta) \equiv 4\,\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\,\delta, \qquad
P_R - Q_R \equiv 4\,\Pi_-(R)\,\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\,\delta.
$$

2. Обращение сдвига $\delta = 0$ модельно-теоретически независимо от аксиом встречно-волновой симметрии и матричного каскада: в коллинеарной модели ($\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle = 1$) условие $P_R = Q_R$ эквивалентно $\delta = 0$, тогда как в ортогональной модели ($\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle = 0$) равенство $P_R = Q_R$ выполняется при $\delta = 1 \ne 0$.
