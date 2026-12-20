---
type: Definition
title: "Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты"
description: "Кусочно-линейный вектор состояния ротатора u_Q(phi) = (C_Q(phi), S_Q(phi))^T на окружности S_{L^1}(Q) в норме L^1 (L^1-ромбе) и симплектический поворот J на четверть периода."
status: stable
tags: [definition, rotator, z4q, l1-diamond, dqm]
domain: foundations
sort: M
osn_kind: Definition
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Пусть $Q \in \mathbb{N}_+$. **Окружность радиуса $Q$ в норме $L^1$** ($L^1$-ромб):

$$
S_{L^1}(Q) := \bigl\{(x, y) \in \mathbb{Z}^2 : |x| + |y| = Q\bigr\}.
$$

**Дискретный ротатор** $\mathbf{u}_Q : \mathbb{Z}/4Q\mathbb{Z} \to S_{L^1}(Q)$:

$$
\mathbf{u}_Q(\varphi) = \begin{pmatrix} \mathcal{C}_Q(\varphi) \\ \mathcal{S}_Q(\varphi) \end{pmatrix}, \qquad
\mathbf{u}_Q(\varphi) = \begin{pmatrix} Q - \varphi \\ \varphi \end{pmatrix} \quad (0 \le \varphi \le Q),
$$

$$
\mathbf{u}_Q(\varphi + Q) = J\,\mathbf{u}_Q(\varphi), \qquad
J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}), \qquad J^2 = -I_2.
$$

**Полярные координаты** $(M, \varphi)$ вектора $\mathbf{x} = (X, Y)^{\mathsf{T}} = M\,\mathbf{u}_Q(\varphi)$ определяются через $\|\mathbf{x}\|_1 = |X| + |Y| = M Q$.
